# DSGM v0.25 — ancrage empirique des termes du modèle

Complément au dossier consolidé v0.24, pour les figures 3.3 à 3.8 du chapitre 3 du manuscrit. Les données sont des extractions de sources primaires conservées dans les volumes v0.17 et v0.18b ; les traitements précédents sont conservés. Le jeu ci-joint n'est pas un nouveau corpus exhaustif.

## Reproduction
Python 3, numpy, pandas, scipy, matplotlib. Lancer `python analysis.py` depuis n'importe quel répertoire ; les chemins sont relatifs au script. Les sorties sont écrites dans results/ et figures/. Les données manquantes restent manquantes.

## Provenance des fichiers d'entrée (chemins dans le paquet v0.24)
- stages/v023/results/igf_four_group_composition.csv
- stages/v018b/panel_annual_policy_v018b.csv
- stages/v018b/observations_v018b.csv
- stages/v018b/policy_events_v018b.csv
- stages/v018b/source_inventory_v018b.csv
- stages/v017/data/igf_annual_2006_2025.csv
- stages/v017/data/igf_barrier_connectivity_context_v014.csv
- stages/v022/results/igf_report_observations_long.csv

Les CSV gardent leurs localisateurs, lorsqu'ils existent. La série UIT est régionale, non spécifique à chaque partie prenante. Les sommes de contributions et les dépenses sont comptablement différentes. Les subventions divergentes sont représentées par min/max, non par intervalles de confiance ; les bornes strictes ne deviennent pas des valeurs exactes ; les prévisions d'aide non réalisées ne sont pas incluses. La figure 3.7 associe des valeurs de graphique aux catégories par concordance de valeurs seulement, non à l'aide d'une légende ; le segment 17 % est non identifié. L'édition 2008 n'est pas raccordée au bloc on-site 2014–2019.

## Test réduit supplémentaire
La cible est la part africaine rapportée, non P_i par partie prenante. L'indicateur hôte Afrique n'est pas une mesure d'exposition aux politiques. La proportion de non-utilisateurs d'Internet à t, et log(1+fonds(t)/1e6), sont des contextes de barrière et de financement, non O_i et S_i. Ajustement sur 9 transitions jusqu'en 2019, prédictions récursives à partir de l'observation 2019 sur 6 années 2020–2025, conditionnelles aux covariables effectivement observées. L'année 2012 préliminaire est exclue ; 2016 manque ; 2024 est signalée. Les sensibilités retirent 2022 ou 2024 du score seulement, sans réestimer ni recalculer les trajectoires. Coefficient de persistance borné [0,1], hôte Afrique >=0, non-connexion <=0 ; coefficient du financement libre. Les cas lieu, retard+lieu, retard+lieu+fonds et ajout de l'obstacle sont évalués sur un même échantillon. Aucun choix de modèle fondé sur la proximité de 0,82. Les années de test ont déjà été explorées précédemment : il ne s'agit pas d'un échantillon prospectif aveugle.

R² ajustement retard+lieu+fonds = 0,7442 ; test récursif = 0,7650. Avec non-connexion : ajustement 0,7932 ; test récursif 0,6559. Le retrait de 2022 fait chuter le R² test à -0,6479 et -3,1766, respectivement. Aucun de ces résultats n'est une réplication du R² historique ni une identification causale.

Les fichiers de sortie et le manifeste sont distribués avec le code. Les volumes v0.17 et v0.18b, qui contiennent les documents de tiers, ne sont pas redistribués ; leur catalogue est dans `../v0.24/donnees/SOURCES.csv`. Un projet de document non utilisé (TF06) est retiré de l'inventaire public. Les sources PDF complètes restent dans v0.17 et v0.18b, dont v0.24 contient les catalogues de provenance.
