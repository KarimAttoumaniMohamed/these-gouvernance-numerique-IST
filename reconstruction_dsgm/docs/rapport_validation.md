# Reconstruction empirique et validation statistique du DSGM — v0.1
**Karim ATTOUMANI MOHAMED — 27 décembre 2026 — document de travail post-soutenance**

## Résumé exécutif
La base primaire agrégée 2006–2025 est reconstruite pour les effectifs des réunions IETF, les éditions IGF et le fonds principal IGF. Les séries régionales et par groupe d'acteurs sont partielles et hétérogènes. Un essai indépendant sur la participation africaine à l'IGF donne un R² hors échantillon de 0,6510 (modèle retard + lieu) et de 0,7650 (avec proxy de financement). Il ne reproduit pas le R² historique de 0,82 et ne valide pas le DSGM complet. La dépendance à l'observation 2022 est forte. Aucun coefficient historique ne doit être remplacé sans examen de la définition du modèle et collecte des covariables.

## 1. Données et traçabilité
- IGF : 20 éditions ; 19 parts africaines numériques (dont 2012 potentiellement préliminaire), 2016 manquante ; 125 entrées régionales et 104 par groupe d'acteurs. Les PDF, pages, périmètres et indicateurs de qualité sont indiqués dans les CSV. Les empreintes SHA-256 des PDF sont répertoriées dans source_inventory.csv.
- Fonds principal IGF : 20 montants annuels en dollars nominaux, issus du tableau officiel, 2025 vérifié en ligne. Le fonds n'est pas une mesure de l'aide bénéficiant à l'Afrique ; les deux écarts entre sommes annuelles et totaux de phase publiés sont consignés dans quality_checks.md.
- IETF : 60 réunions, 54 avec lieu physique, 6 virtuelles ; 82 079 occurrences de participation aux réunions. Aucun lieu physique en Afrique sur cette période. Absence de ventilation exhaustive par pays dans l'extrait Past Meetings : la participation africaine IETF ne peut être inférée du lieu.
- RFC Editor : 5 508 documents publiés en 2006–2025, dont 4 966 du flux IETF ; 13 949 occurrences d'auteur pour ce flux. Ni nombre d'auteurs uniques, ni pays d'auteur ne peuvent être déduits de ces effectifs. Source séparée du Datatracker ; empreinte de l'index XML archivée.
- Les bases n'imputent pas les valeurs manquantes et ne fusionnent pas automatiquement inscriptions, présence en ligne et présence physique.

