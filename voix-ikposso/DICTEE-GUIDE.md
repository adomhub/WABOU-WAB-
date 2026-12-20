# 🎤 Dictée ikposso — guide simple

Carnet : `voix-ikposso/dictee_ikposso_colab.ipynb`

Ouvrir directement dans Google Colab (gratuit, avec un compte Gmail) :
https://colab.research.google.com/github/adomhub/WABOU-WAB-/blob/main/voix-ikposso/dictee_ikposso_colab.ipynb

## Étapes
1. Ouvrir le lien ci-dessus (de préférence sur un ordinateur).
2. Menu **Exécution → Modifier le type d'exécution → GPU T4** → Enregistrer.
3. Menu **Exécution → Tout exécuter**. Accepter l'accès à Google Drive quand il est demandé (étape 13).
4. Laisser tourner 2 à 4 heures, onglet ouvert.
5. Résultat : modèle dans Google Drive (`WABUE-dictee-ikposso`) + démo micro en bas de page.

## Ce que fait le carnet
- Télécharge 8 des 24 fichiers d'entraînement ikposso de WAXAL (≈ 4 800 phrases audio) — licence CC-BY-4.0.
- Met les textes dans l'orthographe WABƲƐ (ʊ → ʋ, ɪ → ɩ).
- Entraîne un adaptateur ikposso sur le modèle MMS de Meta (facebook/mms-1b-all).
- Mesure la qualité (WER = erreurs sur les mots, CER = erreurs sur les lettres).

## Ensuite
- Ajouter les voix de Mozilla Common Voice (ikposso) dès qu'elles seront publiées.
- Ajouter UGSpeechData si l'Université du Ghana donne son accord.
- Brancher la dictée dans le clavier et l'appli WABƲƐ.

## Correcteur (8 déc. 2026)
- `correcteur_dictee.py` + `mots-wabue.txt` (883 mots ikposso du site, validés par Alexi).
- La démo micro (étape 14 du carnet « morceaux ») affiche deux lignes : ce que le modèle entend, puis la version corrigée.
- Corrige : w/v/ʋ et y/ɣ confondus, tons oubliés, un mot coupé en deux ou deux mots collés, une lettre de travers (mots de 5 lettres et plus).
- Ne touche pas aux mots inconnus : il n'invente rien. Plus le dictionnaire grandit, plus la correction est bonne (refaire `mots-wabue.txt`).

## Correcteur amélioré (19 déc. 2026)
- Confond aussi o/ɔ et e/ɛ (le modèle les mélange souvent).
- Reconnaît les expressions validées du site (`phrases-wabue.txt`, tirées de `mots/mots.tsv`) même collées ou coupées : « ɩvʋa banɩzoyɛ » → « ɩvʋa ba nɩzɔ ɣɛ ».
- gl, ɣl et wl confondus (ils se ressemblent à l'oral, remarque d'Alexi) : « ɔlɔnʋglʋ » → « ɔlɔ nʋ wlʋ ».
- `phrases-wabue.txt` est refait par `fabriquer_phrases.py` (mots.tsv, 1000-phrases, lexique parlé ; ē → ɛ et ô → ɔ, lettres de clavier).

## Modèle de langue (20 déc. 2026)
- Case 15 du carnet « morceaux » : un trigramme ikposso (`lm_wabue.py`, Kneser-Ney, sans kenlm) appris sur toutes les phrases WAXAL d'entraînement + `phrases-wabue.txt`, utilisé par la recherche en faisceau (pyctcdecode).
- Réglage alpha/beta sur la 1re moitié des phrases de test, mesure sur la 2e moitié (résultat gardé dans Drive : `lm/reglage.json`).
- La démo micro de la case 15 montre : ce que le modèle entend → avec le modèle de langue → corrigé avec les mots de WABƲƐ.
- 20 déc. : pénalité des mots inconnus réglée (essais -10 et -4), et la démo garde la version qui retrouve une expression validée (ex. « ɔlɔ nʋ wlʋ »).

## Étape suivante : de nouvelles voix (recherche du 20 déc. 2026)
- **UGSpeechData (Université du Ghana)** : 1 000 h d'ikposso enregistrées (628 locuteurs, descriptions d'images), dont **environ 100 h transcrites**. Données : Science Data Bank, doi 10.57760/sciencedb.22298 (≈ 336 Go pour les 5 langues). Article : Wiafe et al., *Data in Brief* 61, 111880 (2025).
- **WAXAL (Google)** a été collecté avec l'Université de Ghana, avec la même méthode (images) : la partie ikposso transcrite de WAXAL vient très probablement de UGSpeechData. Les 14 721 phrases que la dictée connaît déjà correspondent donc sans doute à ces ~100 h transcrites. Pas de nouvelles phrases transcrites à attendre de ce côté (à confirmer avec le DCS HCI Lab).
- Les ~900 h **non transcrites** ne servent pas directement : il faudrait les faire transcrire par le modèle lui-même, ce qui n'est utile qu'avec un modèle bien meilleur que 60 %.
- **Vraie piste : nos propres voix**, du Togo, écrites en orthographe WABƲƐ et validées par Alexi : table `voix_banque` (avec accord du locuteur) et `pronunciations` du site, lexique parlé d'Alexi (106 mots). Au 20 déc. : 32 prononciations + 1 enregistrement dans la banque de voix.
- **Case 16** (20 déc.) : test de la dictée sur les voix validées de WABƲƐ (`test_voix_wabue.py`) : mots justes et erreurs de lettres, pour chaque étape (entendu, avec modèle de langue, corrigé).
