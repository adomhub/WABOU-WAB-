# Génère une page par mot (mots/<slug>.html), l'index mots/index.html et le sitemap.
# Source : mots.tsv (fr \t ak \t en), extrait du dictionnaire validé de WABƲƐ.
import unicodedata, re, html, json, os
D=os.path.dirname(os.path.abspath(__file__))
B="https://adomhub.github.io/WABOU-WAB-/"
LINKS={"site":B,"fb":"https://www.facebook.com/share/1UvgwbjN4x/","tt":"https://www.tiktok.com/@alexi.adom2","wa":"https://chat.whatsapp.com/JHzoSRkxDvX62hcXfKQMwZ"}
TODAY="2026-12-10"
def key(s): return re.sub(r"\s+"," ",s.strip().rstrip(".").strip()).lower()
def slug(s):
    s=unicodedata.normalize("NFKD",s.lower().replace("œ","oe").replace("æ","ae"))
    s="".join(c for c in s if not unicodedata.combining(c))
    s=re.sub(r"[^a-z0-9]+","-",s).strip("-")
    return s[:70].strip("-") or "mot"
groups={}
for line in open(os.path.join(D,"mots.tsv"),encoding="utf-8"):
    p=line.rstrip("\n").split("\t")
    if len(p)<2 or not p[0].strip() or not p[1].strip(): continue
    fr,ak=p[0].strip(),p[1].strip(); en=p[2].strip() if len(p)>2 else ""
    g=groups.setdefault(key(fr),{"fr":fr[0].upper()+fr[1:],"ak":[],"en":""})
    if ak not in g["ak"]: g["ak"].append(ak)
    if en and not g["en"]: g["en"]=en
items=sorted(groups.values(),key=lambda g:slug(g["fr"]))
used=set()
for g in items:
    s=slug(g["fr"]); b=s; n=2
    while s in used: s=f"{b}-{n}"; n+=1
    used.add(s); g["slug"]=s
e=html.escape
CSS="""body{margin:0;font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;background:#0f3d2e;color:#1d2a22}
.top{text-align:center;padding:22px 16px 6px;color:#fff}.top img{width:64px;height:64px;border-radius:16px}
.brand{font-size:30px;font-weight:800;color:#f2c14e;letter-spacing:1px;text-decoration:none;display:block}
.card{background:#fffaf0;max-width:560px;margin:14px auto;border-radius:18px;padding:22px 20px;box-shadow:0 6px 20px rgba(0,0,0,.25)}
h1{font-size:20px;margin:0 0 6px;color:#7a4a1e}.ak{font-size:38px;font-weight:800;color:#0f3d2e;margin:10px 0}
.lbl{font-size:13px;text-transform:uppercase;letter-spacing:.06em;color:#8a7a66;margin-top:14px}.val{font-size:19px}
.btn{display:block;text-align:center;background:#7a4a1e;color:#fff;text-decoration:none;font-weight:700;padding:14px;border-radius:12px;margin-top:18px}
.slogan{background:#f2c14e;color:#0f3d2e;font-weight:800;text-align:center;border-radius:12px;padding:12px;margin-top:16px}
.more a{display:inline-block;margin:4px 6px 4px 0;padding:6px 10px;background:#efe6d4;border-radius:20px;color:#0f3d2e;text-decoration:none;font-size:15px}
.foot{max-width:560px;margin:0 auto 30px;color:#d9e6dc;font-size:14px;text-align:center;line-height:1.9}.foot a{color:#f2c14e}
.az{font-size:18px;font-weight:800;color:#7a4a1e;margin:18px 0 6px}ul{padding-left:18px;margin:0}li{margin:5px 0}li a{color:#0f3d2e}"""
def foot(rel):
    return f"""<div class="foot">WABƲƐ (Waboué) — la langue et la culture du peuple akposso<br>
Wawa · Amou · Ogou (Togo) · Jasikan · Kadjebi (Ghana) · diaspora<br>
<a href="{rel}">🌐 Ouvrir WABƲƐ</a> · <a href="{LINKS['fb']}">Facebook</a> · <a href="{LINKS['tt']}">TikTok</a> · <a href="{LINKS['wa']}">WhatsApp</a><br>
<a href="{rel}mots/">📖 Tous les mots ikposso / All Ikposso words</a></div>"""
def head(title,desc,url,rel,extra=""):
    return f"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{url}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{B}icon-512.png"><meta property="og:type" content="website"><link rel="icon" href="{rel}icon-192.png">
