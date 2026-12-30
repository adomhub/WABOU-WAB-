// ABUESA-IA — Service Worker
// 1) Garde l'app en cache pour un fonctionnement hors-ligne (réseau d'abord, cache en secours)
// 2) Reçoit les notifications push et ouvre l'app quand on touche la notification
// Alexi : change le numéro de CACHE_NAME à chaque nouvelle version pour forcer la mise à jour.
const CACHE_NAME = 'abuesa-v132';
// v4.86 : les photos venant de Supabase sont gardées sur le téléphone (pour ne pas les retélécharger à chaque visite)
const MEDIA_CACHE = 'abuesa-media-v2';
const MEDIA_MAX = 150;
// v5.52 : site complet sans internet — données publiques (dictionnaire, proverbes…), voix et bibliothèques gardées sur le téléphone
const DATA_CACHE = 'abuesa-data-v2';
const AUDIO_CACHE = 'abuesa-audio-v2';
// v5.57 (décision d'Alexi) : les données de WABƲƐ (mots, proverbes, voix, photos) restent au plus 7 JOURS sur le téléphone, puis sont effacées.
const MAX_AGE = 7 * 24 * 60 * 60 * 1000;
const EXPIRING = [MEDIA_CACHE, DATA_CACHE, AUDIO_CACHE];
function isFresh(res) { const t = Number(res && res.headers.get('x-wb-saved')) || 0; return Date.now() - t < MAX_AGE; }
async function stamped(res) {
  const h = new Headers(res.headers); h.set('x-wb-saved', String(Date.now()));
  const body = await res.blob();
  return new Response(body, { status: res.status, statusText: res.statusText, headers: h });
}
async function freshMatch(cache, key) {
  const r = await cache.match(key);
  if (!r) return null;
  if (isFresh(r)) return r;
  await cache.delete(key); return null;
}
let lastPurge = 0;
async function purgeOld() {
  if (Date.now() - lastPurge < 60 * 60 * 1000) return; lastPurge = Date.now();
  for (const name of EXPIRING) {
    const cache = await caches.open(name);
    for (const k of await cache.keys()) { const r = await cache.match(k); if (!isFresh(r)) await cache.delete(k); }
  }
}
const AUDIO_MAX = 400;
const DATA_TABLES = ['dictionary_words','proverbes','pronunciations','contes','evenements','infos_utiles','pharmacopee','annuaire','medias','gallery','partenaires','hommages','quiz_gagnants','carnet_village','marche','transfert_services','app_personality','cercle_posts','commentaires'];
const LIB_HOSTS = ['cdn.jsdelivr.net','fonts.googleapis.com','fonts.gstatic.com','unpkg.com'];
const APP_SHELL = [
  './',
  './index.html',
  './manifest.json',
  './icon-192.png',
  './logo-wabue-192.png',
  './icon-512.png'
];

self.addEventListener('install', (event) => {
  event.waitUntil(
    caches.open(CACHE_NAME).then((cache) => cache.addAll(APP_SHELL).catch(() => {}))
  );
  self.skipWaiting();
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys().then((keys) =>
      Promise.all(keys.filter((k) => k !== CACHE_NAME && k !== MEDIA_CACHE && k !== DATA_CACHE && k !== AUDIO_CACHE).map((k) => caches.delete(k)))
    ).then(() => { lastPurge = 0; return purgeOld(); }).then(() => self.clients.claim())
  );
});

// Réseau d'abord : l'utilisateur voit toujours la dernière version ; le cache sert seulement hors connexion.
self.addEventListener('fetch', (event) => {
  const req = event.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  event.waitUntil(purgeOld().catch(() => {}));
  // v5.57 : fichiers des voix d'Alexi (voix-mots.js…) : gardés 7 jours au plus
  if (url.origin === self.location.origin && /\/voix-[a-z0-9-]+\.js$/i.test(url.pathname)) {
    event.respondWith(voiceFileFirst(req)); return;
  }
  // Photos publiques de Supabase (galerie, fil, partenaires) : cache d'abord. Une photo ne change jamais une fois envoyée.
  if (url.hostname.endsWith('.supabase.co') && url.pathname.indexOf('/storage/v1/object/public/') !== -1
      && req.destination === 'image' && !req.headers.has('range')) {
    event.respondWith(mediaFirst(url.href, req));
    return;
  }
  // v5.52 : voix des mots (Supabase) et fichiers .mp3 du site : gardés après la première écoute
  if ((url.hostname.endsWith('.supabase.co') && url.pathname.indexOf('/storage/v1/object/public/pronunciations/') !== -1)
      || (url.origin === self.location.origin && /\.(mp3|m4a|ogg|webm|wav)$/i.test(url.pathname))) {
    event.respondWith(audioFirst(url.href, req));
    return;
  }
  // v5.52 : données publiques (dictionnaire, proverbes, contes…) : réseau d'abord, dernière copie si pas d'internet
  if (url.hostname.endsWith('.supabase.co') && url.pathname.indexOf('/rest/v1/') === 0) {
    const table = url.pathname.slice(9).split('/')[0];
    if (DATA_TABLES.indexOf(table) !== -1) { event.respondWith(dataNetworkFirst(req)); return; }
    return;
  }
  // v5.52 : bibliothèques (Supabase, polices, carte) : copie gardée, mise à jour en arrière-plan
  if (LIB_HOSTS.indexOf(url.hostname) !== -1) { event.respondWith(libStale(req)); return; }
  if (url.origin !== self.location.origin) return; // Jitsi, etc. : on ne touche pas
  // v4.98 : pour les pages et le code (html, js, json), on redemande toujours à GitHub s'il y a du nouveau
  // (sinon le navigateur garde l'ancienne version jusqu'à 10 minutes après un dépôt).
  const fresh = req.mode === 'navigate' || /\.(html|js|json)$/.test(url.pathname) || url.pathname.endsWith('/');
  event.respondWith(
    fetch(fresh ? new Request(req, { cache: 'no-cache' }) : req)
      .then((res) => {
        if (res && res.ok) {
          const copy = res.clone();
          caches.open(CACHE_NAME).then((cache) => cache.put(req, copy)).catch(() => {});
        }
        return res;
      })
      .catch(() => caches.match(req).then((r) => r || (req.mode === 'navigate' ? caches.match('./index.html') : Response.error())))
  );
});

