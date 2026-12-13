"""Télécharge la région des Plateaux (préfectures + villages) depuis OpenStreetMap
et l'enregistre dans carte/plateaux.json, pour que le site n'ait plus à interroger Overpass
depuis le téléphone (souvent trop lent avec une connexion faible). Même format que platFetch()."""
import json, time, re, urllib.request, urllib.parse, pathlib
Q = ('[out:json][timeout:180];rel["boundary"="administrative"]["admin_level"="4"]["name"~"Plateaux"](6.4,0.0,8.6,1.9);map_to_area->.r;'
     'rel(area.r)["boundary"="administrative"]["admin_level"~"^(5|6)$"];out tags geom;'
     'node(area.r)["place"~"^(city|town|village|hamlet)$"];out;')
EPS = ['https://overpass-api.de/api/interpreter','https://overpass.kumi.systems/api/interpreter','https://overpass.private.coffee/api/interpreter']

# --- diagnostic : quels niveaux administratifs existent dans les Plateaux ? ---
DQ = ('[out:json][timeout:120];rel["boundary"="administrative"]["admin_level"="4"]["name"~"Plateaux"](6.4,0.0,8.6,1.9);out tags;'
      'map_to_area->.r;rel(area.r)["boundary"="administrative"];out tags;')
for ep in EPS:
    try:
        req = urllib.request.Request(ep, data=urllib.parse.urlencode({'data': DQ}).encode(), headers={'User-Agent': 'WABUE-carte/1.0'})
        with urllib.request.urlopen(req, timeout=150) as r:
            dd = json.load(r)
        rr = [e for e in dd.get('elements',[]) if e.get('type')=='relation']
        print('DIAG', ep, len(rr), 'relations')
        from collections import Counter
        print('DIAG niveaux', Counter(e['tags'].get('admin_level') for e in rr))
        print('DIAG noms', [(e['tags'].get('admin_level'), e['tags'].get('name')) for e in rr][:40])
        break
    except Exception as e:
        print('DIAG échec', ep, e)
data = None
for attempt in range(3):
    for ep in EPS:
        try:
            req = urllib.request.Request(ep, data=urllib.parse.urlencode({'data': Q}).encode(), headers={'User-Agent': 'WABUE-carte/1.0'})
            with urllib.request.urlopen(req, timeout=200) as r:
                data = json.load(r); break
        except Exception as e:
            print('échec', ep, e)
    if data: break
    time.sleep(30)
if not data: raise SystemExit('Overpass injoignable')
els = data.get('elements', [])
print('réponse :', len(els), 'éléments', data.get('remark',''))
print('types :', {k: sum(1 for e in els if e.get('type')==k) for k in ('relation','node','way')})
def rings_of(rel):
    segs = [[[round(g['lat'],4), round(g['lon'],4)] for g in m['geometry'] if g] for m in rel.get('members',[]) if m.get('type')=='way' and m.get('geometry') and m.get('role')!='inner']
    rings = []
    while segs:
        ring = segs.pop(0); grew = True
        while grew and ring[0] != ring[-1]:
            grew = False
            for i, s in enumerate(segs):
                end = ring[-1]
                if end == s[0]: ring = ring + s[1:]
                elif end == s[-1]: ring = ring + s[:-1][::-1]
                elif ring[0] == s[-1]: ring = s[:-1] + ring
                elif ring[0] == s[0]: ring = s[1:][::-1] + ring
                else: continue
                segs.pop(i); grew = True; break
        if len(ring) > 3: rings.append([p for k, p in enumerate(ring) if k % 2 == 0 or k == len(ring)-1] if len(ring) > 400 else ring)
    return rings
def inside(lat, lng, ring):
    c = False; j = len(ring) - 1
    for i in range(len(ring)):
        yi, xi = ring[i]; yj, xj = ring[j]
        if ((yi > lat) != (yj > lat)) and (lng < (xj - xi) * (lat - yi) / ((yj - yi) or 1e-12) + xi): c = not c
        j = i
    return c
rels = [e for e in els if e.get('type')=='relation' and e.get('tags')]
print('niveaux :', sorted({r['tags'].get('admin_level') for r in rels}), [r['tags'].get('name') for r in rels][:20])
lv = lambda l: len([r for r in rels if r['tags'].get('admin_level')==l])
best = '6' if abs(lv('6')-12) <= abs(lv('5')-12) else '5'
prefs = []
for r in rels:
    if r['tags'].get('admin_level') != best: continue
    n = re.sub(r"^Préfecture (de |d'|du |des )?", '', r['tags'].get('name:fr') or r['tags'].get('name') or '', flags=re.I)
    rg = rings_of(r)
    if n and rg: prefs.append({'n': n, 'rings': rg})
villages = []
for e in els:
    if e.get('type')=='node' and e.get('tags',{}).get('name'):
        v = {'n': e['tags'].get('name:fr') or e['tags']['name'], 'lat': round(e['lat'],5), 'lng': round(e['lon'],5), 'k': e['tags'].get('place')}
        p = next((p for p in prefs if any(inside(v['lat'], v['lng'], rg) for rg in p['rings'])), None)
        if p: v['p'] = p['n']; villages.append(v)
if not prefs: raise SystemExit('Aucune préfecture trouvée')
out = {'prefs': prefs, 'villages': villages, 'source': 'OpenStreetMap (ODbL)', 'date': time.strftime('%Y-%m-%d')}
pathlib.Path('carte/plateaux.json').write_text(json.dumps(out, ensure_ascii=False, separators=(',',':')), encoding='utf-8')
print(len(prefs), 'préfectures,', len(villages), 'localités')
