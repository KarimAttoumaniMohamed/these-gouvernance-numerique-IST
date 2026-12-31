# DSGM v0.22 — IGF Report-Based Empirical Reconstruction
Karim ATTOUMANI MOHAMED — 28 décembre 2026. Base de travail privée.
Décision de provenance de l'auteur : aucun dataset IGF indépendant n'a été utilisé ; la base initiale a été extraite des rapports IGF 2006–2025. Le classeur historique transmis contient 18 éditions 2006–2024, sans 2020 ; 2025 n'y figure pas. La reconstruction rétablit un axe annuel à 20 éditions sans inventer de valeurs.
## Reproduire
python -m pip install -r requirements.txt
python scripts/build_igf_report_dataset.py
Les 8 entrées dérivées de v0.17 et les 21 PDF de l'archive fournie ont été vérifiés par SHA-256. Les observations héritées conservent leur provenance : elles ne sont pas toutes nouvellement relues en v0.22. De nouvelles lectures ciblées des graphiques et textes sont identifiées. Les PDF complets sont conservés dans l'archive originale Rapport IGF.zip déjà fournie par l'auteur (empreinte dans inputs/original_archive_sha256.txt et inventaire dans inputs/igf_report_inventory_v017.csv). Ils ne sont pas dupliqués ici ; extraits dans evidence/. Le script consolide les transcriptions gelées ; il ne prétend pas automatiser l'OCR des graphiques.
## Résultats
- results/igf_annual_report_panel_2006_2025.csv : 20 lignes avec métriques séparées, qualificatifs et identifiants des sources.
- results/igf_report_observations_long.csv : assertions de PDF, dimensions, catégorie, périmètre, valeur, unités, qualificatif, page, empreinte, méthode. Variantes maintenues.
- results/initial_workbook_to_report_panel.csv : correspondance ancien classeur / rapports ; source intacte.
- results/supplementary_web_or_unmatched_sources.csv : assertions hors corpus PDF vérifié, exclues du panel et des contrôles principaux.
- results/composition_block_audit.csv : contrôle de fermeture des distributions sans normalisation automatique.
- results/onsite_same_scope_pairs.csv et onsite_descriptive_sensitivity.csv : régression descriptive sur 7 couples effectifs sur site / pays sur site, puis sensibilité sans 2024.
- results/original_dsgm_igf_measurement_gate.csv : 120 cellules nœud-année sans mesures originales complètes.
- docs/validation_et_provenance.md : décisions et correction proposée.
