"""Prépare la carte de la région des Plateaux pour le site (carte/plateaux.json).
- Limites des 12 préfectures : geoBoundaries (licence ouverte, sur GitHub), car les serveurs Overpass sont souvent saturés.
- Villages : OpenStreetMap (Overpass, requête légère), si un serveur répond.
Même format que platFetch() dans index.html."""
import json, time, re, unicodedata, urllib.request, urllib.parse, pathlib
UA = {'User-Agent': 'WABUE-carte/1.0'}
def get(url, data=None, timeout=180):
    req = urllib.request.Request(url, data=data, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()
def norm(s): return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if unicodedata.category(c) != 'Mn').replace(' ', '').replace('-', '')
PLATEAUX = {norm(n): n for n in ['Agou','Akébou','Amou','Anié','Danyi','Est-Mono','Haho','Kloto','Kpélé','Moyen-Mono','Ogou','Wawa']}
geo = None
for url in ['https://github.com/wmgeolab/geoBoundaries/raw/main/releaseData/gbOpen/TGO/ADM2/geoBoundaries-TGO-ADM2_simplified.geojson',
            'https://github.com/wmgeolab/geoBoundaries/raw/main/releaseData/gbOpen/TGO/ADM2/geoBoundaries-TGO-ADM2.geojson']:
    try:
        geo = json.loads(get(url)); print('geoBoundaries OK', url, len(geo['features'])); break
    except Exception as e: print('geoBoundaries échec', url, e)
if not geo: raise SystemExit('geoBoundaries injoignable')
print('noms ADM2 :', sorted(f['properties'].get('shapeName','') for f in geo['features']))
def rings_of(geom):
    polys = geom['coordinates'] if geom['type'] == 'MultiPolygon' else [geom['coordinates']]
    out = []
    for poly in polys:
        ring = [[round(y, 4), round(x, 4)] for x, y in poly[0]]
        if len(ring) > 400: ring = [p for k, p in enumerate(ring) if k % 2 == 0 or k == len(ring) - 1]
        if len(ring) > 3: out.append(ring)
    return out
prefs = []
for f in geo['features']:
    n = f['properties'].get('shapeName', '')
    k = norm(n)
    hit = next((v for kk, v in PLATEAUX.items() if kk == k or kk in k or k in kk), None)
    if hit: prefs.append({'n': hit, 'rings': rings_of(f['geometry'])})
print(len(prefs), 'préfectures :', [p['n'] for p in prefs])
if len(prefs) < 8: raise SystemExit('Trop peu de préfectures trouvées')
def inside(lat, lng, ring):
    c = False; j = len(ring) - 1
    for i in range(len(ring)):
        yi, xi = ring[i]; yj, xj = ring[j]
        if ((yi > lat) != (yj > lat)) and (lng < (xj - xi) * (lat - yi) / ((yj - yi) or 1e-12) + xi): c = not c
        j = i
    return c
villages = []
Q = '[out:json][timeout:120];node["place"~"^(city|town|village|hamlet)$"](6.4,0.0,8.6,1.9);out;'
for attempt in range(3):
    for ep in ['https://overpass.private.coffee/api/interpreter', 'https://overpass-api.de/api/interpreter', 'https://overpass.kumi.systems/api/interpreter']:
        try:
            d = json.loads(get(ep, urllib.parse.urlencode({'data': Q}).encode(), 150))
            for e in d.get('elements', []):
                if e.get('type') == 'node' and e.get('tags', {}).get('name'):
                    v = {'n': e['tags'].get('name:fr') or e['tags']['name'], 'lat': round(e['lat'], 5), 'lng': round(e['lon'], 5), 'k': e['tags'].get('place')}
                    p = next((p for p in prefs if any(inside(v['lat'], v['lng'], rg) for rg in p['rings'])), None)
                    if p: v['p'] = p['n']; villages.append(v)
            print('villages OK', ep, len(villages)); break
        except Exception as e: print('villages échec', ep, e)
    if villages: break
    time.sleep(20)
old = pathlib.Path('carte/plateaux.json')
if not villages and old.exists():
    try: villages = json.loads(old.read_text(encoding='utf-8')).get('villages', [])
    except Exception: pass
out = {'prefs': prefs, 'villages': villages, 'source': 'geoBoundaries (CC BY 4.0) et OpenStreetMap (ODbL)', 'date': time.strftime('%Y-%m-%d')}
old.write_text(json.dumps(out, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
print('OK', len(prefs), 'préfectures,', len(villages), 'localités')
