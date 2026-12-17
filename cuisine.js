/* Chargé seulement quand on ouvre cette partie (comme studio.js)
   ===== v5.88 : 🍲 CUISINE AKPOSSO : recettes avec les quantités, vidéos d'Alexi, mots de la cuisine =====

   POUR ALEXI : c'est ici qu'on remplit les recettes. Rien n'est inventé : tout ce qui est vide
   s'affiche « bientôt » sur le site, jusqu'à ce que tu donnes la vraie recette.

   Une recette = un bloc { … } dans PLATS :
     nom        : nom du plat en ikposso, écrit selon le guide d'orthographe
     fr, en     : nom en français et en anglais
     photo      : fichier image dans le dépôt (ex. 'aye-fonio.jpg'), ou '' si pas encore de photo
     photoFr/En : petite légende sous la photo
     personnes  : pour combien de personnes (ex. '4 personnes'), '' si pas encore donné
     temps      : temps de préparation (ex. '1 heure'), '' si pas encore donné
     ingredients: liste de lignes [quantité, ingrédient en français, mot ikposso (facultatif), ingrédient en anglais (facultatif)]
                  ex. ['1 kg', 'fonio', 'ɔva', 'fonio']
     etapes     : liste des étapes en français, dans l'ordre
     etapesEn   : les mêmes étapes en anglais (facultatif)
     video      : fichier vidéo dans le dépôt (ex. 'cuisine/aye.mp4'), ou ''
     lien       : ou bien le lien d'une vidéo publiée (TikTok, YouTube, Facebook), ou ''
     merci      : qui a montré la recette (ex. 'Maman … de Badou'), seulement avec son accord
*/
(function(){
  /* Les plats et vivres déjà nommés par Alexi dans la Culture du site (orthographe conservée telle quelle). */
  function vide(nom){ return { id:nom.toLowerCase().replace(/[^a-z0-9]+/g,'-'), nom:nom, fr:'', en:'', photo:'', photoFr:'', photoEn:'',
      personnes:'', temps:'', ingredients:[], etapes:[], etapesEn:[], video:'', lien:'', merci:'' }; }
  var PLATS = [
    { id:'aye', nom:'AYÊ', fr:'Fonio', en:'Fonio',
      photo:'aye-fonio.jpg', photoFr:"Un plat d'ayē (fonio), photo d'Alexi.", photoEn:'A dish of ayē (fonio), photo by Alexi.',
      personnes:'', temps:'', ingredients:[], etapes:[], etapesEn:[], video:'', lien:'', merci:'' }
  ].concat(["AKPOGBO", "AKIKAZU", "UJUA", "UBÈ", "APUSSA", "ALAZU", "KPANABO", "APISSIÉ", "AGBAGNA-KOKI", "DABLU", "AKALA", "KOKI"].map(vide));

  /* Mots de la cuisine : copiés tels quels du dictionnaire de WABƲƐ (pages mots/…). [ikposso, français, anglais] */
  var MOTS = [
    ['ɛfʋdɩvʋ','Cuisine','kitchen'], ['Ya awɛ','Cuisiner','to cook'],
    ['ɔva','Fonio (grain cru)','fonio (raw grain)'], ['ʋvalɩ','Fonio déjà pilé','pounded fonio'], ['aɣɛ','Fonio déjà préparé','cooked fonio'],
    ['ɩ́sɩ́ fʋfʋ','Igname pilée','pounded yam'], ['agbeɖɩ fʋfʋ','Manioc pilé','pounded cassava'], ['galɩ','Gari (farine de manioc)','gari (cassava flour)'],
    ['mɔyɩbɩ','Riz et haricots préparés ensemble','rice and beans cooked together'], ['dzʋklɔ','Maïs','maize / corn'], ['aklate','Banane','banana'],
    ['ɩɖetsɩ́','Sauce','sauce'], ['aɖemɛ ɖetsɩ́','Sauce adémé','ademe sauce'], ['akɩ́tɩwa ɖetsɩ́','Sauce arachide','groundnut sauce'],
    ['gboma ɖetsɩ́','Sauce gboma (épinards)','gboma (spinach) sauce'], ['ʋnoko ɖetsɩ́','Sauce gombo','okra sauce'],
    ['eɖɩ́ ɖetsɩ́','Sauce graine (de palme)','palm nut sauce'], ['tɩmatɩ́ ɖetsɩ́','Sauce tomate','tomato sauce'],
    ['amɔ','Huile','oil'], ['amɔ vɛ','Huile de palme','palm oil'], ['ɔlɔkʋ','Sel','salt'], ['sʋklɩ','Sucre','sugar'],
    ['dzakalɩ','Piment','chili pepper'], ['ayo','Ail','garlic'], ['abʋla / ablɔ','Oignon','onion'], ['tɩmatɩ','Tomate','tomato'],
    ['akpatsô / ɔsɩ́','Poisson','fish'], ['ɔwlɔ ɣa','Poulet','chicken (meat)'], ['ʋlɛ ɣa','Viande de bœuf','beef'],
    ['ɩ́tʋkpa ɣa','Viande de chèvre','goat meat'], ['ɩ́ɣa ɣa','Viande de porc','pork'], ['eɖɩfɩ́','Vin de palme','palm wine']
  ];
  /* Phrases à table : aussi copiées du dictionnaire de WABƲƐ */
  var PHRASES = [
    ['Bé djēkʋ / Kʋ yɛ kʋ','Mangeons / viens manger',"let's eat / come and eat"],
    ['Bayē- ayē','Viens manger du fonio','come and eat fonio'],
    ['ayē-adawlɩ̄ nabʋē','Le fonio est très doux','fonio is very sweet'],
    ['Dzakalɩ́ atsɩ́ nʋ ɩɖetsɩ́e lɩ́','La sauce est pimentée','the sauce is spicy'],
    ['Ɔlɔkʋ aɖʋnya nʋ ɩɖetsɩ́e lɩ́','Il y a trop de sel dans la sauce','there is too much salt in the sauce'],
    ['Wélé ɔkʋ́','Faire la vaisselle','to do the dishes']
  ];

  var WA = 'https://wa.me/22899619969?text=';
  function en(){ return !!(window.ABUESA_I18N && ABUESA_I18N.lang()==='en'); }
  function T(fr, e){ return en() ? e : fr; }
  function esc(s){ return String(s==null?'':s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;'); }
  function safeUrl(u){ return /^https:\/\//i.test(String(u||'')) ? u : ''; }
  function safeFile(f){ return /^[a-z0-9_\-\/]+\.(jpg|jpeg|png|webp|mp4|webm)$/i.test(String(f||'')) && String(f).indexOf('..') === -1 ? f : ''; }
  function bientot(fr, e){ return '<div class="cu-wait">🌱 ' + T(fr, e) + '</div>'; }

  function carte(p, i){
    var sens = p.fr ? (en() && p.en ? p.en : p.fr) : '';
    var titre = p.nom || sens || T('Plat n° ' + (i+1), 'Dish no. ' + (i+1));
    var h = '<details class="cu-card"' + (i === 0 ? ' open' : '') + ' id="cu-' + esc(p.id) + '"><summary>'
      + '<span class="cu-t" lang="kpo">🍲 ' + esc(titre) + '</span>'
      + (p.nom && sens ? '<span class="cu-ak">' + esc(sens) + '</span>' : '')
      + (!p.ingredients.length && !p.etapes.length ? '<span class="cu-soon">' + T('recette bientôt', 'recipe coming soon') + '</span>' : '')
      + '</summary><div class="cu-body">';
    var ph = safeFile(p.photo);
    if(ph) h += '<img src="' + esc(ph) + '" alt="' + esc(titre) + '" loading="lazy" class="cu-img">'
      + ((p.photoFr || p.photoEn) ? '<div class="cu-cap">' + esc(en() ? (p.photoEn || p.photoFr) : p.photoFr) + '</div>' : '');

    // Vidéo
    var vf = safeFile(p.video), vl = safeUrl(p.lien);
    h += '<div class="cu-h">🎬 ' + T('La vidéo', 'The video') + '</div>';
    if(vf) h += '<video class="cu-vid" controls preload="none" playsinline src="' + esc(vf) + '"></video>';
    else if(vl) h += '<a class="share-card-btn cu-btn" href="' + esc(vl) + '" target="_blank" rel="noopener">▶ ' + T('Voir la vidéo', 'Watch the video') + '</a>';
    else h += bientot('La vidéo de la préparation arrive bientôt.', 'The cooking video is coming soon.');

    // Infos
    if(p.personnes || p.temps) h += '<div class="cu-info">' + (p.personnes ? '👥 ' + esc(p.personnes) : '') + (p.personnes && p.temps ? ' · ' : '') + (p.temps ? '⏱️ ' + esc(p.temps) : '') + '</div>';

    // Ingrédients
    h += '<div class="cu-h">🧺 ' + T('Ingrédients et quantités', 'Ingredients and quantities') + '</div>';
    if(p.ingredients && p.ingredients.length){
      h += '<table class="cu-tab" data-no-i18n>';
      p.ingredients.forEach(function(r){
        var nomI = en() && r[3] ? r[3] : r[1];
        h += '<tr><td class="cu-q">' + esc(r[0]) + '</td><td>' + esc(nomI) + (r[2] ? ' <span class="cu-ak2" lang="kpo">' + esc(r[2]) + '</span>' : '') + '</td></tr>';
      });
      h += '</table>';
    } else h += bientot('Les ingrédients et les quantités arrivent bientôt.', 'Ingredients and quantities are coming soon.');

    // Étapes
    h += '<div class="cu-h">👩🏾‍🍳 ' + T('Préparation', 'How to cook it') + '</div>';
    var et = (en() && p.etapesEn && p.etapesEn.length) ? p.etapesEn : p.etapes;
    if(et && et.length){
      h += '<ol class="cu-steps" data-no-i18n>' + et.map(function(s){ return '<li>' + esc(s) + '</li>'; }).join('') + '</ol>';
    } else h += bientot('Les étapes de la préparation arrivent bientôt.', 'The cooking steps are coming soon.');

    if(p.merci) h += '<div class="cu-cap">🙏 ' + T('Recette montrée par ', 'Recipe shown by ') + esc(p.merci) + '</div>';
    h += '</div></details>';
    return h;
  }

  function puces(list){
    return '<div class="cu-chips" data-no-i18n>' + list.map(function(m){
      return '<button type="button" class="cu-chip" data-fr="' + esc(m[1]) + '"><b lang="kpo">' + esc(m[0]) + '</b><span>' + esc(en() ? (m[2] || m[1]) : m[1]) + '</span></button>';
    }).join('') + '</div>';
  }

  window.renderHomeCuisine = function(){
    var el = document.getElementById('home-cuisine'); if(!el) return;
    var h = '<div class="home-calendar-card" data-no-i18n>'
      + '<div class="hc-label">🍲 ' + T('Cuisine akposso', 'Akposso cooking') + '</div>'
      + '<div class="hc-note">' + T('Les plats de chez nous, avec les vrais ingrédients, les quantités et la vidéo de la préparation. Chaque recette est vérifiée avant d’être publiée.',
                                    'Our home dishes, with the real ingredients, the quantities and a video of the cooking. Every recipe is checked before it is published.') + '</div>';
    PLATS.forEach(function(p, i){ h += carte(p, i); });

    h += '<div class="cu-h" style="margin-top:16px;">🗣️ ' + T('Les mots de la cuisine', 'Kitchen words') + '</div>'
      + '<div class="hc-note">' + T('Touche un mot pour l’ouvrir dans le dictionnaire et l’écouter.', 'Tap a word to open it in the dictionary and listen to it.') + '</div>'
      + puces(MOTS)
      + '<div class="cu-h" style="margin-top:14px;">🍽️ ' + T('À table', 'At the table') + '</div>'
      + puces(PHRASES);

    h += '<div class="cu-h" style="margin-top:16px;">🤝 ' + T('Partage ta cuisine', 'Share your cooking') + '</div>'
      + '<div class="hc-note">' + T('Ta maman ou ta grand-mère prépare un plat akposso ? Envoie la recette avec les quantités, ou une photo dans la galerie (catégorie Cuisine).',
                                    'Does your mother or grandmother cook an Akposso dish? Send the recipe with the quantities, or a photo to the gallery (Cooking category).') + '</div>'
      + '<div style="display:flex;flex-wrap:wrap;gap:8px;margin-top:8px;">'
      + '<a class="share-card-btn cu-btn" target="_blank" rel="noopener" href="' + WA + encodeURIComponent(T('Bonjour Alexi, je t’envoie une recette akposso pour WABƲƐ : ', 'Hello Alexi, here is an Akposso recipe for WABƲƐ: ')) + '">💬 ' + T('Envoyer une recette', 'Send a recipe') + '</a>'
      + '<button type="button" class="share-card-btn cu-btn" id="cu-galerie">📸 ' + T('Photos de cuisine', 'Cooking photos') + '</button>'
      + '</div></div>';
    el.innerHTML = h;

    Array.prototype.forEach.call(el.querySelectorAll('.cu-chip'), function(b){
      b.addEventListener('click', function(){ ouvrirDico(b.getAttribute('data-fr')); });
    });
    var g = document.getElementById('cu-galerie');
    if(g) g.addEventListener('click', ouvrirGalerie);
  };

  // Ouvre le dictionnaire du site sur le mot (avec ses boutons d'écoute)
  function ouvrirDico(fr){
    var t = document.querySelector('nav.tabbar button[data-view="dict-view"]');
    if(t) t.click();
    setTimeout(function(){
      var s = document.getElementById('dict-search'); if(!s) return;
      s.value = String(fr || '').replace(/\s*\(.*\)\s*$/, '');
      s.dispatchEvent(new Event('input'));
      try{ s.scrollIntoView({block:'start'}); }catch(_){}
    }, 150);
  }
  // Ouvre la galerie sur la catégorie Cuisine
  function ouvrirGalerie(){
    var b = document.querySelector('.home-menu .home-visit[data-modal="gallery"]');
    if(b) b.click();
    setTimeout(function(){ var c = document.querySelector('.gf-chip[data-cat="Cuisine"]'); if(c) c.click(); }, 400);
  }

  var st = document.createElement('style');
  st.textContent = '.cu-card{border:2px solid #14532D;border-radius:14px;background:#fff;margin-top:12px;overflow:hidden;}'
    + '.cu-card summary{cursor:pointer;padding:12px 14px;display:flex;flex-wrap:wrap;align-items:baseline;gap:8px;list-style:none;}'
    + '.cu-card summary::-webkit-details-marker{display:none;}'
    + '.cu-card[open] summary{background:#14532D;color:#F2C14E;}'
    + '.cu-t{font-weight:800;font-size:1.05em;}'
    + '.cu-ak{font-weight:800;color:#7a3b1d;font-family:system-ui,"Noto Sans","DejaVu Sans",Arial,sans-serif;}'
    + '.cu-card[open] .cu-ak{color:#fff;}'
    + '.cu-soon{margin-left:auto;font-size:.8em;font-weight:700;opacity:.7;}'
    + '.cu-body{padding:4px 14px 14px;}'
    + '.cu-img{display:block;width:100%;max-height:320px;object-fit:cover;border-radius:12px;margin-top:10px;}'
    + '.cu-vid{display:block;width:100%;border-radius:12px;margin-top:6px;background:#000;}'
    + '.cu-cap{font-size:.85em;opacity:.75;margin-top:4px;}'
    + '.cu-h{font-weight:800;color:#14532D;margin-top:14px;}'
    + '.cu-info{margin-top:10px;font-weight:700;}'
    + '.cu-wait{margin-top:6px;padding:10px 12px;border:2px dashed #b9a98f;border-radius:10px;color:#6b5d48;background:#fffaf0;}'
    + '.cu-tab{width:100%;border-collapse:collapse;margin-top:6px;}'
    + '.cu-tab td{padding:7px 6px;border-bottom:1px solid #e6dccb;vertical-align:top;}'
    + '.cu-q{font-weight:800;white-space:nowrap;color:#7a3b1d;}'
    + '.cu-ak2{font-weight:700;color:#14532D;}'
    + '.cu-steps{margin:6px 0 0;padding-left:22px;line-height:1.5;}.cu-steps li{margin:5px 0;}'
    + '.cu-chips{display:flex;flex-wrap:wrap;gap:8px;margin-top:8px;}'
    + '.cu-chip{display:flex;flex-direction:column;align-items:flex-start;gap:1px;padding:8px 12px;border:1px solid #14532D;border-radius:14px;background:#fff;color:#14532D;font:inherit;cursor:pointer;text-align:left;}'
    + '.cu-chip b{font-family:system-ui,"Noto Sans","DejaVu Sans",Arial,sans-serif;font-size:1.05em;}'
    + '.cu-chip span{font-size:.85em;color:#444;}'
    + '.cu-btn{display:inline-block;text-decoration:none;margin-top:8px;}';
  document.head.appendChild(st);

  function go(){
    try{ window.renderHomeCuisine(); }catch(_){}
    try{ new MutationObserver(function(){ window.renderHomeCuisine(); }).observe(document.documentElement, {attributes:true, attributeFilter:['lang']}); }catch(_){}
  }
  go();
})();
