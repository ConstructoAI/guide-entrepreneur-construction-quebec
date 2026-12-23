# Guide complet de l'entrepreneur en construction au Québec

**[Lire le guide en français](https://constructoai.github.io/guide-entrepreneur-construction-quebec/)** | **[Read the guide in English](https://constructoai.github.io/guide-entrepreneur-construction-quebec/en/)**

**[Faire le pré-examen RBQ et GCR](https://constructoai.github.io/guide-entrepreneur-construction-quebec/pre-examen/)** | **[Take the RBQ and GCR practice exam](https://constructoai.github.io/guide-entrepreneur-construction-quebec/en/practice-exam/)**

![Aperçu du guide](og-image.png)

Un guide gratuit pour démarrer et gérer une entreprise de construction au Québec, en résidentiel et en petit commercial. C'est une gracieuseté de [Constructo AI](https://constructoai.ca/). *(English below.)*

## Ce qu'il contient

- **Démarrer** : plan d'affaires, licence RBQ, CCQ, CNESST, permis, taxes, assurances et garanties
- **Vendre** : trouver des clients, calculer son taux horaire, répartir le coût d'une maison neuve, soumissionner, signer, se faire payer
- **Réaliser** : gérer le chantier, bâtir son équipe, choisir ses outils
- **Grandir** : liquidités, impôts, financement, relève
- **Consulter** : calendrier de 2027, glossaire français-anglais, numéros utiles, table des lois et règlements cités

Il comprend aussi six calculateurs, des listes à cocher et dix modèles Word : soumission, contrat, avenant, sous-contrat, journal de chantier, demande de paiement, réception, quittance, dénonciation de contrat et mise en demeure.

| | Français | English |
| --- | --- | --- |
| Page web | [Ouvrir](https://constructoai.github.io/guide-entrepreneur-construction-quebec/) | [Open](https://constructoai.github.io/guide-entrepreneur-construction-quebec/en/) |
| PDF | [Télécharger](guide-entrepreneur-construction-quebec.pdf) | [Download](quebec-construction-contractors-guide.pdf) |
| Modèles Word | [modeles/fr](modeles/fr) | [modeles/en](modeles/en) |
| Pré-examen | [Commencer](https://constructoai.github.io/guide-entrepreneur-construction-quebec/pre-examen/) | [Start](https://constructoai.github.io/guide-entrepreneur-construction-quebec/en/practice-exam/) |

## Le pré-examen

Le [pré-examen](https://constructoai.github.io/guide-entrepreneur-construction-quebec/pre-examen/) tire au hasard 50, 100 ou 200 questions d'une banque de 1000. Il couvre les quatre examens de la RBQ (administration, sécurité, gestion de projets et de chantiers, exécution de travaux en 1.1.1) et les règles de la garantie GCR. Chaque réponse est expliquée, avec sa source.

Les questions ont été écrites pour ce guide. Elles ne viennent ni de la RBQ ni de GCR, qui ne fait d'ailleurs passer aucun examen. Réussir ici ne garantit pas de réussir l'examen de la RBQ.

## À lire avant d'agir

Le guide donne de l'information générale, vérifiée le 23 décembre 2026, avec les taux de 2027. Il ne remplace pas l'avis d'un avocat, d'un notaire ou d'un CPA. Ce n'est pas une publication de la RBQ, de la CCQ, de la CNESST ni d'un autre organisme public.

## Signaler une erreur

[Ouvrez une demande](https://github.com/ConstructoAI/guide-entrepreneur-construction-quebec/issues) avec la section, le passage à corriger et le lien vers la source officielle.

## Mettre le guide à jour

Les textes sont dans `contenu/fr` et `contenu/en`, un fichier par section. Les deux langues ont la même structure : une correction se fait dans les deux fichiers.

```bash
pip install -r outils/requirements.txt
python outils/verifier.py        # compare le français et l'anglais
python outils/dessiner.py        # redessine les figures chiffrées
python outils/modeles_word.py    # refait les modèles Word à partir de la section 15
python outils/construire.py      # assemble index.html et en/index.html
node outils/tester.mjs           # vérifie les calculateurs
node outils/pdf.mjs              # refait les deux PDF (Chrome requis)
```

Le pré-examen a ses propres fichiers. Les questions sont dans `contenu/examen`, un fichier par matière, avec le français et l'anglais côte à côte. La bonne réponse est la première, et la page mélange les choix.

```bash
python outils/examen.py              # contrôle les questions : format, calculs, nombres, articles cités
python outils/construire_examen.py   # assemble pre-examen/index.html et en/practice-exam/index.html
node outils/tester_examen.mjs        # vérifie le tirage, les notes et les deux pages
```

Deux autres outils : `liens_anglais.py` cherche la page anglaise d'une nouvelle source, et `verifier_liens.py` ouvre chaque lien et chaque article de loi cité.

La table des lois de la section 16 se fait toute seule, à partir des liens du texte. Une loi citée pour la première fois demande seulement son titre officiel, dans `gabarit/lois.json`.

**Ce qui change chaque année**

| Quand | Quoi | Où |
| --- | --- | --- |
| 1er janvier | Tarifs de la RBQ | Section 2 et `gabarit/calculs.js` |
| 1er janvier | Taux de paie, d'impôt et de la CNESST | Sections 4, 6 et 9 |
| 1er janvier | Tarifs de GCR | Section 7 |
| Fin avril | Salaires de la CCQ | Sections 3 et 9, `outils/dessiner.py` |
| Chaque automne | Calendrier de l'année suivante | Section 16 |
| 1er janvier et fin avril | Montants et délais cités dans les questions | `contenu/examen` |
| Dès que des coûts réels sont connus | Parts d'une maison neuve | Section 9, `outils/dessiner.py` et `gabarit/calculs.js` |
| À chaque révision | Date de vérification et historique des versions | `VERIFIE_LE` dans `outils/construire.py`, sections 0 et 16, ce fichier |

## Conditions d'utilisation

Le guide est gratuit. Vous pouvez le lire, l'imprimer, partager son lien et utiliser les modèles dans votre entreprise, sans demander la permission. Pour republier le guide ou une partie du texte ailleurs, écrivez d'abord à [Constructo AI](https://constructoai.ca/).

© 2026 Constructo AI. Les polices Barlow et JetBrains Mono gardent leur propre licence, la SIL Open Font License 1.1 (voir `gabarit/polices`).

---

# The complete contractor's guide to construction in Québec

A free guide to starting and running a construction company in Québec, for residential and small commercial work. Courtesy of [Constructo AI](https://constructoai.ca/).

It covers the RBQ licence, the CCQ, the CNESST, permits, taxes, insurance, finding clients, bidding, contracts, getting paid, running the job site, hiring, tools and finances. It also includes six calculators, the cost breakdown of a new house, checklists, ten Word templates, the 2027 calendar, a French-English glossary and a table of the laws cited.

- **[Read it online](https://constructoai.github.io/guide-entrepreneur-construction-quebec/en/)**
- **[Download the PDF](quebec-construction-contractors-guide.pdf)**
- **[Get the Word templates](modeles/en)**

**Practice exam.** The [practice exam](https://constructoai.github.io/guide-entrepreneur-construction-quebec/en/practice-exam/) draws 50, 100 or 200 questions at random from a bank of 1,000. It covers the four RBQ exams (administration, safety, project and site management, and carrying out work under subclass 1.1.1) and the rules of the GCR guarantee. Every answer is explained, with its source. The questions were written for this guide: they do not come from the RBQ or from GCR, which has no exam. Passing here does not guarantee that you will pass the RBQ exam.

**Before you act.** The guide gives general information, checked on December 23, 2026, with 2027 rates. It does not replace advice from a lawyer, a notary or a CPA. It is not a publication of the RBQ, the CCQ, the CNESST or any other public body.

**Found a mistake?** [Open an issue](https://github.com/ConstructoAI/guide-entrepreneur-construction-quebec/issues) with the section, the passage to correct and a link to the official source.

**Terms of use.** The guide is free. You may read it, print it, share its link and use the templates in your own business without asking. To republish the guide or part of its text elsewhere, contact [Constructo AI](https://constructoai.ca/) first. © 2026 Constructo AI. The Barlow and JetBrains Mono fonts keep their own licence, the SIL Open Font License 1.1.
