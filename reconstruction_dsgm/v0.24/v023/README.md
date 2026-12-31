# DSGM v0.23 — IGF Empirical Composition and Historical Benchmark
Karim ATTOUMANI MOHAMED — 28 décembre 2026. Complément v0.22, non une calibration du DSGM original.
## Reproduction
python -m pip install -r requirements.txt
python scripts/fit_igf_composition.py
Cinq snapshots vérifiés contre le manifeste v0.22. Les rapports intégraux demeurent dans le corpus primaire archivé. Extraits PDF directs dans evidence/ ; les transcriptions web proviennent des collectes antérieures et ne sont pas reconsultées en direct. Aucun nouveau dataset non publié.
## Résultats
- igf_four_group_composition.csv : 21 blocs, 18 éditions, périmètres séparés ; indices H4 et I4 relatifs, bornes d'arrondi du H4.
- igf_four_group_provenance_long.csv : trois parts directes ou dérivées des effectifs et complément explicite, sources/locators.
- annual_coverage.csv : 20 éditions, 2011 et 2012 exclues de la série exploitable.
- excluded_incomplete_blocks.csv : raisons des exclusions.
- benchmark_parameters.csv, benchmark_metrics.csv, benchmark_predictions.csv : expérience chronologique sur six années 2014–2019, deux transitions d'ajustement 2015–2016, trois transitions-test 2017–2019. Variante 2013 badges, pas de changement de conclusion.
- annex_2022_2025_descriptive.csv : annexe au périmètre ambigu, sans entraînement ni test.
- figures : indices de composition par périmètre et valeurs observées/prédites.
- docs/protocole_et_resultats.md : définitions, limites, interprétation et prochaine décision.
Le R² original de 0,82 reste non reproduit. Les chiffres de ce dossier portent sur une autre cible. Pas de publication Github/Zenodo.
