# Journal des modifications

## 3.2.0 (2026-12-31)
- Ajout de `reconstruction_dsgm/` (v0.4) : données agrégées IGF et IETF, sources, scripts, tests.
- Correction : l'annotation « R² = 0,82 » de la figure 3.2 était un texte fixe, non calculé. Elle est retirée. Cette valeur est celle de Karim & Velo (2025a) ; elle n'a pas été répliquée.
- Figure 3.1 redessinée (`figure_3_1_dsgm.py`) : sens, poids et distance d = -ln W. Le panneau (b), qui traçait des courbes posées et non simulées, est retiré.
- Ajout de `reconstruction_dsgm/v0.24/` : sélection publique et rejouable (base IGF issue des rapports, compositions IGF et RFC).
- **Rectificatif** : `data/README_donnees.md` mentionnait un jeu de données IGF non publié et une interpolation pour 2008 et 2012. Aucun jeu de ce type n'a été utilisé ; la série vient des rapports publics.
- Ajout de `reconstruction_dsgm/v0.24/donnees/` : tables agrégées IGF, financement, IETF, UIT et Banque mondiale, et catalogue des documents sources.
- Ajout de `reconstruction_dsgm/v0.25/` : figures 3.3 à 3.8 et spécifications réduites du chapitre 3 (données, script, résultats).
- Figure 3.2 recalculée sur 20 transitions (`figure_3_2_dsgm.py`) : H normalisée par ln(6) ; seuil d'équité et statistiques non vérifiées retirés.
- Ajout de `verifications_post_soutenance.py` : viabilité, valeur de bascule, coûts de transaction.
- Ajout de `simulateur/` : page interactive autonome des quatre modèles, avec un test qui la compare au code Python.
- Coût de transaction du scénario A : 5,15 fois la référence, et non 5,14 (le DTI n'est plus arrondi avant le calcul).
- Autres résultats des chapitres 4 à 6 inchangés.
