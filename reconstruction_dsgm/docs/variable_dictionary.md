# Dictionnaire des variables — reconstruction DSGM v0.1

**Unités d'observation distinctes.** IGF : édition annuelle, puis région ou catégorie dans le périmètre publié. IETF : réunion plénière ; agrégation annuelle en occurrences de participation, et non personnes uniques. RFC : document publié et occurrences d'auteur.

## igf_annual_2006_2025.csv

| Champ | Définition / unité | Source / règle |
|---|---|---|
| year | Année de réunion (2006–2025) | Rapports IGF |
| venue | Ville/pays ou virtuel | Rapports IGF |
| africa_pct | Part africaine dans le dénominateur publié, en % | Valeur publiée ou calcul exact à partir de comptes ; cellule vide = inconnue |
| basis | onsite, registrations, reported_participants, online_registrations, combined_reported | Périmètre historique, non harmonisé artificiellement |
| quality | reported, approx_reported, derived_exact, preliminary_uncertain, unlabelled_chart, table_inconsistent | Drapeau documentaire |
| source, locator, note | Traçabilité exacte et réserves | Documents et URL |
| host_africa | 1 si édition physique en Afrique ; 0 sinon | Égypte 2009, Kenya 2011, Éthiopie 2022 ; 2020 virtuel |
| main_trust_fund_usd | Contributions globales au fonds principal, annuelles, USD nominaux | Tableau officiel, pas le soutien ciblé aux Africains |
| fund_source, fund_note | Provenance et limites | Fonds distinct du Global South |
| P = africa_pct/100 | Proxy régional observé | Modèle réduit, pas P_i par acteur du DSGM originel |
| lag_p | P de l'année précédente | Pas d'interpolation |
| fund_lag_log | log(1 + fonds principal année précédente / 1 000 000) | Proxy global exploratoire ; pas une mesure ciblée |

## igf_regions_raw.csv / igf_stakeholders_raw.csv
year, basis, category, value, unit (count ou percentage), source, locator, note. Catégories d'origine conservées. Une catégorie « host country » n'est pas redistribuée sans règle ; les organismes intergouvernementaux ne sont pas une région. L'absence d'une catégorie ne vaut jamais zéro. Les répartitions partielles ou arrondies peuvent ne pas sommer à 100. Aucune renormalisation artificielle.

## ietf_meetings_2006_2025.csv / ietf_annual_2006_2025.csv

| Champ | Définition |
|---|---|
| meeting | Numéro officiel (65–124) |
| year, dates, location | Année et lieu du Datatracker |
| scope | hybrid (deux comptes), online (virtuel), unspecified (compte sans ventilation) |
| onsite, online | Comptes explicitement indiqués ; vide si non ventilé ; 0 onsite pour réunion entièrement virtuelle |
| total | Total indiqué ou somme des modes explicites |
| physical_venue, venue_africa | Réunion physique et lieu en Afrique ; vide pour le dernier champ si virtuelle |
| country_breakdown_available_in_extract | Faux : pays des participants absents de cet extrait |
| participant_meeting_occurrences | Somme des effectifs des trois réunions annuelles, pas de personnes uniques |
| onsite_known, online_known | Nombre de réunions ventilées ; somme renseignée uniquement si les trois sont connues |
| meetings, physical_venues, africa_physical_venues | Comptes des réunions, géographie du lieu et non des entrants |
| source_url, source_locator | URL et repérage dans l'extrait textuel du 27 décembre 2026 |

## rfc_editor_publications_2006_2025.csv / rfc_editor_annual_by_stream.csv
rfc : identifiant unique ; year, month ; stream (IETF, IAB, IRTF, INDEPENDENT, Editorial) ; author_slots = nombre d'entrées auteur par document ; un même auteur peut être compté sur plusieurs documents. wg = groupe indiqué, éventuellement vide. publications = compte de RFC par année et stream. Aucun pays d'auteur dans l'index, aucune attribution par nom.

## igf_global_south_host_contributions.csv
Contributions cumulées des pays hôtes au soutien Global South depuis 2019. Ne suffit pas à dater un versement ni à identifier région/nombre des bénéficiaires. Distinct du fonds principal, non calibré.

