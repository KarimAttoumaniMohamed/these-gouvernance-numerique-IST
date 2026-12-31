# Reconstruction empirique du DSGM, v0.24 (sélection publique)

28 décembre 2026. Cette sélection reprend les étapes rejouables sans document tiers. Les rapports de l'IGF, de la CSTD et de l'UIT, les listes nominatives et les archives personnelles **ne sont pas redistribués** : les sources sont citées avec leur page et leur empreinte SHA-256.

| Dossier | Contenu | Rejouer |
|---|---|---|
| `v020/` | Composition des signatures de RFC (flux IETF), bornes sectorielles | `python v020/scripts/build_measurement.py` |
| `v021/` | Résultats seuls : simulations historiques rejouées (960 cellules, écart max 6,7e-16) | voir `simulation/figure_3_2_dsgm.py` |
| `v022/` | Base IGF issue des rapports : 369 assertions, 20 éditions | `python v022/scripts/build_igf_report_dataset.py` |
| `v023/` | Composition IGF à quatre groupes et test 2017-2019 | `python v023/scripts/fit_igf_composition.py` |
| `donnees/` | Tables agrégées IGF, IETF, UIT et Banque mondiale ; catalogue des documents sources (`SOURCES.csv`) | données seules |
| `sensibilite_r2_igf.py` | R² descriptif en retirant une édition à la fois | `python sensibilite_r2_igf.py v022/results/onsite_same_scope_pairs.csv` |

## Ce que ces résultats disent
- Le R² = 0,82 de Karim & Velo (2025a) **n'est pas reproduit**. Il n'est pas démontré faux : les données et le protocole d'origine n'ont pas été retrouvés.
- Aucune ligne ne réunit participation, soutien, obstacles et politiques par catégorie d'acteurs. **Le DSGM complet n'est donc pas calibré.**
- Sur la composition IGF, la persistance est la meilleure référence (trois années de test) ; dans le test par catégorie d'acteurs de la v0.4, elle est la moins bonne. Aucun classement robuste ne s'en dégage.
- Le R² descriptif effectifs/pays (7 éditions) vaut 0,52 et varie de 0,38 à 0,83 selon l'édition retirée. La valeur 0,8274 de `v022` est le maximum de cet intervalle : **ne pas la citer comme une confirmation de 0,82**.

Les notes internes de `v020` à `v023` décrivent l'état du travail à leur date ; elles mentionnent des extraits (`evidence/`) conservés dans l'archive privée.
