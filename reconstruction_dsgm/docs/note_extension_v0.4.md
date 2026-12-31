# Reconstruction empirique v0.4 : test par catégorie d'acteurs

Données inchangées depuis la v0.3. Ajout d'un test du DSGM réduit, P_i(t+1) = alpha P_i(t) + c_i, sur cinq catégories d'acteurs de l'IGF.

- Hypothèses : soutien et obstacles constants par acteur ; I(t) et politiques omis ; utilisateurs finaux absents. Ce n'est pas le DSGM complet.
- Découpage : estimation jusqu'en 2018 (33 transitions), test 2019-2025 (35).
- Résultat : R² de test 0,469, contre 0,416 pour la moyenne de chaque acteur et 0,223 pour la persistance. R² intra-acteur : 0,090.
- alpha = 0,31, intervalle à 95 % de -0,34 à 0,96 : trop imprécis pour confirmer ou exclure 0,90.
- La note v0.3 écartait un R² agrégé entre acteurs, qui confond écarts permanents et dynamique. Il est donné ici pour montrer cette confusion : la moyenne de chaque acteur atteint déjà 0,85 en estimation.
- Regroupements de la variante principale : « Internet community » et « Academic and technical » avec la communauté technique ; parlementaires avec les gouvernements. La variante « categories_strictes » les écarte.
- Financement : remplacé par la simple année, il donne un R² de test comparable (0,795 contre 0,765). Il n'est pas interprétable comme un effet.
