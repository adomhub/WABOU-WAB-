# -*- coding: utf-8 -*-
"""Modèle de langue ikposso de WABƲƐ pour la dictée (sans kenlm, tout en Python).

Un modèle « trigramme » apprend, à partir de textes ikposso, quelles suites de mots existent.
Pendant la dictée, la recherche en faisceau (pyctcdecode) l'utilise pour mieux couper
et coller les mots (« yovonɩ » → « yovo nɩ »).

Lissage : Kneser-Ney interpolé (remise d = 0,75), avec mot inconnu possible.
Les scores sont en log10, comme kenlm, pour rester compatible avec pyctcdecode.
"""
import math
from collections import defaultdict

from pyctcdecode.alphabet import Alphabet
from pyctcdecode.constants import AVG_TOKEN_LEN, LOG_BASE_CHANGE_FACTOR
from pyctcdecode.decoder import BeamSearchDecoderCTC
from pyctcdecode.language_model import AbstractLanguageModel

try:
    from pygtrie import CharTrie
except ImportError:  # pragma: no cover
    CharTrie = None

BOS, EOS = "<s>", "</s>"


class Trigramme:
    """Trigramme Kneser-Ney interpolé, appris sur une liste de phrases (mots séparés par des espaces)."""

    def __init__(self, phrases, d=0.75):
        self.d = d
        c3 = defaultdict(int)
        for p in phrases:
            m = [BOS, BOS] + p.split() + [EOS]
            for i in range(2, len(m)):
                c3[(m[i - 2], m[i - 1], m[i])] += 1
        # comptes du trigramme
        self.c3 = c3
        self.c3_ctx = defaultdict(int)      # c(u v ·)
        self.n3_ctx = defaultdict(int)      # N1+(u v ·)
        cont2 = defaultdict(set)            # (v, w) -> contextes u différents
        for (u, v, w), c in c3.items():
            self.c3_ctx[(u, v)] += c
            self.n3_ctx[(u, v)] += 1
            cont2[(v, w)].add(u)
        # bigramme « de continuation »
        self.c2 = {k: len(s) for k, s in cont2.items()}
        self.c2_ctx = defaultdict(int)
        self.n2_ctx = defaultdict(int)
        cont1 = defaultdict(set)
        for (v, w), c in self.c2.items():
            self.c2_ctx[v] += c
            self.n2_ctx[v] += 1
            cont1[w].add(v)
        # unigramme de continuation
        self.c1 = {w: len(s) for w, s in cont1.items()}
        self.c1_tot = sum(self.c1.values())
        self.mots = {w for w in self.c1 if w not in (BOS, EOS)}
        self.V = len(self.c1) + 1  # + mot inconnu

    def _p1(self, w):
        # mélange continuation + uniforme (le mot inconnu garde une petite chance)
        lam = 0.05
        return (1 - lam) * self.c1.get(w, 0) / self.c1_tot + lam / self.V

    def _p2(self, v, w):
        tot = self.c2_ctx.get(v, 0)
        if tot == 0:
            return self._p1(w)
        return (max(self.c2.get((v, w), 0) - self.d, 0) / tot
                + self.d * self.n2_ctx[v] / tot * self._p1(w))

    def log10p(self, u, v, w):
        tot = self.c3_ctx.get((u, v), 0)
        if tot == 0:
            p = self._p2(v, w)
        else:
            p = (max(self.c3.get((u, v, w), 0) - self.d, 0) / tot
                 + self.d * self.n3_ctx[(u, v)] / tot * self._p2(v, w))
        return math.log10(p)


