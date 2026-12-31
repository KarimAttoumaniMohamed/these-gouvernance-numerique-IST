# DSGM — reconstruction empirique post-soutenance, v0.4
Karim ATTOUMANI MOHAMED — dossier de travail, 27 décembre 2026.

Ce paquet fournit des observations agrégées réelles, la méthode d'extraction, un calcul exploratoire reproductible et un script de calibration du DSGM complet qui refuse les entrées insuffisantes. Il ne constitue ni une réplication de R² = 0,82 ni une validation complète.

- data/ : 20 éditions IGF (19 valeurs numériques Afrique, dont 2012 potentiellement préliminaire), 125 lignes régionales et 110 lignes par groupe d'acteurs, 20 totaux fonds principal, 60 réunions IETF, agrégats annuels, 5508 RFC (source primaire RFC Editor séparée), template de panel, provenance et empreintes des PDF.
- scripts/ : construction, calibration réduite et fonction complète avec vérifications d'identifiabilité.
- results/ : coefficients, mesures, prédictions, graphiques, influence de l'édition 2022.
- docs/ : dictionnaire, contrôles, rapport, checklist de publication.

## Reproduction
Depuis ce dossier avec Python 3.12 :
    python -m pip install -r requirements.txt
    python scripts/build_data.py
    python scripts/calibrate_igf_reduced.py

Les RFC gelés sont déjà fournis. Pour les actualiser explicitement, télécharger l'index officiel https://www.rfc-editor.org/rfc-index.xml puis passer --rfc-xml chemin/rfc-index.xml au script de construction. Documenter date et empreinte ; ne pas écraser la collecte gelée sans changement de version.

Pour le modèle complet, renseigner data/dsgm_panel_template.csv à partir de mesures empiriques traçables, sauvegarder sous data/dsgm_panel_completed.csv, puis :
    python scripts/calibrate_dsgm_full.py data/dsgm_panel_completed.csv --cutoff 2019

Le template vide échoue volontairement. Le modèle réduit peut être reproduit hors ligne avec les données gelées, sous réserve des dépendances Python.

## Extension v0.2 (27 décembre 2026)
Les observations géographiques IETF issues des listes de participants ont été ajoutées : 46/60 réunions, 62 750 entrées, 14 années complètes. Lire docs/note_extension_v0.2.md. Les résultats exploratoires IGF v0.1 sont conservés, non remplacés.
    python scripts/build_ietf_country.py
    python scripts/compare_platforms.py
    python scripts/test_reconstruction_v02.py
Les sources web et HTML sont gelées sous forme d'agrégats et de provenance anonymes ; le parseur HTML historique optionnel est fourni. Aucun nom ou autre identifiant de participant n'est archivé. La version de travail ne constitue pas une calibration complète du DSGM.

Note CSV : lors de la lecture des codes pays, désactiver l'interprétation automatique de « NA » comme valeur manquante (Namibie) ; par exemple pandas.read_csv(..., keep_default_na=False) pour la table pays. Le script de construction utilise les codes textuels directement. Les brouillons de demandes aux secrétariats sont dans docs/demandes_donnees_secrétariats.md ; ils n'ont pas été envoyés.

## Extension v0.3 — lire en priorité
Voir docs/note_extension_v0.3.md (audit, source Vilnius 2010, panel proxy, diagnostics, limites et décision scientifique). Les notes v0.1/v0.2 sont conservées comme historique.

Reproduction intégrale des sorties gelées, depuis la racine :

    python scripts/build_data.py
    python scripts/calibrate_igf_reduced.py
    python scripts/build_ietf_country.py
    python scripts/compare_platforms.py
    python scripts/build_stakeholder_panel_v03.py
    python scripts/validate_ietf_temporal_v03.py
    python scripts/test_reconstruction_v03.py

La v0.3 comprend 18 années IGF avec catégories, 110 lignes brutes et 86 cellules proxy renseignées sur 120 lignes de panel distinctes par année/périmètre/nœud. Le panel est descriptif ; aucune calibration intégrale du DSGM n’est possible avec ces seules observations.


## Extension v0.4 — test par catégorie d'acteurs
    python scripts/test_panel_acteurs_v04.py
Voir docs/note_extension_v0.4.md. Résultats : results/panel_acteurs_metrics_v04.csv et panel_acteurs_diagnostics_v04.csv. Données inchangées depuis la v0.3.
