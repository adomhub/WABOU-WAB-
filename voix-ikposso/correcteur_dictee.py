# -*- coding: utf-8 -*-
"""Correcteur de la dictée ikposso de WABƲƐ.

La dictée (modèle MMS + adaptateur ikposso) confond encore w/v, y/ɣ, et colle ou coupe des mots.
Ce correcteur compare chaque mot dicté aux mots ikposso déjà validés par Alexi sur le site
(fichier mots-wabue.txt, à côté de ce fichier) :
  1. mot connu → on le garde ;
  2. même mot en confondant w/v/ʋ, y/ɣ et sans les tons → on prend l'écriture connue ;
  3. un mot coupé en deux ou deux mots collés → on recolle / on coupe si ça donne des mots connus ;
  4. une seule lettre de différence (mots de 5 lettres ou plus) → on corrige si un seul mot connu correspond.
Sinon on laisse le mot tel quel (on n'invente jamais).
"""
import unicodedata, re, os
from collections import Counter

SOSIES = {"ι": "ɩ", "ı": "ɩ", "ɪ": "ɩ", "i": "ɩ", "ʊ": "ʋ", "u": "ʋ"}


def propre(t):
    t = unicodedata.normalize("NFD", (t or "").lower())
    for a, b in SOSIES.items():
        t = t.replace(a, b)
    return unicodedata.normalize("NFC", t)


def lache(m):
    """Clé « lâche » : sans tons, w/v/ʋ et y/ɣ confondus."""
    m = unicodedata.normalize("NFD", propre(m))
    m = "".join(c for c in m if not unicodedata.combining(c))
    return m.translate(str.maketrans({"w": "v", "ʋ": "v", "ɣ": "y"}))


def _dist1(a, b):
    """Vrai si a et b diffèrent d'au plus une lettre (ajout, retrait ou remplacement)."""
    if a == b:
        return True
    la, lb = len(a), len(b)
    if abs(la - lb) > 1:
        return False
    i = 0
    while i < min(la, lb) and a[i] == b[i]:
        i += 1
    if la == lb:
        return a[i + 1:] == b[i + 1:]
    if la > lb:
        return a[i + 1:] == b[i:]
    return a[i:] == b[i + 1:]


class Correcteur:
    def __init__(self, mots):
        self.freq = Counter(propre(m) for m in mots if m)
        self.connus = set(self.freq)
        self.par_cle = {}
        for m in sorted(self.connus, key=lambda x: -self.freq[x]):
            self.par_cle.setdefault(lache(m), m)

    @classmethod
    def depuis_fichier(cls, chemin=None):
        chemin = chemin or os.path.join(os.path.dirname(os.path.abspath(__file__)), "mots-wabue.txt")
        with open(chemin, encoding="utf-8") as f:
            return cls([l.strip() for l in f if l.strip() and not l.startswith("#")])

    def _connu(self, m):
        if m in self.connus:
            return m
        return self.par_cle.get(lache(m))

    def _proche(self, m):
        k = lache(m)
        if len(k) < 5:
            return None
        trouves = {self.par_cle[c] for c in self.par_cle if abs(len(c) - len(k)) <= 1 and _dist1(k, c)}
        return trouves.pop() if len(trouves) == 1 else None

    def corriger(self, texte):
        mots = propre(texte).split()
        sortie, i = [], 0
        while i < len(mots):
            m = mots[i]
            bon = self._connu(m)
            # un mot coupé en deux par erreur ? (seulement si les deux morceaux sont inconnus)
            if not bon and i + 1 < len(mots) and not self._connu(mots[i + 1]):
                colle = self._connu(m + mots[i + 1])
                if colle:
                    sortie.append(colle); i += 2; continue
            if bon:
                sortie.append(bon); i += 1; continue
            # un mot à couper en deux mots connus ?
            coupe = None
            for j in range(2, len(m) - 1):
                a, b = self._connu(m[:j]), self._connu(m[j:])
                if a and b:
                    coupe = a + " " + b; break
            if coupe:
                sortie.append(coupe); i += 1; continue
            sortie.append(self._proche(m) or m); i += 1
        return " ".join(sortie)


if __name__ == "__main__":
    c = Correcteur.depuis_fichier()
    for essai in ["ɩwʋao avle mʋanɩ", "azɔyɛ nʋmɛ", "ɩvʋaoavlē", "evɩdze wanɩ", "ewlese"]:
        print(essai, "→", c.corriger(essai))