// ===== Notifications push =====
self.addEventListener('push', (event) => {
  let data = {};
  try { data = event.data ? event.data.json() : {}; } catch (e) {
    data = { title: 'ABUESA-IA', body: event.data ? event.data.text() : '' };
  }
  const title = data.title || 'ABUESA-IA';
  const options = {
    body: data.body || '',
    icon: 'icon-192.png',
    badge: 'icon-192.png',
    data: { url: data.url || './' },
    tag: data.tag || 'abuesa',
    renotify: true
  };
  event.waitUntil(self.registration.showNotification(title, options));
});

self.addEventListener('notificationclick', (event) => {
  event.notification.close();
  const target = new URL((event.notification.data && event.notification.data.url) || './', self.registration.scope).href;
  event.waitUntil(
    self.clients.matchAll({ type: 'window', includeUncontrolled: true }).then((list) => {
      for (const c of list) {
        if (c.url.startsWith(self.registration.scope) && 'focus' in c) { c.navigate(target).catch(() => {}); return c.focus(); }
      }
      return self.clients.openWindow(target);
    })
  );
});

async function mediaFirst(href, req) {
  try {
    const cache = await caches.open(MEDIA_CACHE);
    const hit = await freshMatch(cache, href);
    if (hit) return hit;
    const res = await fetch(href, { mode: 'cors', credentials: 'omit' });
    if (res && res.status === 200) {
      await cache.put(href, await stamped(res.clone()));
      const keys = await cache.keys();
      if (keys.length > MEDIA_MAX) await Promise.all(keys.slice(0, keys.length - MEDIA_MAX).map((k) => cache.delete(k)));
    }
    return res;
  } catch (e) {
    return fetch(req);
  }
}

// v5.52 : réseau d'abord avec délai court (réseau faible), sinon dernière copie gardée
async function dataNetworkFirst(req) {
  const cache = await caches.open(DATA_CACHE);
  const key = req.url;
  try {
    const res = await Promise.race([
      fetch(req),
      new Promise((_, rej) => setTimeout(() => rej(new Error('lent')), 7000))
    ]);
    if (res && res.ok) stamped(res.clone()).then((s) => cache.put(key, s)).catch(() => {});
    return res;
  } catch (e) {
    const hit = await freshMatch(cache, key);
    if (hit) return hit;
    return fetch(req);
  }
}

async function audioFirst(href, req) {
  try {
    const cache = await caches.open(AUDIO_CACHE);
    const hit = await freshMatch(cache, href);
    if (hit) return hit;
    const res = await fetch(href, { mode: 'cors', credentials: 'omit' });
    if (res && res.status === 200) {
      await cache.put(href, await stamped(res.clone()));
      const keys = await cache.keys();
      if (keys.length > AUDIO_MAX) await Promise.all(keys.slice(0, keys.length - AUDIO_MAX).map((k) => cache.delete(k)));
    }
    return res;
  } catch (e) {
    return fetch(req);
  }
}

async function libStale(req) {
  const cache = await caches.open(CACHE_NAME);
  const hit = await cache.match(req);
  const net = fetch(req).then((res) => {
    if (res && (res.ok || res.type === 'opaque')) cache.put(req, res.clone()).catch(() => {});
    return res;
  }).catch(() => hit);
  return hit || net;
}

// v5.57 : voix d'Alexi — réseau d'abord ; la copie gardée (7 jours max) sert seulement sans internet
async function voiceFileFirst(req) {
  const cache = await caches.open(AUDIO_CACHE);
  try {
    const res = await fetch(new Request(req, { cache: 'no-cache' }));
    if (res && res.ok) stamped(res.clone()).then((s) => cache.put(req.url, s)).catch(() => {});
    return res;
  } catch (e) {
    const hit = await freshMatch(cache, req.url);
    return hit || Response.error();
  }
}
