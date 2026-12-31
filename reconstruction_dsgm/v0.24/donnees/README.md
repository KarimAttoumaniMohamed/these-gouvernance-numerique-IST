# Données agrégées et catalogue des sources

Tables ayant servi à la reconstruction empirique du chapitre 3 (2006-2025), regroupées par origine.

| Dossier | Contenu |
|---|---|
| `IGF/` | Participation, groupes d'acteurs, soutien, politiques, relevés des pages officielles |
| `IGF_financement/` | Fonds principal, comptes 2015-2025, aides au voyage, rapports CSTD |
| `IETF/` | Enquêtes, obstacles, finances, dispenses de frais, signatures de RFC par pays et secteur (effectifs) |
| `UIT/` | Indicateurs régionaux de connectivité |
| `Banque_mondiale/` | Indicateurs WDI par pays et année, dictionnaire, adresses de téléchargement |
| `synthese/` | Table annuelle réunissant les sources, et correspondance des champs |
| `SOURCES.csv` | Catalogue des documents sources : fichier, taille, empreinte SHA-256, site d'origine |

Lors de la lecture des codes pays, désactiver l'interprétation de « NA » (Namibie) comme valeur manquante.

## Ce qui n'est pas redistribué
- **Documents originaux** (rapports IGF, CSTD, IETF, UIT, états financiers) : ils appartiennent à leurs éditeurs. L'empreinte SHA-256 de `SOURCES.csv` permet de vérifier que l'on dispose du même fichier.
- **Tables individuelles ou indirectement identifiantes** : signatures de RFC ligne à ligne, intitulés d'Internet-Drafts, bourses de l'ISOC par réunion et par pays.
- **Paniers tarifaires de l'UIT par pays** : à télécharger auprès de l'UIT.

## Conditions
Les données de la Banque mondiale (World Development Indicators) sont sous licence CC BY 4.0. Pour les autres sources, citer l'organisme d'origine et respecter ses conditions. La licence MIT du dépôt couvre le code, pas les données de tiers.

## Limites
Les périmètres et dénominateurs changent selon les éditions ; voir les colonnes de qualification. Ces données ne permettent pas de calibrer le DSGM complet.
