# Simulateur I-S-T

`index.html` est une page autonome : l'ouvrir dans un navigateur suffit. Elle ne charge aucune ressource externe et n'envoie aucune donnée.

| Onglet | Chapitre | Équations | Code Python de référence |
|---|---|---|---|
| Gouvernance G(t) | 6 | 2.3, 2.4, 6.1 à 6.3 ; région K (§ 6.2.3) | `generate_figures.py`, `figure_6_2_6_3.py`, `figure_6_4_comores.py` |
| Confiance · DTI | 5 | 5.2 à 5.4 | `dti.py` |
| Énergie de l'IA | 4 | Tableau 4.I, λ (§ 4.2.4) | `energie.py` |
| Participation · DSGM | 3 | 3.2 à 3.4 | `figure_3_2_dsgm.py` |

## Vérification

```bash
python simulateur/test_concordance.py
```

Le test (Node.js 18 ou plus, avec les dépendances de `requirements.txt`) extrait le JavaScript de la page et le compare au code Python, avec une tolérance de 1e-9.

## Limites

- Les paramètres sont fixés par hypothèse, non estimés sur données. Les courbes comparent des scénarios ; elles ne prévoient rien.
- La dynamique du DSGM n'est pas validée et le R² = 0,82 de Karim & Velo (2025a) n'est pas reproduit.
- Les conditions de viabilité portent sur la région K tout entière. La colonne « Trajectoire simulée » ne vaut que pour l'horizon choisi.
- Les tirages de robustesse n'utilisent pas le générateur de Python : les proportions diffèrent légèrement de celles de la thèse (98,1 % contre 98,0 %).