## Schéma du DSGM complet (non observable intégralement dans le corpus)

| Champ requis | Opérationnalisation à arrêter avant estimation |
|---|---|
| node | Même catégorie de parties prenantes (ou régions, modèle distinct) chaque année |
| year | Pas annuel ; aucun saut implicite |
| P | Niveau de participation comparable, défini à l'avance, 0–1 |
| S | Soutien institutionnel effectivement accessible au nœud, normalisé 0–1 (ex. bourses/demandes éligibles) |
| O | Barrière systémique observée au nœud, normalisée 0–1 (coût relatif, visas, langue ; méthode indépendante) |
| I | Indice global DSGM calculé à partir de P et poids pré-spécifiés au même t |
| pi | Intervention d'inclusion documentée, intensité 0–1, sans utiliser les résultats futurs |
| source_P, source_S, source_O, source_I, source_pi | Source, date, page/URL et règle de calcul par observation |

S, O et pi ne sont pas des nombres libres destinés à retrouver 0,82. Ne pas confondre part de participants et influence, finance globale et soutien ciblé. Les poids W requièrent des mesures indépendantes ou le statut d'hypothèses. Ne pas confondre groupes ONU, géographie de résidence et Sud global : définir la classification et ses cas limites.

## Extension v0.2 : pays déclaré et participation aux réunions IETF
- roster_entries : nombre de lignes du tableau officiel d'une réunion. Ce ne sont ni des individus uniques sur 20 ans, ni nécessairement le total annoncé dans Past Meetings, ni tous les inscrits.
- country_code : code de pays déclaré dans la colonne Country / ISO 3166 ; ne mesure pas nationalité, origine, lieu de naissance ou résidence vérifiée. UNKNOWN : absence ou code non exploitable.
- region : regroupement par UN M49 (voir un_m49_country_mapping.csv). Les codes absents ou sans région dans la table de référence restent Unknown. TW et AQ ne sont pas attribués arbitrairement ; le code brut est conservé.
- mode : onsite/remote lorsque publié par la table ; unspecified sinon. Ne pas imputer le mode à partir du format de l'événement.
- africa_pct_all : 100 × lignes associées à l'Afrique / toutes les lignes de liste, y compris pays non classés.
- africa_pct_known : 100 × lignes associées à l'Afrique / lignes avec région classée.
- africa_pct_upper_if_all_unknown_africa : borne arithmétique extrême, non estimation (toutes les lignes non classées supposées africaines).
- complete_year : trois réunions avec listes de pays effectivement extraites. Ne garantit pas leur exhaustivité populationnelle.
- pair_descriptive_complete : année avec trois listes IETF et valeur IGF retenue pour le scénario principal ; ne signifie pas que les deux univers sont homogènes.

## Extension v0.3 : panel de composition IGF et diagnostics indépendants
- onsite_badges : répartition selon les badges émis (2010, Fig. 1), pas la présence mesurée.
- participation_share_pct : part de la catégorie brute, ou compte rapporté au total de la ventilation correspondante ; c'est un proxy descriptif, pas P_i calibré. Cellule vide = inconnue.
- node : correspondance stricte Government→states, Private sector→private_sector, Civil society→civil_society, Technical community→technical_community, IGO→international_organizations (proxy étroit), end_users sans observation. Les catégories mixtes ou hors graphe ne sont pas redistribuées.
- denominator_count : nombre de lignes de la distribution comptée lorsque disponible ; ne pas fabriquer de nombre à partir des pourcentages arrondis.
- status : observed_proxy ou unobserved. Les colonnes S, O, I, pi restent vides ; ce panel n'est pas le fichier d'entrée du DSGM complet.
- raw_sum : somme brute dans l'unité source (count ou percentage), sans renormaliser. observed_nodes : nœuds strictement mappés sur six. full_dsgm_ready : faux si toutes les mesures requises ne sont pas disponibles.
- Fichiers de diagnostics : score RMSE et MAE en points de pourcentage ; R² test calculé seulement pour les séries régionales IETF, dont la cible et la variance sont communes à un même test. Les variantes de dénominateur et d'années IETF ne sont pas utilisées pour choisir un modèle après coup.
