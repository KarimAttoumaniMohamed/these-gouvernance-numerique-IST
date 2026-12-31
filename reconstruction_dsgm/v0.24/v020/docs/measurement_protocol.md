# Protocole de mesure v0.20 — proposition à figer avant nouvelle calibration
## 1. Modèle original et unité
La formulation de référence reprise de v0.19 est P_i(t+1)=αP_i(t)+βS_i(t)−γ[O_i(t)+μI(t)]+δπ_i(t), I(t)=(1/6)Σ_i w_i P_i(t)/max_j P_j(t). Garder les six nœuds d'origine. Fixer les poids et leur normalisation avant estimation (moyenne des poids = 1 proposée ; ne pas confondre avec les poids de réseau).
La mesure d'un taux absolu P_i=N_i/E_i est une convention opérationnelle proposée (pas la preuve que le manuscrit utilisait historiquement ce dénominateur). N_i et E_i doivent partager le même périmètre. E_i>0, N_i≤E_i. Pas de division par le total des participants si la cible est un taux d'éligibilité. Le domaine doit respecter 0≤P_i(t+1)≤1 ; ne pas tronquer silencieusement. I indéfini si tous les P_i sont nuls. H normalisé = −Σ q_i ln(q_i)/ln(6), 0 ln 0=0, q_i=P_i/ΣP_j lorsque somme positive ; indéfini sinon. Ne pas interpréter H comme un taux d'accès.

## 2. Pourquoi les parts ne suffisent pas à reconstruire P
Soit M=ΣP et q_i=P_i/M. À M>0, la sommation donne :
M(t+1)=αM(t)+βΣS−γΣO−6γμI+δΣπ.
Par conséquent :
q_i(t+1)=[αM(t)q_i(t)+βS_i(t)−γ(O_i(t)+μI(t))+δπ_i(t)]/M(t+1).
Cette expression n'est définie que pour M(t+1)>0 et des numérateurs non négatifs ; elle dépend de M, qui n'est pas identifié par q. Multiplier tous les coefficients α, β, γ, δ par une même constante positive ne change pas la prédiction fermée à un pas (à M et covariables fixés, sous faisabilité). Une estimation sur q ne peut donc pas valider les coefficients originaux. I est invariant à l'échelle commune de P, mais cela ne rend pas P identifiable. Les parts de signatures ou de participants sont, en outre, des quantités différentes de P_i/Σ P_j lorsque les populations éligibles diffèrent.

## 3. Adaptation compositionnelle distincte (DSGM-C, non calibrée)
Proposition : q_i(t+1)=exp(log b_i(t)+β_C S_i(t)−γ_C O_i(t)+δ_C π_i(t))/Σ_j exp(log b_j(t)+β_C S_j(t)−γ_C O_j(t)+δ_C π_j(t)).
Base b_i=(1−λ)m_i+λq_i(t), où m est moyenne d'apprentissage. Cette combinaison préserve la somme 1 et, en cas de b_i=0, définir le terme exponentiel à zéro (support restreint ; une absence de classification n'est pas une absence structurelle). Le terme commun −γ_C μ I disparaît exactement par normalisation exponentielle : μ ne peut pas être identifié par ce mécanisme. Une éventuelle action différentielle par nœud serait une nouvelle hypothèse, pas une correction invisible du modèle initial. S, O et π ne sont pas encore mesurés de manière comparable, donc aucun coefficient DSGM-C n'est estimé.

Benchmark descriptif distinct et réellement exécuté : interpolation linéaire, et interpolation de Hellinger q̂_i=[λ√q_i(t)+(1−λ)√m_i]^2 / Σ_j[λ√q_j(t)+(1−λ)√m_j]^2. λ∈[0,1] est ajusté aux erreurs quadratiques des parts en apprentissage 2007–2019 ; test historique 2020–2025 à un pas conditionnel au dernier lag observé. Moyenne de référence calculée uniquement en apprentissage ; aucune optimisation sur années test dans ce script. Quatre variantes : stricte / académique élargie × toutes signatures / seules signatures classées. Principale : stricte, toutes signatures du flux IETF. Unclassified est une catégorie de mesure résiduelle, jamais le sixième nœud users. La variante mapped-only est une sensibilité potentiellement biaisée par sélection. Pas de causalité ni prévision récursive.

