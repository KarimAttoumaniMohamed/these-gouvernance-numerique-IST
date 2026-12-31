# Extension empirique DSGM v0.2 – géographie IETF
**Karim ATTOUMANI MOHAMED | 27 décembre 2026 | travail post-soutenance**

## Résultat de collecte
La v0.2 préserve l'intégralité de la v0.1 et ajoute des observations issues des listes nominatives publiques officielles, immédiatement agrégées par pays et mode. Aucun nom, e-mail, organisme nominatif ni identifiant individuel ne figure dans les nouveaux fichiers.

46 réunions sur 60 sont couvertes : 62 750 occurrences, dont 1 094 codes pays associés à l'Afrique, et 350 non classés par M49. La période 2011–2019 et 2021–2025 comprend les trois réunions de chaque année. 2008, 2010 et 2020 sont partielles. 65–71 : archives sans champ pays structuré exploitable ; 73–78 : table non récupérée de façon fiable ; 107 : pas de liste exploitable trouvée. La base ne remplace pas les valeurs manquantes par zéro.

Sources primaires : [liste historique IETF 96](https://www.ietf.org/proceedings/96/attendee.html), [proceedings IETF 124](https://datatracker.ietf.org/meeting/124/proceedings/attendees/), [Past Meetings](https://datatracker.ietf.org/meeting/past), [UN M49](https://unstats.un.org/unsd/methodology/m49/overview/), [IETF Snapshot 2025](https://www.ietf.org/media/documents/IETF-Snapshot-2025.pdf), [IAOC – Regional Attendance, 2013](https://iaoc.ietf.org/documents/IETF-Regional-Attendance-00.pdf). Chaque agrégat de réunion possède l'URL source dans les CSV.

## Méthode et limites
Les tables 79–96 sont parsées directement depuis les HTML officiels (empreintes SHA-256 dans l'extrait). La liste 72 et les listes 97–106 et 108–124 ont été agrégées à partir de vues textuelles des tables officielles ; les extraits gelés contiennent uniquement comptes, références, en-têtes, bornes de lignes disponibles et contrôles. L'extraction web peut dépendre du rendu et de la disponibilité des archives. La reproduction des agrégats et graphiques est hors ligne ; une reproduction indépendante de l'extraction nécessite accès aux tables sources.

Le dénominateur est le nombre de lignes des listes, sans chercher à l'aligner avec Past Meetings. Un écart de +1 ligne est détecté aux réunions 120 et 124 ; elles sont signalées. Les codes sont déclaratifs ; les pays d'inscription ne sont ni des nationalités ni des lieux de résidence indépendamment vérifiés. On ne déduit rien sur la géographie d'un participant à partir de son nom ou de son employeur. La table M49 est conservée dans le dépôt ; les codes non classés sont laissés Unknown. Les parts sont calculées sur toutes les lignes et en sensibilité sur les lignes classables.

## Comparaison descriptive, sans calibration abusive
En 2025, les listes IETF contiennent 32 entrées associées à l'Afrique sur 4 555 (0,7025 %), dont 16 sur site et 16 à distance. Le rapport IGF 2025 indique 14 % sur son propre périmètre. Le Snapshot IETF 2025 indique 3,2 % de répondants africains à l'enquête communautaire et 4 662 inscriptions ; ces chiffres ne sont pas contradictoires avec le décompte des listes, car les populations et dénominateurs diffèrent. La comparaison IGF/IETF constitue une mesure descriptive de sous-représentation relative dans les données observées, non une démonstration causale, ni une mesure d'inclusion complète. Les années 2012–2014 demandent une confirmation du périmètre des listes historiques.

Le R² historique 0,82 reste non répliqué. Les nouveaux agrégats éclairent une dimension de P, mais un panel des six groupes d'acteurs du DSGM ne peut être dérivé mécaniquement de ces régions. S, O, I et π restent à opérationnaliser à ce même niveau. Ne pas transformer la différence de participation IGF/IETF en estimation de l'effet des obstacles ou interventions.

## Prochaine collecte ciblée
1. Demander au secrétariat IETF les agrégats de pays pour les réunions 65–78 et 107, et la définition de l'univers des listes 2011–2016.
2. Vérifier l'écart des tables 120 et 124, et obtenir définition de pays déclaré (résidence, affiliation ou autre).
3. Demander des séries agrégées annuelles de demandes d'exemption, bourses demandées/attribuées, indicateurs de barrières, interventions, auteurs et responsables de groupes, par géographie et catégories d'acteurs lorsqu'elles sont effectivement mesurées.
4. IGF : tableau final 2012, ventilation régionale 2016, croisement acteurs × région × mode × année, données agrégées sur bourses et interventions. Vérifier la table 2024.
5. Pré-spécifier un panel compatible avec la théorie et les dénominateurs avant toute estimation nouvelle du modèle complet. Si impossible, documenter une reformulation régionale distincte et ne pas l'appeler réplication de la thèse.
6. Créer une nouvelle version GitHub et Zenodo seulement après revue scientifique ; aucune modification distante effectuée à ce stade.

## Reproduction
Depuis la racine : python scripts/build_ietf_country.py puis python scripts/compare_platforms.py. Les tests sont exécutés par python scripts/test_reconstruction_v02.py.