class LMWabue(AbstractLanguageModel):
    """Branche le trigramme dans pyctcdecode (mêmes règles de score que son LanguageModel kenlm)."""

    def __init__(self, tri, alpha=0.5, beta=1.0, unk_score_offset=-10.0):
        self.tri = tri
        self.alpha, self.beta, self.unk_score_offset = alpha, beta, unk_score_offset
        self._trie = CharTrie.fromkeys(sorted(tri.mots, key=len)) if CharTrie else None

    @property
    def order(self):
        return 3

    def get_start_state(self):
        return (BOS, BOS)

    def score_partial_token(self, partial_token):
        oov = 1.0 if self._trie is None else float(self._trie.has_node(partial_token) == 0)
        s = self.unk_score_offset * oov
        if len(partial_token) > AVG_TOKEN_LEN:
            s = s * len(partial_token) / AVG_TOKEN_LEN
        return s

    def score(self, prev_state, word, is_last_word=False):
        u, v = prev_state
        s = self.tri.log10p(u, v, word)
        if word not in self.tri.mots:
            s += self.unk_score_offset
        fin = (v, word)
        if is_last_word:
            s += self.tri.log10p(v, word, EOS)
        return self.alpha * s * LOG_BASE_CHANGE_FACTOR + self.beta, fin

    def reset_params(self, **params):
        for k in ("alpha", "beta", "unk_score_offset"):
            if params.get(k) is not None:
                setattr(self, k, float(params[k]))


def etiquettes(vocab):
    """Liste des lettres dans l'ordre des numéros du modèle : « | » devient espace, [PAD] le blanc CTC.
    `vocab` doit être le vocabulaire COMPLET du tokenizer (processor.tokenizer.get_vocab()),
    car il ajoute <s> et </s> à la fin : le modèle a donc quelques sorties de plus que vocab.json."""
    n = max(vocab.values()) + 1
    out = [None] * n
    for c, i in vocab.items():
        out[i] = " " if c == "|" else "" if c == "[PAD]" else "⁇" if c == "[UNK]" else c
    # numéros spéciaux ou vides : un symbole unique, jamais écrit
    for i, c in enumerate(out):
        if c is None or (len(c) > 1 and c.startswith("<")):
            out[i] = f"⁇{i}"
    return out


def nettoyer(texte):
    """Enlève les symboles spéciaux (⁇…) éventuels du texte décodé."""
    import re
    return " ".join(re.sub(r"⁇\d*", " ", texte).split())


def faire_decodeur(vocab, phrases, alpha=0.5, beta=1.0, unk=-4.0):
    """Décodeur pyctcdecode avec le trigramme ikposso appris sur `phrases`.
    `unk` : pénalité d'un mot inconnu (trop forte, le décodeur efface des mots vrais comme « wlʋ »)."""
    tri = Trigramme([p for p in phrases if p.strip()])
    return BeamSearchDecoderCTC(Alphabet.build_alphabet(etiquettes(vocab)), LMWabue(tri, alpha, beta, unk))


def choisir(correcteur, brut, avec):
    """Texte final de la démo : on corrige les deux versions (sans et avec modèle de langue), puis :
    1. celle qui retrouve une expression validée de WABƲƐ gagne ;
    2. sinon celle qui a le moins de mots inconnus ;
    3. à égalité : pour un mot ou une phrase très courte (4 mots ou moins), la version la moins coupée, puis la version sans modèle de langue,
       car le modèle de langue a appris sur des phrases longues et abîme souvent les mots isolés."""
    cb, ca = correcteur.corriger(brut), correcteur.corriger(avec)
    expr = set(getattr(correcteur, "expr", {}).values())
    a_expr = lambda t: any(e in t for e in expr)
    if a_expr(cb) != a_expr(ca):
        return cb if a_expr(cb) else ca
    inconnus = lambda t: sum(1 for w in t.split() if not correcteur._connu(w))
    ib, ia = inconnus(cb), inconnus(ca)
    if ib != ia:
        return cb if ib < ia else ca
    if len(cb.split()) != len(ca.split()) and max(len(cb.split()), len(ca.split())) <= 4:
        return min((cb, ca), key=lambda t: len(t.split()))  # mot isolé : ne pas le couper en morceaux
    return cb if len(cb.split()) <= 4 else ca
