# Mathématiques pour l’ingénieur

[English](README.md) · [Tiếng Việt](README.vi.md) · Français · [Nederlands](README.nl.md)

**Kim Phuc Tran** a rédigé la première version du cours en **2009**, l’a enseigné de **2009 à 2012**, puis a remanié et achevé le manuscrit entre **2014 et 2018**. En **2026**, il en a affiné la rédaction, actualisé certains enseignements au regard des pratiques contemporaines et publié les éditions anglaise et vietnamienne.

## Trois alertes et douze minutes pour agir. Quel tissu contrôler ?

Pendant un arrêt de production, le contrôle du lot A prend 7 minutes pour un gain attendu de 7 unités. Les lots B et C demandent chacun 6 minutes pour un gain de 5 unités.

[![Sur les 12 minutes, le contrôle de A laisse 5 minutes inutilisées pour un gain attendu de 7 unités. Contrôler B et C prend les 12 minutes et rapporte 10 unités en moyenne.](teaching-figures/inspect-time.fr.svg)](https://kimphuctran.github.io/HCLM-CAN-WE-TRUST-THE-NEXT-AI-UPDATE/figures/?lang=fr#inspect-time)

Comparez le contrôle de A à celui de B et C ensemble. Quelles combinaisons deviennent possibles avec une minute de plus ?

[Voir la figure](https://kimphuctran.github.io/HCLM-CAN-WE-TRUST-THE-NEXT-AI-UPDATE/figures/?lang=fr#inspect-time) · [Faire l’exercice en anglais](https://kimphuctran.github.io/engineering-mathematics/notes/en/#unit-17)

## Enseignements au Vietnam

De 2009 à 2018, j’ai enseigné les matières suivantes à l’université Phan Chau Trinh (PCT) et à l’université Dong A (UDA).

- [Mathématiques pour l’ingénieur](https://github.com/kimphuctran/engineering-mathematics)
- [Théorie des circuits](https://github.com/kimphuctran/automatic-control-theory/tree/master/circuit-theory)
- [Théorie de la commande automatique](https://github.com/kimphuctran/automatic-control-theory)
- [Équipements d’automatisation industrielle](https://github.com/kimphuctran/industrial-automatic-control-devices)
- [Traitement numérique du signal et télécommunications (y compris la théorie de l’information)](https://github.com/kimphuctran/digital-signal-processing-telecommunications)

[Bilan des enseignements, §1.2.1 (PDF)](https://lilloa.univ-lille.fr/bitstream/handle/20.500.12210/74884/HDR_TRAN_Kim-Phuc.pdf#page=22)

## Supports de cours

Les supports ci-dessous sont en anglais. La [version vietnamienne](README.vi.md) est également disponible. Les deux éditions comprennent chacune 39 leçons numérotées ainsi que des chapitres spécialisés et des études de cas industrielles. Le cas sur les lots mobilise la formule de Bayes et un modèle de sélection discrète pour choisir les lots à inspecter en six minutes.

| Partie | Cours | Travaux pratiques |
|---|---|---|
| I | [Probabilités et statistique](notes/en/01-probability-and-statistics.md) | [Python](labs/en/01_probability_and_statistics.py) |
| II | [Mathématiques discrètes](notes/en/02-discrete-mathematics.md) | [Python](labs/en/02_discrete_mathematics.py) |
| III | [Optimisation](notes/en/03-optimisation.md) | [Python](labs/en/03_optimisation.py) |
| 16–18 | [Mathématiques pour l’informatique](notes/en/07-mathematics-for-computer-science.md) | [Python](labs/en/07_computer_science.py) |
| 19–21 | [Mathématiques pour l’apprentissage automatique](notes/en/09-linear-algebra-for-learning.md) | [Python](labs/en/09_linear_algebra_for_learning.py) |
| 22–26 | [Traitement numérique du signal](notes/en/08-digital-signal-processing.md) | [Python](labs/en/08_digital_signal_processing.py) |
| 27–30 | [Programmation linéaire et entière](notes/en/14-linear-and-integer-programming.md) | [Python](labs/en/14_planning_methods.py) |
| 31–33 | [Optimisation dans l’incertitude](notes/en/15-optimisation-under-uncertainty.md) | [Python](labs/en/14_planning_methods.py) |
| 34–36 | [Fondements mathématiques de l’apprentissage automatique](notes/en/16-mathematical-foundations-of-ml.md) | [Python](labs/en/16_ml_foundations.py) |
| 37–39 | [Probabilités et statistique appliquées](notes/en/17-applied-probability-and-statistics.md) | [Python](labs/en/17_applied_statistics.py) |
| Synthèse | [Planification des inspections](notes/en/04-inspection-capstone.md) | [Python](labs/en/04_inspection_capstone.py) |

[Lire le PDF en anglais (159 pages)](https://kimphuctran.github.io/engineering-mathematics/pdf/Engineering_Mathematics_EN.pdf?rev=8e1fc29628e0) · [Télécharger le PDF en anglais](https://github.com/kimphuctran/engineering-mathematics/raw/refs/heads/master/pdf/Engineering_Mathematics_EN.pdf) · [Lire les chapitres en anglais en ligne](https://kimphuctran.github.io/engineering-mathematics/notes/en/)

[Lire le PDF en vietnamien (148 pages)](https://kimphuctran.github.io/engineering-mathematics/pdf/Engineering_Mathematics_VI.pdf?rev=dbc14dad0e43) · [Télécharger le PDF en vietnamien](https://github.com/kimphuctran/engineering-mathematics/raw/refs/heads/master/pdf/Engineering_Mathematics_VI.pdf) · [Lire les chapitres en vietnamien en ligne](https://kimphuctran.github.io/engineering-mathematics/notes/vi/)

[Diaporama modifiable (PowerPoint)](slides/Engineering_Mathematics_EN.pptx)

## Du contrôle statistique des procédés à HCLM

Les trois chapitres ajoutés en 2026 relient les travaux de Kim Phuc Tran sur les erreurs de mesure et les cartes de contrôle aux représentations observables, aux mises à jour sous contraintes et à la décision d’inspection en présence de données limitées.

[Mesure et rétroaction](notes/en/11-monitoring-and-feedback.md) · [Fondements mathématiques de HCLM](notes/en/12-hclm-mathematical-foundations.md) · [Étude de cas en tissage](notes/en/13-hclm-decision-lab.md)

Une [étude de réseaux quartiques](https://kimphuctran.github.io/engineering-mathematics/notes/en/#quartic-networks) relie les itérations de Newton aux certificats d’optimalité globale.

Le cas industriel relie les cartes de contrôle de la moyenne et de l’étendue à la capabilité, au rendement au premier passage et au nombre de défauts par million d’opportunités. [SPM & Six Sigma (EN)](https://kimphuctran.github.io/engineering-mathematics/notes/en/#industrial-spm-six-sigma) · [Tiếng Việt](https://kimphuctran.github.io/engineering-mathematics/notes/vi/#industrial-spm-six-sigma)
