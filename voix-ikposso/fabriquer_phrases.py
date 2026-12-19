# -*- coding: utf-8 -*-
"""Refait phrases-wabue.txt : expressions ikposso (2 mots ou plus) validées par Alexi,
tirées de mots/mots.tsv, lexique/1000-phrases.md et du lexique parlé d'index.html."""
import re, os, unicodedata
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
brut = []
for l in open(f"{R}/mots/mots.tsv", encoding="utf-8"):
    c = l.rstrip("\n").split("\t")
    if len(c) > 1: brut.append(c[1])
for l in open(f"{R}/lexique/1000-phrases.md", encoding="utf-8"):
    m = re.match(r"\|\s*\d+\s*\|([^|]+)\|", l)
    if m: brut.append(m.group(1))
brut += re.findall(r'\["[^"]*", "[^"]*", "([^"]+)", [\d.]+, [\d.]+\]', open(f"{R}/index.html", encoding="utf-8").read())
out = []  # ordre gardé : mots.tsv d'abord (prioritaire), puis 1000-phrases, puis lexique parlé
CLAVIER = str.maketrans({"ē": "ɛ", "Ē": "Ɛ", "ô": "ɔ", "Ô": "Ɔ"})  # lettres de clavier (décision d'Alexi)
for b in brut:
    for p in re.split(r"\bou\b|/|[.?!;]", b):
        p = " ".join(re.sub(r"[,:«»\"()-]", " ", p).split())
        if len(p.split()) >= 2:
            p = unicodedata.normalize("NFC", p).translate(CLAVIER)
            if p not in out: out.append(p)
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "phrases-wabue.txt"), "w", encoding="utf-8") as f:
    f.write("# Expressions ikposso du site WABƲƐ (mots.tsv, 1000-phrases, lexique parlé), validées par Alexi. Refaire avec fabriquer_phrases.py.\n")
    f.write("\n".join(out) + "\n")
print(len(out), "expressions")
