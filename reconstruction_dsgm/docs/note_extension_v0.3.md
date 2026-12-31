# Reconstruction empirique v0.3 — audit de l'opérationnalisation du DSGM
Karim ATTOUMANI MOHAMED — 27 décembre 2026 — dossier de travail post-soutenance

## Décision
Ce travail étend la v0.2 : il ne cherche pas à reproduire artificiellement 0,82. Les données géographiques et les données par groupes de parties prenantes sont deux dimensions distinctes ; un tableau marginal par région et un tableau marginal par acteur ne permettent pas d'inférer un tableau croisé région × acteur. Les tests prospectifs restent exploratoires. Les bases géographiques de la v0.2 ne changent pas.

## 1. Nouvelle observation primaire
IGF Vilnius, 2010, rapport officiel fourni, PDF page 362 (pagination imprimée 346), Figure 1, note 13 : répartition des badges émis au lieu de réunion. Gouvernement 24 %, secteur privé 23 %, société civile 21 %, communautés technique et académique ensemble 22 %, organisations intergouvernementales 7 %, médias 3 %. Les six chiffres totalisent 100 %. Périmètre conservé comme onsite_badges (et non présence effective ni participants à distance). L'empreinte originale est consignée dans data/source_inventory.csv. L'extraction et l'ajout sont intégrés au script build_data.py.

