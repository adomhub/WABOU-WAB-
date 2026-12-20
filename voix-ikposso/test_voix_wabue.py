# -*- coding: utf-8 -*-
"""Test de la dictée sur les voix de WABƲƐ (Togo) : prononciations et banque de voix validées par Alexi.

Lit seulement les enregistrements approuvés (lecture publique du site), les convertit en 16 kHz
avec ffmpeg, puis compare 3 sorties au mot attendu :
  1. ce que le modèle entend, 2. avec le modèle de langue, 3. corrigé avec les mots de WABƲƐ.
Les tons, les majuscules et les espaces ne comptent pas ; « A / B » veut dire que les deux écritures sont justes.
Beaucoup d'enregistrements disent le mot 2 ou 3 fois (« ɛna… ɛna ») : la répétition est acceptée.
"""
import json, os, re, subprocess, tempfile, unicodedata, urllib.request

URL = "https://wyssiljzdvsxlnylqcia.supabase.co"
INDEX = "https://raw.githubusercontent.com/adomhub/WABOU-WAB-/main/index.html"
# anciennes écritures du clavier (È = Ɛ, Ô = Ɔ, décision d'Alexi)
CLAVIER = str.maketrans({"È": "Ɛ", "è": "ɛ", "Ô": "Ɔ", "ô": "ɔ", "ē": "ɛ", "Ē": "Ɛ"})


def _cle_publique():
    src = urllib.request.urlopen(INDEX).read().decode("utf-8")
    return re.search(r"sb_publishable_[A-Za-z0-9_-]+", src).group(0)


def _lire(table, champs):
    k = _cle_publique()
    req = urllib.request.Request(f"{URL}/rest/v1/{table}?select={champs}&approuve=eq.true",
                                 headers={"apikey": k, "Authorization": "Bearer " + k})
    return json.load(urllib.request.urlopen(req))


def enregistrements():
    """Liste (texte ikposso attendu, sens français, lien audio) des voix validées."""
    out = [(r["word_ak"], r.get("word_fr") or "", r["audio_url"]) for r in _lire("pronunciations", "word_ak,word_fr,audio_url")]
    out += [(r["texte_ak"], r.get("sens_fr") or "", r["audio_url"]) for r in _lire("voix_banque", "texte_ak,sens_fr,audio_url")]
    return [o for o in out if o[0] and o[2]]


def charger_16k(lien):
    """Télécharge un enregistrement (webm, mp3…) et le rend en tableau 16 kHz mono."""
    import numpy as np
    with tempfile.TemporaryDirectory() as d:
        src, wav = os.path.join(d, "in"), os.path.join(d, "out.wav")
        urllib.request.urlretrieve(lien, src)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", src, "-ac", "1", "-ar", "16000", wav], check=True)
        import soundfile as sf
        son, _ = sf.read(wav, dtype="float32")
    return np.asarray(son)


def cle(t, normalise):
    """Texte comparable : écriture WABƲƐ, sans tons, sans majuscules ni ponctuation."""
    t = normalise((t or "").translate(CLAVIER))
    t = "".join(c for c in unicodedata.normalize("NFD", t) if unicodedata.category(c) != "Mn")
    return " ".join(unicodedata.normalize("NFC", t).split())


def _distance(a, b):
    p = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        q = [i]
        for j, y in enumerate(b, 1):
            q.append(min(p[j] + 1, q[j - 1] + 1, p[j - 1] + (x != y)))
        p = q
    return p[-1]


def tester(model, processor, DEC, CORRECTEUR, normalise, propre, choisir):
    import numpy as np, torch
    recs = enregistrements()
    print(f"{len(recs)} enregistrements validés de WABƲƐ\n")
    etapes = ["entendu", "avec LM", "corrigé"]
    justes = {e: 0 for e in etapes}; err = {e: 0 for e in etapes}; lettres = 0
    for ak, fr, lien in recs:
        try:
            son = charger_16k(lien)
        except Exception as e:
            print(f"⚠️ son illisible pour « {ak} » ({e})"); continue
        entree = processor(son, sampling_rate=16000, return_tensors="pt").input_values.to(model.device)
        with torch.no_grad():
            lp = torch.log_softmax(model(entree).logits[0], -1).cpu().numpy()
        brut = propre(processor.decode(np.argmax(lp, -1)))
        avec = propre(DEC.decode(lp, beam_width=30))
        fin = choisir(CORRECTEUR, brut, avec)
        alt = [cle(x, normalise).replace(" ", "") for x in re.split(r"\s*/\s*", ak) if x.strip()]
        # le mot dit 1, 2 ou 3 fois ; « A / B » dits l'un après l'autre aussi
        bons = [a * k for a in alt for k in (1, 2, 3)] + ["".join(alt), "".join(alt) * 2]
        ligne = []
        for e, h in zip(etapes, [brut, avec, fin]):
            hc = cle(h, normalise).replace(" ", "")
            d, ref = min((_distance(hc, b), b) for b in bons)
            err[e] += d
            ok = hc in bons
            justes[e] += ok
            ligne.append(("✅ " if ok else "❌ ") + h)
        lettres += len(min((b for b in bons), key=lambda b: _distance(cle(fin, normalise).replace(" ", ""), b)))
        print(f"« {ak} » ({fr})\n   " + " | ".join(ligne))
    n = len(recs)
    print("\n📊 Mots justes sur les voix de WABƲƐ :")
    for e in etapes:
        print(f"   {e:8s} : {justes[e]}/{n} justes, erreurs lettres {100 * err[e] / max(lettres, 1):.0f} %")