## 4. Bornes conditionnelles d'identification
Sous les hypothèses (fortes et déclarées) que les classifications positives sont correctes et que les six secteurs théoriques sont mutuellement exclusifs et exhaustifs, l_i=c_i/N où c_i est le nombre classé dans i, et u est la fraction non classée. Ensemble de compositions compatibles : q_i≥l_i et Σq_i=1. Donc q_i∈[l_i,l_i+u]. Les bornes marginales supérieures ne sont pas simultanément réalisables pour u>0.
Min H : allouer tout u à la catégorie ayant le plus grand l_i (majorisation). Max H : égaliser les petites catégories sous contraintes q_i≥l_i (water-filling). Normaliser par ln6. Pour poids égaux, I_rel=1/(6 max_i q_i) ; bornes [1/(6(max l_i+u)), 1/(6 max(max l_i,1/6))]. I_rel porte sur des compositions hypothétiques de signatures, pas une mesure de l'inclusion absolue au DSGM.
L'unité est la signature d'auteur de RFC du flux IETF ; ni individus uniques, ni participants aux réunions, ni pays, ni population éligible. Les affiliations multi-secteurs, erreurs de mapping et biais de sélection ne sont pas couverts par ces bornes. Ce ne sont pas des intervalles probabilistes ni un traitement MAR des données manquantes.

## 5. Mesure des variables : conventions proposées
| Variable | Mesure recherchée | Sources candidates / interdits |
|---|---|---|
| P | N participants uniques / E éligibles par plateforme, nœud, année et mode ; dédupliquer | IGF participants/inscriptions distincts ; IETF réunions/personnes distincts ; signatures RFC uniquement production écrite |
| S | bénéficiaires d'un soutien ciblé / population définie éligible à ce soutien, ou intensité explicitement étalonnée | missions, personnes, bourses, waivers, montants séparés ; budget global ≠ soutien sectoriel |
| O | mesure des obstacles préalables à l'issue, échelle commune et comparable | enquêtes de barrières sectorielles ; connectivité UIT/WDI en contexte, pas substitut automatique |
| π | exposition documentée à des mesures politiques d'inclusion ciblées, dénominateur et dates fixés | événements et décisions seules insuffisants ; distinguer de S |
| I | indice dérivé des six P et poids fixés | ne pas insérer un I calculé à partir de la cible future |
| H | entropie normalisée dérivée des six P ; H descriptif sur parts compatible seulement | catégories exhaustives et périmètre commun |
| q obs | part dans un total enregistré de même unité et périmètre | ne pas fusionner inscriptions, badges, présence en ligne ou signatures |
Aucune donnée absente ne doit devenir zéro sans attestation. Ne pas mélanger les deux plateformes dans un même ajustement sans modèle de mesure et justification.

## 6. Décision et validation
Les R² poolés élevés résultent surtout des différences de niveau entre catégories. Le R² centré par catégorie compare aux moyennes de la période évaluée (diagnostique), et skill_vs_training_mean compare à une référence utilisable sans données test. Un R² négatif est possible ; ne pas le transformer en 0. L'interpolation Hellinger ne bat pas la moyenne sur spécification principale. L'IGF est exclu du benchmark : aucune série ne franchit la règle temporelle à périmètre constant du protocole v0.19 (10 transitions d'apprentissage et 5 de test, avant contrôle du panel complet). L'absence de mesure des variables originales interdit toute calibration complète, y compris par optimisation contrainte.
Prochain point de décision : rechercher les séries historiques réellement comparables, ou déclarer explicitement l'absence de dénominateur identifiable et requalifier l'analyse originale en simulation exploratoire si celle-ci provenait du code de simulation. Ne pas attribuer cette origine au R² de 0,82 sans audit du calcul historique. Ne pas publier GitHub/Zenodo comme reproduction validée tant que l'origine du score et la mesure des variables ne sont pas établies. Si nouvelle calibration réalisable, figer spécification, unités, poids, critères d'inclusion, métriques et validation temporelle avant ajustement ; collecter une période externe prospective pour validation indépendante.