Le rapport Nairobi 2011, PDF pages 426–427 (rapport de l'atelier 215), mentionne une répartition identique à Vilnius. Elle n'est pas retenue comme mesure nationale ou globale 2011 : le passage ne précise pas le dénominateur ni l'origine du tableau et pourrait reprendre les chiffres antérieurs. Aucune nouvelle inférence n'est imposée.

Résultat : **110 lignes brutes par catégorie** (contre 104), 18 années renseignées sur 20, et 20 blocs année/périmètre. Les années 2009 et 2011 restent manquantes pour cette ventilation. La ventilation géographique IGF (19/20) n'est pas modifiée.

## 2. Panel proxy par nœud
Le graphe du chapitre 3 distingue États, secteur privé, société civile, communauté technique, organisations internationales, utilisateurs finaux. La table data/igf_stakeholder_proxy_panel_v03.csv comporte une ligne pour chaque nœud et chaque bloc disponible, soit 120 lignes dont 86 parts publiées ou dérivées. Conserver les lacunes : utilisateurs finaux jamais isolés ; ne pas assimiler les enfants, les médias ou la société civile à ce groupe. Les catégories mixtes « Academic and technical », « Internet community », « Government and parliament » ne sont pas assimilées à un nœud dans le scénario strict. IGO est le proxy étroit des organisations internationales ; ce n'est pas tout l'univers des organisations internationales. Les parts ne sont ni les poids d'influence ni nécessairement le niveau P du DSGM.

Les comptes 2014 et 2017 sont divisés par les totaux de la ventilation correspondante (2403, 2019, 1661, vérifiés par somme). Les pourcentages publiés ne sont pas renormalisés. Les répartitions 2021, 2025 totalisent respectivement 102 % et 101 % (arrondis et conventions du rapport possibles) ; les catégories omises restent inconnues. Les périmètres onsite, badges, en ligne, registrations, et combiné restent séparés.

En 2021–2025, les cinq catégories strictes observables sont toutes renseignées dans le périmètre combiné publié. Cela ne garantit pas l'identité des populations mesurées chaque année. Le graphique igf_stakeholder_shares_v03.png décrit la composition. Les deux références fixes entraînées sur 2021–2023 et évaluées sur 2024–2025 donnent :
- moyenne historique : RMSE 11,01 points, MAE 7,30 points ;
- persistance 2023 : RMSE 13,77 points, MAE 10,30 points.

Il ne s'agit pas d'une calibration : deux années de test, dix cellules acteur-année dépendantes, sans R² agrégé entre acteurs qui risquerait de confondre différences structurelles entre groupes et variation temporelle. Les scores diagnostiquent l'ampleur des variations, pas l'effet de politiques.

## 3. Test temporel indépendant IETF
Sur les listes officielles de participants déjà agrégées par la v0.2, seules les années à trois listes sont utilisées : apprentissage 2011–2019 (9), test 2021–2025 (5), 2020 incomplet exclu. Part africaine rapportée à toutes les lignes des listes. Origine fixe à 2019, aucune réintroduction des observations de test. Les trois références simples sont : moyenne, persistance 2019, tendance linéaire. Aucune recherche de modèle maximisant le R².

| Référence | R² test | RMSE (pp) | MAE (pp) |
|---|---:|---:|---:|
| Moyenne | -8,505 | 1,064 | 1,006 |
| Persistance 2019 | -0,053 | 0,354 | 0,270 |
| Tendance linéaire | -7,594 | 1,011 | 0,992 |

Le R² négatif indique une somme d'erreurs supérieure à celle de la moyenne des cibles de test (oracle descriptif non disponible à la date de prévision). La persistance est la meilleure de ces trois références sur ce test, sans démontrer de capacité dynamique. Les écarts absolus sont faibles en points de pourcentage ; la variance de la cible test est également faible. L'exclusion 2012–2014, dont le périmètre historique mérite confirmation, et le calcul sur les lignes classables ne rendent aucun des trois R² positif. Ces résultats ne sont pas directement comparables aux scores IGF (périmètres, variances, périodes et modèles différents).

## 4. Calibration complète : état de préparation
- P : proxies de composition IGF pour cinq nœuds seulement (voir panel), et IETF par région, non utilisables comme six nœuds de la thèse sans autre preuve.
- S : pas de série annuelle ciblée par nœud ; fonds principal IGF disponible mais global.
- O : pas de série harmonisée annuelle par nœud pour les obstacles.
- I : calcul DSGM dépend de P et de poids définis indépendamment. Les poids historiques ne sont pas réestimés par la base. Ne pas le remplacer par une somme de parts ni par l'entropie.
- pi : pas de mesure d'intensité d'intervention annuelle par nœud, fixée avant les résultats.
- Aucun des 20 blocs ne dispose de toutes les covariables. Le fichier dsgm_panel_template.csv reste vide. Le programme calibrate_dsgm_full.py doit échouer tant que les entrées ne sont pas suffisantes. La séparation de ces lacunes est une règle scientifique, pas une erreur d'exécution. Le signe négatif de gamma * mu * I dans l'équation de référence mérite une clarification théorique si I signifie une inclusivité croissante ; aucune modification de l'équation n'a été effectuée.

Les R² réduits IGF historiques de la reconstruction (0,651 et 0,765) demeurent pour le même test et les mêmes données ; ils ne remplacent pas 0,82. Le dossier v0.3 consolide donc la description empirique et l'audit, mais pas une validation complète.

## 5. Actualisation du manuscrit et des dépôts
Dans le manuscrit, si les données par acteur sont intégrées, mentionner la ventilation Vilnius et les cinq catégories observables sur 2021–2025, avec utilisateurs finaux non isolables. Présenter le test IETF comme diagnostic indépendant ; ne pas substituer ses scores à ceux du DSGM. Maintenir la légende explicite des univers et la réserve sur l'hétérogénéité. Le rapport Word n'a pas été modifié dans cette étape ; GitHub et Zenodo n'ont pas été actualisés. Les demandes aux secrétariats demeurent complémentaires ; elles ne bloquent pas la documentation de ce qui est vérifié.

Les rapports PDF sources demeurent disponibles séparément (inventaire d'empreintes) ; ce ZIP contient les valeurs extraites, localisateurs et méthodes, pas une copie intégrale de tous les PDF. Pour vérifier l'extraction à partir du corpus, consulter les documents listés. Les sorties sont régénérables hors ligne depuis les observations gelées ; la première extraction des tableaux web a ses limites documentées dans la note v0.2.

Pièce de vérification nouvelle : sources/IGF_2010_Vilnius_PDF362_extrait.pdf, page originale extraite du rapport fourni ; l'empreinte du fichier d'origine a été vérifiée avec source_inventory.csv. Archive v0.2 de départ : SHA-256 593b2470136d003288796de9cc7196573d6fb80d5fc49942f76e257fefd47a91.
