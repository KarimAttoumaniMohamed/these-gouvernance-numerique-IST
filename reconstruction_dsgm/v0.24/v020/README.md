# DSGM v0.20 — Measurement & Proxy Design
Karim ATTOUMANI MOHAMED — travail post-soutenance, 28 décembre 2026.

Complément autonome à v0.19 (ne remplace pas les archives des sources primaires). Objectif : distinguer mesures, parts et indices ; tester une dynamique compositionnelle sur la classification des signatures IETF ; borner le biais d'affiliation non classée.

## Reproduire
```bash
python -m pip install -r requirements.txt
python scripts/build_measurement.py
```
Les sept entrées sont des snapshots vérifiés par SHA-256 dans le manifeste v0.19. Le script contrôle à nouveau leurs empreintes, les totaux, les simplexes, les bornes et la reproduction des métriques v0.19. Conserver v0.19 ainsi que les archives de reconstruction v0.12–v0.18b pour les sources et la traçabilité amont.

## Résultat
- 240 bornes sectorielles (2 scénarios × 20 ans × 6 nœuds), 40 intervalles d'indices conditionnels.
- En 2025 : 616 signatures de RFC du flux IETF ; 247 non classées (40,10 %), 357 classées privé (57,95 %). Sous hypothèse de classification correcte et de six catégories exhaustives, la part privée possible est 57,95–98,05 % ; celle des utilisateurs finaux 0–40,10 %. Ce sont des limites d'identification, pas des intervalles de confiance.
- Test historique 2020–2025 : moyenne d'apprentissage RMSE 1,476 pp ; dynamique linéaire 2,011 pp ; Hellinger 2,023 pp ; persistance 3,052 pp. La moyenne est préférable au modèle dynamique sur la spécification principale.
- Aucun R² du DSGM original n'est calculable avec ces données. Le R² 0,82 reste non indépendamment reproduit.
- Aucune série IGF ne franchit le seuil de couverture temporelle v0.19 à périmètre constant.
- Les années 2020–2025 ont déjà été explorées en v0.19 : test historique, pas validation externe aveugle. Les 36 cellules du test ne constituent pas 36 années ni des observations indépendantes.

## Contenu
- docs/measurement_protocol.md : identification mathématique, dictionnaire, règles de décision.
- inputs/ : 7 snapshots et manifeste de provenance.
- results/ : bornes, indices, métriques, coefficients, prédictions, graphiques, contrôle IGF, résumé JSON.
- scripts/ : code Python exécutable.
- manifest_sha256.txt : intégrité de l'archive (hors manifeste).