<style>{CSS}</style>{extra}</head><body>
<div class="top"><a href="{rel}"><img src="{rel}icon-192.png" alt="Logo WABƲƐ"></a><a class="brand" href="{rel}">WABƲƐ</a>
<div style="opacity:.85;font-size:14px">Dictionnaire ikposso · Ikposso dictionary</div></div>"""
os.makedirs(D,exist_ok=True)
for i,g in enumerate(items):
    ak=" / ".join(g["ak"]); fr=g["fr"]; en=g["en"]
    url=f"{B}mots/{g['slug']}.html"
    title=f"« {fr} » en ikposso : {ak} — WABƲƐ"
    desc=f"Comment dire « {fr} » en ikposso (akposso) : {ak}."+(f" In English: {en}." if en else "")+" Dictionnaire français-ikposso de WABƲƐ, peuple akposso du Togo et du Ghana."
    ld={"@context":"https://schema.org","@type":"DefinedTerm","name":ak,"inLanguage":"kpo","description":f"{fr}"+(f" / {en}" if en else ""),"url":url,
        "inDefinedTermSet":{"@type":"DefinedTermSet","name":"Dictionnaire français-ikposso WABƲƐ","url":B+"mots/"}}
    near=[items[j] for j in range(max(0,i-4),min(len(items),i+5)) if j!=i]
    more="".join(f'<a href="{n["slug"]}.html">{e(n["fr"])}</a>' for n in near)
    body=f"""<div class="card"><h1>« {e(fr)} » en ikposso</h1>
<div class="ak" lang="kpo">{e(ak)}</div>
<div class="lbl">Français</div><div class="val">{e(fr)}</div>
{f'<div class="lbl">English</div><div class="val" lang="en">{e(en)}</div>' if en else ''}
<div class="lbl">Langue</div><div class="val">Ikposso (akposso, kposo) — code kpo</div>
<a class="btn" href="../">🔊 Écouter et apprendre dans WABƲƐ / Learn it in WABƲƐ</a>
<div class="slogan">ENSEMBLE, GARDONS NOTRE LANGUE VIVANTE !</div>
<div class="lbl">Autres mots / More words</div><div class="more">{more}</div></div>"""
    open(os.path.join(D,g["slug"]+".html"),"w",encoding="utf-8").write(
        head(title,desc,url,"../",f'<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>')+body+foot("../")+"</body></html>")
# index
letters={}
for g in items: letters.setdefault((g["slug"][0].upper() if g["slug"][0].isalpha() else "0-9"),[]).append(g)
lst=""
for L in sorted(letters,key=lambda x:(x=="0-9",x)):
    lst+=f'<div class="az">{L}</div><ul>'+"".join(f'<li><a href="{g["slug"]}.html">{e(g["fr"])}</a> — <span lang="kpo">{e(" / ".join(g["ak"]))}</span></li>' for g in letters[L])+"</ul>"
idx=head("Dictionnaire français-ikposso en ligne — WABƲƐ",f"{len(items)} mots et expressions en ikposso (akposso), avec le français et l'anglais. Dictionnaire de WABƲƐ pour le peuple akposso du Togo et du Ghana.",B+"mots/","../")
idx+=f"""<div class="card"><h1>Dictionnaire français-ikposso</h1><p>{len(items)} mots et expressions de la langue ikposso, vérifiés pour WABƲƐ. <span lang="en">{len(items)} Ikposso words and expressions, with French and English.</span></p>
<a class="btn" href="../">➕ Proposer un mot qui manque / Suggest a missing word</a>{lst}
<div class="slogan">ENSEMBLE, GARDONS NOTRE LANGUE VIVANTE !</div></div>"""+foot("../")+"</body></html>"
open(os.path.join(D,"index.html"),"w",encoding="utf-8").write(idx)
# sitemap
root=os.path.dirname(D)
sm='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
for u,p in [("","1.0"),("mots/","0.9"),("confidentialite.html","0.3")]+[("mots/"+g["slug"]+".html","0.6") for g in items]:
    sm+=f"  <url><loc>{B}{u}</loc><lastmod>{TODAY}</lastmod><priority>{p}</priority></url>\n"
sm+="</urlset>\n"
for f in ("sitemap.xml","sitemap-wabue.xml"): open(os.path.join(root,f),"w",encoding="utf-8").write(sm)
print(len(items),"pages")