Sources primaires : [archives IGF](https://www.intgovforum.org/), [fonds principal IGF](https://www.intgovforum.org/en/content/donors-contributions-to-the-main-trust-fund), [IETF Past Meetings](https://datatracker.ietf.org/meeting/past), [index RFC Editor](https://www.rfc-editor.org/rfc-index.xml). Voir le dictionnaire et l'inventaire des sources pour les localisateurs détaillés.

## 2. Spécification
Équation DSGM de référence :

P_i(t+1) = α P_i(t) + β S_i(t) − γ [O_i(t) + μ I(t)] + δ π_i(t).

La dimension régionale (Afrique) ne correspond pas directement aux nœuds par catégories d'acteurs du modèle théorique. Les séries mesurant S, O, I et π avec les mêmes unités d'observation et règles de normalisation ne sont pas toutes disponibles ; ni les poids du graphe éventuel ni sa validation ne sont établis. Il serait incorrect d'assimiler les montants globaux à S ou les lieux à π sans justification.

Le modèle réduit est un test de faisabilité distinct : part observée de l'Afrique en t+1 expliquée par une constante, sa part en t (coefficient borné entre 0 et 1), la localisation africaine de l'édition t+1, et éventuellement le logarithme du financement global de l'année t (proxy). Les prédictions sont bornées entre 0 et 1. Le lieu est traité comme information connue au moment de la prévision ; le test est conditionnel. Le scénario principal exclut 2012 (statistique préliminaire) et 2016 (non renseignée). 2024 est retenue avec un drapeau (table publiée totalisant 84 %), puis exclue en sensibilité. Le découpage temporel est fixé à 2019 : 9 transitions consécutives d'entraînement, 6 années test 2020–2025 ; pas de rééchantillonnage aléatoire. Le passage au virtuel en 2020 et l'évolution des dénominateurs rendent la comparaison imparfaite.

## 3. Résultats exploratoires
R² = 1 − somme des carrés des résidus / somme des carrés des écarts à la moyenne des valeurs observées du sous-ensemble. RMSE et MAE en points de pourcentage.

| Modèle | R² apprentissage (n=9) | R² test récursif (n=6) | RMSE test (pp) |
|---|---:|---:|---:|
| Moyenne d'entraînement | 0,0000 | −0,1043 | 12,50 |
| Persistance | −1,4025 | −0,5103 | 14,62 |
| Lieu uniquement | 0,7029 | 0,6510 | 7,03 |
| Retard + lieu | 0,7029 | 0,6510 | 7,03 |
| Retard + lieu + proxy financement | 0,7442 | 0,7650 | 5,77 |

Les modèles incluant le retard estiment α pratiquement nul (≈ 6,7×10⁻¹¹ sans proxy et ≈ 6,9×10⁻⁹ avec proxy). L'effet du lieu est approximativement +21 points, sans interprétation causale. La régression réduite ne démontre donc pas l'intérêt d'un mécanisme dynamique par rapport au lieu seul. Le modèle avec proxy ne démontre pas davantage que le financement cause une hausse de la participation.

Le diagnostic d'influence omet 2022 du calcul des scores test, en conservant les paramètres entraînés : R² = −0,8418 (retard + lieu), −0,6479 (avec proxy). La moyenne d'entraînement atteint −0,1140. L'édition d'Addis-Abeba (44 % observés) explique une large part de la variance du test complet ; les RMSE après exclusion ne sont pas directement comparables à celles du test complet. Retirer 2024 donne R² récursifs de 0,6222 et 0,7738 respectivement (n=5). Inclure 2012 comme observation préliminaire donne 0,6270 et 0,7085 (n=6). Les résultats sont donc sensibles à l'échantillon, fortement limité.

Aucune p-valeur, aucun intervalle de confiance fiable, aucune inférence causale ne sont établis ici. Les séries ne sont pas des observations iid, les mesures changent, le nombre de transitions est faible et le lieu explique une forte part du signal. Une estimation par panel, audits de données et tests temporels supplémentaires sont nécessaires.

## 4. Réplication du DSGM complet
Le script d'estimation de l'équation dynamique utilise κ = γμ, estimable seulement si la matrice des covariables a un rang suffisant et un conditionnement acceptable. μ ne peut être récupéré si γ ≈ 0 ; κ non nul avec γ nul n'est pas équivalent au modèle à μ fini. Les contraintes et la normalisation sont des choix de travail à confirmer avant calibration définitive.

Le script refuse explicitement un panel vide, des covariables manquantes, des sources absentes, des doublons, des tailles insuffisantes et une matrice non identifiable. Les prédictions sont conditionnelles à un pas : ce script n'est pas une validation du graphe / réseau complet. L'utilisateur doit renseigner les séries des nœuds définis dans la thèse, sans substituer des statistiques globales aux variables individuelles. Voir le dictionnaire des variables et les demandes d'agrégats.

## 5. Décision scientifique et dépôt
Le R² = 0,82 mentionné dans la thèse n'est pas reconfirmé. Le dépôt historique ne contient pas les éléments suffisants pour le reproduire, et le script d'illustration porte ce nombre comme annotation. Cela n'établit pas que le coefficient est faux ; il demeure non répliqué. Le R² du modèle réduit ne le remplace pas, car ce n'est pas le même modèle, ni la même unité d'analyse.

Étapes suivantes : obtenir les ventilations complètes par pays, modes et acteurs IGF/IETF, longitudinaliser les mesures de soutien, obstacles et interventions, définir I et ses poids, documenter toute rupture de périmètre, pré-spécifier la calibration, tester le modèle complet et les références simples sur des périodes tenues à l'écart, puis soumettre la correction en revue. Préserver les versions historiques GitHub et Zenodo et publier une nouvelle version avec journal de changements et DOI de version. Aucun dépôt distant n'a été modifié dans ce dossier de travail.

## Annexe : reproduction
Exécuter les instructions du README. Fichiers clés : reduced_metrics.csv, reduced_predictions.csv, reduced_coefficients.csv, influence_2022.csv, observed_vs_predicted_igf.png. Toutes les mesures exploratoires proviennent des CSV et scripts fournis, non d'un R² saisi manuellement.
