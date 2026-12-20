# -*- coding: utf-8 -*-
"""Correcteur de la dictée ikposso de WABƲƐ.

La dictée (modèle MMS + adaptateur ikposso) confond encore w/v, y/ɣ, et colle ou coupe des mots.
Ce correcteur compare chaque mot dicté aux mots ikposso déjà validés par Alexi sur le site
(fichier mots-wabue.txt, à côté de ce fichier) :
  1. mot connu → on le garde ;
  0. une expression validée du site (même avec une lettre oubliée, ex. « ɔlnʋglʋ ») (ex. « ba nɩzɔ ɣɛ »), dite collée ou coupée → on l'écrit comme sur le site
     (fichier phrases-wabue.txt) ;
  2. même mot en confondant w/v/ʋ, y/ɣ, o/ɔ, e/ɛ et sans les tons → on prend l'écriture connue ;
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
    """Clé « lâche » : sans tons, w/v/ʋ, y/ɣ, o/ɔ, e/ɛ et gl/ɣl/wl confondus."""
    m = unicodedata.normalize("NFD", propre(m))
    m = "".join(c for c in m if not unicodedata.combining(c))
    m = m.translate(str.maketrans({"w": "v", "ʋ": "v", "ɣ": "y", "ɔ": "o", "ɛ": "e"}))
    # gl, ɣl et wl se ressemblent à l'oral (ex. « ɔlɔ nʋ wlʋ » entendu « ɔlɔnʋglʋ »)
    return m.replace("gl", "vl").replace("yl", "vl")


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


def _sans_tons(m):
    return unicodedata.normalize("NFC", "".join(c for c in unicodedata.normalize("NFD", m) if unicodedata.category(c) != "Mn"))


def _une_lettre(a, b):
    """Vrai si a et b diffèrent d'une seule lettre (oubliée, en trop ou changée)."""
    if a == b:
        return True
    if len(a) == len(b):
        return sum(x != y for x, y in zip(a, b)) == 1
    if len(a) > len(b):
        a, b = b, a
    for i in range(len(b)):
        if b[:i] + b[i + 1:] == a:
            return True
    return False


class Correcteur:
    def __init__(self, mots, phrases=()):
        self.freq = Counter(propre(m) for m in mots if m)
        self.connus = set(self.freq)
        self.par_cle = {}
        self.par_base = {}  # même mot sans les tons, mêmes lettres (ɛ reste ɛ)
        for m in sorted(self.connus, key=lambda x: -self.freq[x]):
            self.par_cle.setdefault(lache(m), m)
            self.par_base.setdefault(_sans_tons(m), m)
        # expressions de 2 mots ou plus, retrouvées même collées ou coupées autrement
        self.expr = {}
        for p in phrases:
            p = " ".join(propre(p).replace(",", " ").replace(".", " ").split())
            if len(p.split()) >= 2:
                self.expr.setdefault(lache(p).replace(" ", ""), p)

    @classmethod
    def depuis_fichier(cls, chemin=None):
        chemin = chemin or os.path.join(os.path.dirname(os.path.abspath(__file__)), "mots-wabue.txt")
        with open(chemin, encoding="utf-8") as f:
            mots = [l.strip() for l in f if l.strip() and not l.startswith("#")]
        fp = os.path.join(os.path.dirname(os.path.abspath(chemin)), "phrases-wabue.txt")
        phrases = []
        if os.path.exists(fp):
            with open(fp, encoding="utf-8") as f:
                phrases = [l.strip() for l in f if l.strip() and not l.startswith("#")]
        return cls(mots, phrases)

    def _connu(self, m):
        if m in self.connus:
            return m
        # d'abord les mêmes lettres (sans les tons), puis seulement les lettres qui se ressemblent
        return self.par_base.get(_sans_tons(m)) or self.par_cle.get(lache(m))

    def _proche(self, m):
        k = lache(m)
        if len(k) < 5:
            return None
        trouves = {self.par_cle[c] for c in self.par_cle if abs(len(c) - len(k)) <= 1 and _dist1(k, c)}
        return trouves.pop() if len(trouves) == 1 else None

    def _expr_proche(self, cle):
        """Expression validée à une seule lettre près (clé de 7 lettres ou plus), si elle est la seule."""
        if len(cle) < 7:
            return None
        vus = {p for k, p in self.expr.items() if abs(len(k) - len(cle)) <= 1 and _une_lettre(k, cle)}
        return vus.pop() if len(vus) == 1 else None

    def corriger(self, texte):
        mots = propre(texte).split()
        sortie, i = [], 0
        while i < len(mots):
            # une expression validée, en 1 à 4 morceaux dictés ? (la plus longue d'abord)
            trouve = None
            for n in range(min(4, len(mots) - i), 0, -1):
                if all(lache(w) in self.par_cle for w in mots[i:i + n]):
                    continue  # des mots déjà connus restent tels quels (pas de recollage en « expression »)
                p = self.expr.get(lache("".join(mots[i:i + n])))
                if p:
                    trouve = (p, n); break
            if not trouve and not all(lache(w) in self.par_cle for w in mots[i:i + 4]):
                # une seule lettre oubliée, en trop ou changée dans une expression assez longue
                for n in range(min(4, len(mots) - i), 0, -1):
                    p = self._expr_proche(lache("".join(mots[i:i + n])))
                    if p:
                        trouve = (p, n); break
            if trouve:
                sortie.append(trouve[0]); i += trouve[1]; continue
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
    for essai in ["ɩwʋao avle mʋanɩ", "azɔyɛ nʋmɛ", "ɩvʋaoavlē", "evɩdze wanɩ", "ewlese", "ɩvʋa banɩzoyɛ", "ɔlɔnʋglʋ", "ɔlnʋglʋ"]:
        print(essai, "→", c.corriger(essai))
