# Demande CLDR — ikposso (kpo)

But : faire entrer l'ikposso dans CLDR (Unicode), la base qui fournit jours, mois et dates aux téléphones et ordinateurs.

## Étapes
1. Données de base (« Core Data ») via le formulaire officiel CLDR :
   - code langue : `kpo` (ISO 639-3), écriture latine, région par défaut Togo (`kpo_Latn_TG`)
   - jeux de caractères (principal, auxiliaire, chiffres, ponctuation) — à valider par Alexi
   - pays et nombre de locuteurs (Togo, Ghana)
   - format horaire : 24 h (H), comme au Togo
2. Compte « Survey Tool » pour Alexi.
3. Au cycle suivant : niveau « Basic » (jours, mois, hier/aujourd'hui/demain, noms de langues et pays, etc.).

## Alphabet validé par Alexi (24 nov. 2026)
a b d ɖ e ǝ ɛ f g ɣ h ɩ k l m n ŋ o ɔ p r s t ʋ v w y z
Digrammes : dz gb kp ny ts
Tons (facultatifs) : á à · nasales ã ɛ̃ ɔ̃ ʋ̃
Auxiliaire (mots étrangers) : c i j q u x
(ŋ, ǝ et r confirmés comme lettres de l'ikposso ; tons et nasales gardés comme accents facultatifs.)

## Mots donnés par Alexi (niveau Basic)
- hier : adja · aujourd'hui : Émɩé · demain : ɛtsɛ
- semaine : ɛvalɩku · heure : ɩtɩɩ
- jours : Ɩmle, Ɛkpɛ… (voir widget) · samedi : Ewledʋyɩ
- mois : Ʋlatʋ… (voir widget)

## Locuteurs (sources publiques)
- Joshua Project : Togo ~281 000, Ghana ~14 000
- Wikipédia (Ethnologue/Kropp Dakubu) : 160 000 (2002)
- Wikipédia : semaine traditionnelle de cinq jours (à vérifier avec Alexi pour CLDR)

## Suivi
- 24 nov. 2026 : formulaire « Core data needed for new CLDR locale » envoyé par Alexi (compte adomalexi64@gmail.com) — engagement Basic : Yes ; locuteurs Togo 281 000 / Ghana 14 000 (Joshua Project) ; 24 h ; gauche→droite ; haut→bas.
- 24 nov. 2026 : demande de compte CLDR Submitter ID (Survey Tool) envoyée par Alexi ; réponse d'Unicode attendue sur adomalexi64@gmail.com.
- Note : les chiffres de locuteurs sont arrivés dans la case « contenu par défaut » du formulaire Core Data (région TG bien indiquée).

## Correction des exemplaires CLDR (décision d'Alexi, 10 déc. 2026)
Réponse à David Rowe (Unicode), brouillon https://github.com/unicode-org/cldr/blob/main/exemplars/main/kpo.xml
- ʊ (U+028A) remplacé par ʋ (U+028B), la lettre de l'ikposso
- ɖ ajouté (ɖ et d existent toutes les deux)
- i et u retirés des lettres principales : ce sont des lettres françaises → lettres auxiliaires
- dz, gb, kp, ny, ts sont bien des lettres de l'ikposso

Principales : [a b d ɖ {dz} e ǝ ɛ f g {gb} ɣ h ɩ k {kp} l m n {ny} ŋ o ɔ p r s t {ts} ʋ v w y z]
Auxiliaires : [c i j q u x]
Index : [A B D Ɖ {Dz} E Ǝ Ɛ F G {Gb} Ɣ H Ɩ K {Kp} L M N {Ny} Ŋ O Ɔ P R S T {Ts} Ʋ V W Y Z]

## 10 déc. 2026 — formulaire « Core data » renvoyé (Alexi)
kpo / Latn / TG, default content kpo_Latn_TG, organisation WABUƐ (Waboué), engagement Basic : oui. Population : TG ~147 000, GH ~13 000 (estimation 2002). Exemplaires corrigés (voir ci-dessus), chiffres 0-9, ponctuation française avec « ». Nom IANA : Ikposo (autres : Kposo, Akposo). Prochaine étape : accès au Survey Tool.
