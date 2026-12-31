# Gouvernance systémique du numérique : modélisation I–S–T

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20242474.svg)](https://doi.org/10.5281/zenodo.20242474)

**Français** · [English](README_EN.md)

> **Dépôt de code associé à la thèse de doctorat :**
>
> *Gouvernance du numérique à l'ère de l'IA : modélisation systémique
> de l'inclusion, de la soutenabilité et de la confiance*
>
> **Karim Attoumani Mohamed** & **Jérôme Velo**
> Université de Toamasina — Faculté des Sciences et Technologies
> Thèse de doctorat en Informatique (Génie informatique)
> ÉAD MIASE — École doctorale SCSD, 2026

---

## À propos de cette recherche

Cette thèse propose un cadre systémique intégré de gouvernance du numérique
articulant trois variables structurantes interdépendantes :

- **I — Inclusion** : capacité des acteurs à participer effectivement aux
  espaces de gouvernance et aux bénéfices du numérique
- **S — Soutenabilité** : capacité des infrastructures numériques à fonctionner
  durablement sous contraintes énergétiques, computationnelles et environnementales
- **T — Confiance** : condition de légitimité et de stabilité des interactions
  numériques

Ces trois variables sont formalisées dans un modèle dynamique de gouvernance G(t) :

```
G_t = α·I_t^γ + β·S_t^δ + χ·T_t^θ − φ·R_t

R_t = r₁·A_t·I_t·(1−S_t) + r₂·(1−T_t)·X_t + r₃·A_t·X_t
```

où R_t est le risque systémique, A_t l'intensité des usages IA et X_t
la dépendance externe du système.

**Paramètres retenus** (fixés par hypothèse et explorés par analyse de sensibilité, non estimés sur données) :

| Paramètre | Valeur | Description |
|-----------|--------|-------------|
| α | 0,35 | Poids de l'inclusion I |
| β | 0,35 | Poids de la soutenabilité S |
| χ | 0,30 | Poids de la confiance T |
| γ | 1,15 | Exposant non-linéarité I |
| δ | 1,55 | Exposant non-linéarité S |
| θ | 1,35 | Exposant non-linéarité T |
| φ | 0,50 | Sensibilité au risque systémique |
| Rc | 0,62 | Seuil critique de dégradation de T |
| κ | 7,0 | Vitesse de décroissance exponentielle de T |

---

## Publications associées

Cette thèse est structurée comme une thèse sur articles. Deux contributions
publiées et un document de travail intégré à la thèse constituent les
piliers empiriques des variables I, S et T.

| Contribution | Statut | Variable | DOI |
|---|---|---|---|
| Karim & Velo (2025a) — *Towards Inclusive Internet Governance: A Multidimensional Analysis of Systemic Barriers and Reform Strategies* | **Publié** — IEEE ICECER 2025 | I | [10.1109/ICECER65523.2025.11401243](https://doi.org/10.1109/ICECER65523.2025.11401243) |
| Karim & Velo (2025b) — *Towards Sustainable Internet Governance: Energy and Bandwidth Challenges in the Era of AI* | **Publié** — IEEE ICECER 2025 | S | [10.1109/ICECER65523.2025.11401095](https://doi.org/10.1109/ICECER65523.2025.11401095) |
| Karim & Velo (2026) — *UAMINIFU: Modeling Digital Trust as a Systemic and Economic Variable for AI-Driven Digital Sovereignty* | **Document de travail** intégré à la thèse (chapitre 5), à soumettre | T | — |

---

## Contenu du dépôt

```
these-gouvernance-numerique-IST/
│
├── README.md                        ← Ce guide (installation, reproduction, périmètre)
├── README_EN.md                     ← Version anglaise de ce guide
├── CITATION.cff                     ← Métadonnées de citation (bouton « Cite this repository »)
├── .zenodo.json                     ← Métadonnées de l'archive Zenodo
├── LICENSE                          ← Licence MIT (code)
├── requirements.txt                 ← Dépendances Python
│
├── simulation/
│   ├── generate_figures.py          ← Modèle G(t), scénarios, figures 3.1, 3.2, 4.2
│   ├── energie.py                   ← Tableau 4.I et Figure 4.1 (demande liée à l'IA en 2030)
│   ├── dti.py                       ← DTI révisé, Tableau 5.IV, scénarios A et B, sensibilités
│   ├── figure_5_1_dti.py            ← Figure 5.1
│   ├── figure_6_1_diagramme_causal.py ← Figure 6.1
│   ├── figure_6_2_6_3.py            ← Figures 6.2 et 6.3 (mise en page du manuscrit)
│   ├── figure_6_4_comores.py        ← Figure 6.4
│   ├── sensibilite_parametres.py    ← 42 simulations « un paramètre à la fois »
│   ├── analyses_ch6.py              ← Monte-Carlo, variante couplée, leviers, valeurs initiales
│   ├── icann86_codage.py            ← Codage I-S-T des 25 sessions de l'ICANN86 (Annexe C)
│   └── en/                          ← Scripts des figures de la version anglaise (étiquettes traduites)
│
├── simulateur/                      ← Simulateur interactif (page autonome) et test de concordance
├── resultats/                       ← Sorties numériques de référence des scripts
├── figures_these/                   ← Figures du manuscrit (numérotation de la thèse)
├── figures_these_en/                ← Figures de la version anglaise du manuscrit
├── figures/                         ← Figures de la version 2.0 (historique)
│
└── data/
    ├── icann86_sessions.csv         ← Comptages I, S, T des 25 sessions de l'ICANN86
    ├── README_donnees.md            ← Sources de données et hypothèses
    └── README_data_EN.md            ← Version anglaise
```

### Reconstruction empirique du DSGM (v3.2.0)

Le dossier `reconstruction_dsgm/` contient les données agrégées IGF et IETF (2006-2025), leurs sources, les scripts et les tests menés après la soutenance. **Il ne réplique pas le R² = 0,82 de l'article et ne valide pas la dynamique du DSGM.** Par catégorie d'acteurs, le modèle réduit fait à peine mieux que la moyenne de chaque acteur (R² de test : 0,47 contre 0,42). Le sous-dossier `v0.24/` ajoute la base IGF issue des rapports, la composition à quatre groupes et celle des signatures de RFC ; son README en donne la lecture. Les tables agrégées de toutes les sources et le catalogue des documents (titre, empreinte SHA-256, site d'origine) sont dans `v0.24/donnees/`. Le sous-dossier `v0.25/` produit les figures 3.3 à 3.8 et les spécifications réduites du chapitre 3. Les rapports sources et les listes nominatives ne sont pas redistribués.

### Correspondance entre figures du manuscrit et scripts

| Figure du manuscrit | Script | Fichier produit |
|---|---|---|
| 3.1 | `figure_3_1_dsgm.py` | `Figure_3_1_DSGM_reseau` |
| 3.2 | `figure_3_2_dsgm.py` | `Figure_3_2_participation_scenarios` |
| 3.3 à 3.8 | `reconstruction_dsgm/v0.25/analysis.py` | `reconstruction_dsgm/v0.25/figures/fig_3_3` à `fig_3_8` |
| 4.1 | `energie.py` | `Figure_4_1_demande_IA` |
| 4.2 | `generate_figures.py` → `generate_figure_4_2` | `Figure_4_2_lambda_orchestration` |
| 5.1 | `figure_5_1_dti.py` | `Figure_5_1_DTI` |
| 6.1 | `figure_6_1_diagramme_causal.py` | `Figure_6_1_diagramme_causal` |
| 6.2 | `figure_6_2_6_3.py` | `Figure_6_2_quatre_scenarios` |
| 6.3 | `figure_6_2_6_3.py` | `Figure_6_3_sensibilite_lambda` |
| 6.4 | `figure_6_4_comores.py` | `Figure_6_4_cas_Comores` |

Les fonctions `generate_figure_4_1`, `generate_figure_5_1`, `generate_figure_6_1`, `generate_figure_6_2` et `generate_figure_6_3` de `generate_figures.py` produisent les figures de la version 2.0 ; elles sont conservées pour l'historique et ne correspondent plus au manuscrit. `figure_6_2_6_3.py` reprend les simulations de `generate_figure_6_1` et `generate_figure_6_2` (mêmes scénarios, mêmes paramètres) dans la mise en page du manuscrit. Le dossier `figures_these/` contient neuf figures sous la numérotation du manuscrit (3.1, 3.2 et 4.1 à 6.4).

### Version anglaise du manuscrit

Une traduction anglaise de la thèse (version complémentaire, le dépôt officiel restant en français) utilise six figures régénérées avec des étiquettes en anglais et des décimales à point. Les scripts se trouvent dans `simulation/en/` ; ils importent les fonctions du modèle depuis `simulation/` (`generate_figures.py`, `dti.py`) et n'en modifient aucun paramètre : seules les étiquettes changent. La figure 4.2, déjà en anglais (article IEEE), n'est pas dupliquée. Les figures 3.1 et 3.2, refaites en v3.2.0 avec des étiquettes en français, restent à traduire.

| Figure | Script (`simulation/en/`) | Fichier produit (`figures_these_en/`) |
|---|---|---|
| 4.1 | `figure_4_1_ai_demand_en.py` | `Figure_4_1_AI_demand` |
| 5.1 | `figure_5_1_dti_en.py` | `Figure_5_1_DTI` |
| 6.1 | `figure_6_1_causal_loop_en.py` | `Figure_6_1_causal_loop_diagram` |
| 6.2 et 6.3 | `figure_6_2_6_3_en.py` | `Figure_6_2_four_scenarios`, `Figure_6_3_lambda_sensitivity` |
| 6.4 | `figure_6_4_comoros_en.py` | `Figure_6_4_Comoros_case` |

```bash
cd simulation/en
python figure_4_1_ai_demand_en.py ; python figure_5_1_dti_en.py ; python figure_6_1_causal_loop_en.py
python figure_6_2_6_3_en.py ; python figure_6_4_comoros_en.py
```

Chaque script anglais est la traduction, étiquette par étiquette, du script français correspondant (`figure_6_2_6_3_en.py` pour `figure_6_2_6_3.py`, etc.).

### Reproduire les résultats du manuscrit

```bash
pip install -r requirements.txt
cd simulation
python dti.py                       # chapitre 5 ; sortie de référence : resultats/dti.txt
python energie.py                   # chapitre 4 ; resultats/energie.txt
python sensibilite_parametres.py    # resultats/sensibilite_un_a_la_fois.txt
python analyses_ch6.py              # resultats/analyses_ch6.txt (graine 2026)
python icann86_codage.py            # Annexe C ; resultats/icann86_synthese.txt
python figure_5_1_dti.py ; python figure_6_1_diagramme_causal.py ; python figure_6_2_6_3.py ; python figure_6_4_comores.py
```

Paramètres : `ModelParameters` dans `generate_figures.py` (α = 0,35 ; β = 0,35 ; χ = 0,30 ; γ = 1,15 ; δ = 1,55 ; θ = 1,35 ; r₁ = 0,40 ; r₂ = 0,35 ; r₃ = 0,25 ; φ = 0,50 ; Rc = 0,62 ; κ = 7,0 ; coefficients des équations 6.1 à 6.3 : 0,08 ; −0,10 ; 0,05 ; −0,12 ; 0,06 ; 0,09 ; 0,07 ; −0,08 ; Sc = 0,40). Comores : I₀ = 0,33 ; S₀ = 0,40 ; T₀ = 0,45 ; X₀ = 0,80 ; A de 0,25 à 0,65 ; 25 périodes. DTI : facteurs et interactions des tableaux 5.I à 5.III, repris dans `dti.py`. Tirages aléatoires : graine 2026.

### Périmètre de reproductibilité

- **Reproductibles depuis ce dépôt** : toutes les simulations et tous les calculs des chapitres 4, 5 et 6 (Tableaux 4.I, 5.IV, 6.II ; analyses de robustesse ; Figures 4.1 à 6.4). Les sorties de référence figurent dans `resultats/`.
- **Reproductibles avec les transcriptions de l'ICANN** : le codage des 25 sessions de l'ICANN86 (section 6.3.7, Annexe C). `data/icann86_sessions.csv` contient les comptages par session, dont `icann86_codage.py` tire la synthèse de l'Annexe C. Le même script recalcule les comptages à partir des transcriptions VTT publiées par l'ICANN (`--transcripts DOSSIER`), qui ne sont pas redistribuées ici ; les fils de discussion (chat) des sessions ne sont pas utilisés.
- **Partiellement reproductibles** : le chapitre 3. Les scripts régénèrent les visualisations et simulations du DSGM (Figures 3.1 et 3.2) à partir de poids et de paramètres renseignés dans le code. Ils ne refont ni l'extraction des données historiques IGF/IETF ni les calculs statistiques de l'article (R² = 0,82, intervalle de confiance) : ces valeurs sont reprises de Karim & Velo (2025a) et ne sont pas recalculées. Les données agrégées reconstruites après la soutenance sont dans `reconstruction_dsgm/`.
- **Non publiés** : les réponses individuelles aux deux questionnaires (n = 8 et n = 9), qui contiennent des données personnelles ; seuls des résultats agrégés figurent dans la thèse.

---

## Installation

### Prérequis

- Python 3.9 ou supérieur
- pip

### Cloner le dépôt

```bash
git clone https://github.com/karimattoumanimohamed/these-gouvernance-numerique-IST
cd these-gouvernance-numerique-IST
```

### Installer les dépendances

```bash
pip install -r requirements.txt
```

---

## Utilisation

### Explorer les modèles sans installer Python

Ouvrir `simulateur/index.html` dans un navigateur. La page fonctionne hors connexion et n'envoie aucune donnée. Elle recalcule G(t) (chapitre 6), le DTI (chapitre 5), la demande énergétique (chapitre 4) et le DSGM (chapitre 3) avec les paramètres du manuscrit, modifiables. Les paramètres sont posés, non estimés : c'est un outil d'exploration, pas de prévision. Voir `simulateur/README.md`.

### Générer les figures du manuscrit

Neuf figures du manuscrit (3.1, 3.2 et 4.1 à 6.4) s'obtiennent avec les commandes de la section « Reproduire les résultats du manuscrit » ci-dessus, complétées par `figure_3_1_dsgm.py`, `figure_3_2_dsgm.py` et `generate_figures.py` (Figure 4.2). Chaque script enregistre ses figures dans le répertoire courant, en PNG et en SVG (sauf la Figure 6.1, en PNG).

`python simulation/generate_figures.py` produit en outre les huit figures historiques de la version 2.0 (dossier `figures/`), qui ne correspondent plus au manuscrit pour 4.1, 5.1 et 6.1 à 6.3.

### Modifier les paramètres du modèle

Les paramètres du modèle G(t) sont centralisés dans la classe
`ModelParameters` (Section 7 du code). Pour explorer d'autres
configurations :

```python
from simulation.generate_figures import ModelParameters, run_simulation_G

# Modifier les paramètres
params = ModelParameters(
    gamma=1.20,   # Augmenter la non-linéarité de I
    delta=1.60,   # Augmenter la non-linéarité de S
    Rc=0.55       # Abaisser le seuil critique de T
)

# Lancer une simulation personnalisée
# (voir Section 7 pour la définition de ScenarioConfig)
```

### Appliquer le modèle à un nouveau contexte

Pour adapter le modèle à un autre pays ou contexte du Sud global,
modifiez les conditions initiales et les trajectoires de A et X dans `figure_6_4_comores.py` :

```python
# Exemple : adapter au contexte du Vanuatu
# ScenarioConfig(nom, I0, S0, T0, A, X, inclusion, investissement, audit, couleur, style)
sc_custom = g.ScenarioConfig("Vanuatu — Statu quo",
    0.28, 0.38, 0.42,      # I0, S0, T0 : valeurs à estimer sur sources publiques
    A, [0.80]*T,           # intensité d'usage de l'IA, dépendance externe
    False, False, False, '#d62728', '--')
hist = g.run_simulation_G(sc_custom, g.ModelParameters(), T)
```

---

## Figures produites

Neuf figures du manuscrit (3.1, 3.2 et 4.1 à 6.4) sont dans `figures_these/`, par exemple :

![Figure 5.1](figures_these/Figure_5_1_DTI.png)

![Figure 6.4](figures_these/Figure_6_4_cas_Comores.png)

---

## Résultats clés

Les résultats ci-dessous sont ceux du manuscrit final de la thèse (2026).
Lorsqu'ils diffèrent de ceux des articles, l'écart est signalé ; voir aussi
la section [Écarts articles → thèse](#écarts-articles--thèse-versions-20-et-3x).

### Asymétries de participation (Figure 3.1 — Karim & Velo, 2025a)
- 92 % des positions de leadership à l'IETF sont détenues par le Nord global
- La proximité géographique des lieux de réunion explique 68 % de la variance
  de la participation (R² = 0,68, p < 0,01 ; valeur de l'article, non recalculée)
- Des réformes ciblées pourraient accroître la participation du Sud global
  de 120 à 150 % en cinq ans (résultat rapporté par l'article Karim & Velo, 2025a ; non répliqué, voir `reconstruction_dsgm/`)

### Contraintes énergétiques (Figures 4.1 et 4.2 — Karim & Velo, 2025b)
- Une interaction IA consomme 145 à 250 fois plus d'énergie qu'un usage web
  selon les estimations publiées en 2023 et retenues par l'article ; environ
  12 à 15 fois selon les mesures publiées en 2025 (Epoch AI ; Google)
- En 2030, pour 600 millions d'utilisateurs, la demande liée à l'IA représente
  de 6,6 à 11,3 % de la production électrique africaine sous l'hypothèse haute
  (adoption totale, 100 requêtes par jour, 2,9 à 5 Wh par requête), mais moins
  de 1 % sous l'hypothèse basse (0,24 à 0,3 Wh par requête), quel que soit le
  profil d'usage (thèse, Tableau 4.I)
- Le coefficient d'orchestration λ rend visible une charge de calcul
  invisible ; l'article pose un seuil indicatif vers λ ≈ 40, qui n'est pas
  dérivé d'une mesure de capacité

### Dégradation de la confiance (Figure 5.1 — cadre UAMINIFU, chapitre 5)
- DTI révisé : calcul sur les moyennes des facteurs et décroissance vers le
  plancher −1 au-delà de Rc = 0,62 ; le DTI est borné dans [−1 ; 1] et
  décroît avec chaque facteur de risque
- Coût de transaction : Ctx = C₀ + ω/τ^η, avec τ = (1 + DTI)/2
- Comores (sources publiques et élicitation d'experts) : DTI = −0,908, zone
  d'effondrement au sens du modèle UAMINIFU ; −0,94 à −0,87 selon les
  variantes testées (thèse, § 5.6)

### Dynamique de gouvernance (Figures 6.1 à 6.4 — modèle G(t))
- L'amélioration isolée d'une variable ne garantit pas l'amélioration de G
- Les scénarios 1 et 2 se dégradent, les scénarios 3 et 4 progressent et
  restent les mieux classés dans 98 % de 2 000 tirages où les 21 paramètres
  varient simultanément de ±50 % (thèse, § 6.1.8)
- Région de viabilité (thèse, § 6.2.3) : avec investissements, A ≤ 0,5 et
  audit actif, aucun état de K = {I ≥ 0,4 ; S ≥ 0,45 ; T ≥ 0,5} n'en sort
- Cas des Comores (25 périodes) : G = −0,205 en statu quo contre G = 0,654
  sous gouvernance équilibrée ; même conclusion pour les 81 combinaisons de
  valeurs initiales testées

---

## Écarts articles → thèse (versions 2.0 et 3.x)

La version 3.0 (octobre 2026) accompagne la révision du manuscrit : DTI révisé (borné et monotone), projections énergétiques recalculées sans double projection pour l'année 2030, X₀ = 0,80 pour les Comores, analyses de robustesse et figures sous la numérotation de la thèse. Les calculs correspondants sont dans les scripts ajoutés listés plus haut. La version 3.0.1 harmonise les libellés de la Figure 5.1 (script et image) avec le manuscrit ; les résultats numériques sont inchangés. La version 3.1.0 consolide le dépôt pour les versions française et anglaise du manuscrit : `figure_6_2_6_3.py` produit les Figures 6.2 et 6.3 dans la mise en page du manuscrit (le dossier `figures_these/` contenait jusque-là les versions de `generate_figures.py`, aux données identiques mais à la mise en page différente) ; scripts et figures de la version anglaise (`simulation/en/`, `figures_these_en/`) ; codage des sessions de l'ICANN86 (`icann86_codage.py`, `data/icann86_sessions.csv`), annoncé dans la thèse mais absent des versions précédentes ; documentation en anglais (`README_EN.md`, `data/README_data_EN.md`) ; métadonnées de citation (`CITATION.cff`, `.zenodo.json`). Les résultats numériques sont inchangés. La version 3.2.0 (décembre 2026) accompagne les corrections postérieures à la soutenance ; voir `CHANGELOG.md`.


La version 1.0 de ce dépôt (2025) reprenait les résultats des articles. La
version 2.0 (2026) aligne le dépôt sur le manuscrit final. **Aucun calcul
n'a été modifié** : les courbes sont identiques ; seuls des libellés,
annotations et commentaires ont changé.

Le tableau suivant décrit les écarts de la version 2.0 ; il emploie la numérotation des figures et des sections de cette version.

| Élément | Version 1.0 | Version 2.0 | Référence thèse |
|---|---|---|---|
| Figure 4.1 — seuil énergétique | Ligne « 15 % de la capacité africaine ≈ 131 GWh/j » et ligne « % capacité africaine » (53,6 %) calculées sur 874 GWh/j | Retirées : le dénominateur 874 n'était pas sourcé ; il correspond vraisemblablement à la demande électrique africaine de 2019 (874 TWh/an) lue comme des GWh/jour | § 4.3 |
| Figure 4.1 — E₀ | E₀ = 174 GWh/j présenté comme la consommation de 2024 | E₀ correspond à la demande de 600 M d'utilisateurs en 2030 ; le scénario B est une borne haute | § 4.3 |
| Figure 4.2 — λ_c | « Seuil critique λ_c = 40 », « capacité africaine systématiquement dépassée » | « Seuil indicatif λ ≈ 40 (hypothèse de l'article) » | § 4.3.4 |
| Figure 5.1 — coût de transaction | Ctx = C₀ + θ/T^η | Ctx = C₀ + ω/T^η (θ est réservé à l'exposant de T dans G(t)) | chap. 5 |
| Figure 5.1 — source | « Manuscrit soumis, CARI 2026 » | Cadre UAMINIFU, chapitre 5 (document de travail) | chap. 5 |
| Figure 5.1 — scénarios A et B | Points DTI = −1,06 et 3,59 placés sur le panneau C, hors de la courbe | Valeurs recalculées avec les exposants exacts et la décroissance sur R̄ = ΣRⱼ/6 (convention du § 5.6.4), soit −2,69 et 3,60, rappelées dans un encadré avec le DTI des Comores (−1,73) : elles ne relèvent pas de la coupe stylisée tracée | § 5.4.2 |
| Figure 6.1 — bande verte | « Zone de gouvernance stable » | « Bande indicative 0,3 < G < 0,7 » | § 6.4.1 |
| Figure 6.2 | Annotation « λ_c ≈ 40 (seuil critique africain) » ; seuil S_c tracé aussi sur le panneau G | Annotation retirée ; saturation A_t = 1 pour λ ≥ 34 indiquée ; S_c tracé sur le seul panneau S | § 6.4.2 |
| Figure 6.3 | Ligne « S₀ initial » tracée à 0,33 (valeur de I₀) | Ligne retirée | § 6.5 |
| Formats | PNG 300 dpi | PNG 300 dpi et SVG vectoriel | Annexe A |

---

## Reproductibilité et principes FAIR

Ce dépôt adhère aux principes FAIR (Wilkinson et al., 2016) :

- **Findability** — dépôt indexé sur GitHub avec DOI Zenodo permanent
- **Accessibility** — code et figures librement accessibles sous licence MIT
- **Interoperability** — formats standards : Python 3.9+, PNG 300 dpi,
  SVG, Markdown
- **Reusability** — documentation complète, paramètres détaillés,
  licence explicite, extension facilitée à d'autres contextes

**Référence FAIR :**
Wilkinson, M. D., et al. (2016). The FAIR Guiding Principles for scientific
data management and stewardship. *Scientific Data, 3*, 160018.
https://doi.org/10.1038/sdata.2016.18

---

## Citation

**Archivage Zenodo**

| Version | DOI |
|---|---|
| Toutes versions (DOI de concept, renvoie à la dernière version) ; à citer avec « version 3.2.0 » | [10.5281/zenodo.20242474](https://doi.org/10.5281/zenodo.20242474) |
| v3.1.0 — consolidation des versions française et anglaise, codage ICANN86 | [10.5281/zenodo.23591446](https://doi.org/10.5281/zenodo.23591446) |
| v3.0 — version révisée de la thèse (octobre 2026) | [10.5281/zenodo.23557473](https://doi.org/10.5281/zenodo.23557473) |
| v3.0.1 — libellés de la Figure 5.1 harmonisés avec le manuscrit | [10.5281/zenodo.23562079](https://doi.org/10.5281/zenodo.23562079) |
| v2.0 — version de la thèse (2026) | [10.5281/zenodo.23063106](https://doi.org/10.5281/zenodo.23063106) |
| v1.0 — état des articles publiés (2025) | [10.5281/zenodo.20242475](https://doi.org/10.5281/zenodo.20242475) |

Si vous utilisez ce code ou ces résultats dans vos travaux, merci de citer :

```bibtex
@phdthesis{karim2026these,
  author  = {Karim Attoumani Mohamed},
  title   = {Gouvernance du num{\'e}rique {\`a} l'{\`e}re de l'{IA} :
             mod{\'e}lisation syst{\'e}mique de l'inclusion, de la
             soutenabilit{\'e} et de la confiance},
  school  = {Universit{\'e} de Toamasina},
  year    = {2026},
  type    = {Th{\`e}se de doctorat en Informatique
             (G{\'e}nie informatique)},
  url     = {https://github.com/karimattoumanimohamed/
             these-gouvernance-numerique-IST}
}

@inproceedings{karim2025a,
  author    = {Karim, A. M. and Velo, J.},
  title     = {Towards Inclusive Internet Governance: A Multidimensional
               Analysis of Systemic Barriers and Reform Strategies},
  booktitle = {Proceedings of ICECER 2025},
  year      = {2025},
  doi       = {10.1109/ICECER65523.2025.11401243}
}

@inproceedings{karim2025b,
  author    = {Karim, A. M. and Velo, J.},
  title     = {Towards Sustainable Internet Governance: Energy and
               Bandwidth Challenges in the Era of AI},
  booktitle = {Proceedings of ICECER 2025},
  year      = {2025},
  doi       = {10.1109/ICECER65523.2025.11401095}
}

@software{karim2026code,
  author    = {Karim Attoumani Mohamed and Jérôme Velo},
  title     = {these-gouvernance-numerique-IST : code source et figures
               de la th{\`e}se (version 3.2.0)},
  year      = {2026},
  publisher = {Zenodo},
  version   = {v3.2.0},
  doi       = {10.5281/zenodo.20242474}
}

@unpublished{karim2026uaminifu,
  author = {Karim, A. M. and Velo, J.},
  title  = {UAMINIFU: Modeling Digital Trust as a Systemic and Economic
            Variable for AI-Driven Digital Sovereignty},
  note   = {Document de travail int{\'e}gr{\'e} {\`a} la th{\`e}se,
            Universit{\'e} de Toamasina},
  year   = {2026}
}
```

---

## Licence

Le code de ce dépôt est distribué sous licence **MIT**.
Vous êtes libre de l'utiliser, le modifier et le redistribuer sous
condition de mention des auteurs originaux. Les textes et figures repris des
articles publiés par l'IEEE (Karim & Velo, 2025a, 2025b) restent soumis aux
conditions de réutilisation de l'IEEE et ne sont pas couverts par cette licence.

Voir le fichier [LICENSE](LICENSE) pour les termes complets.

---

## Contact

**Karim Attoumani Mohamed**
Université de Toamasina — Faculté des Sciences et Technologies
attoukarim[@]gmail.com

**Jérôme Velo** (directeur de thèse)
Université de Toamasina — Faculté des Sciences et Technologies
zjvelo[@]gmail.com

---

*Dépôt créé en 2025 — Version 3.2.0 (décembre 2026), alignée sur le manuscrit corrigé après la soutenance*
