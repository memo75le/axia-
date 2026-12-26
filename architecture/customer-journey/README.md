# AXIA — Parcours client de référence

**Source :** section « Parcours client — Parcours_client_ » de `AXIA_MEGA_DOSSIER_NOTION.txt` (26 décembre 2026).  
**Statut :** structure fonctionnelle de référence ; aucune étape n'est déclarée opérationnelle par ce document.

Le parcours comporte 13 phases, conservées dans l'ordre source. Les noms ci-dessous représentent les domaines fonctionnels à concevoir et relier aux systèmes existants, sans créer de second système de paiement.

| Étape | Phase | Sous-domaines |
|---|---|---|
| 00 | ACQUISITION_CLIENT | canaux_acquisition, landing_pages, lead_capture, tracking_acquisition |
| 01 | ONBOARDING_CLIENT | telechargement, creation_compte, kyc, wallet_creation, bienvenue |
| 02 | PREMIERE_UTILISATION | decouverte_app, premier_depot, premiere_carte, premier_invest |
| 03 | UTILISATION_QUOTIDIENNE | wallet_quotidien, carte_quotidien, invest_quotidien, trading_quotidien, gestion_credit |
| 04 | FORMATION_EDUCATION | academy_intro, cours_youtube, codes_validation, certificats, rewards_education |
| 05 | SERVICES_AVANCES | assurance, sante, agro, energie, immobilier, transport, market_temporaire |
| 06 | COMMUNAUTE_CHAT | chat_prive, groupes_clients, groupes_officiels, canaux, communaute_10k |
| 07 | PARRAINAGE_FIDELITE | parrainage, fidelite, promotions, rewards_quotidiens |
| 08 | SERVICES_CLIENT | support, reclamations, aide_faq, urgence |
| 09 | UPGRADES_PREMIUM | premium_2000_xaf, vip_10000_xaf, entreprise_50000_xaf, upgrade_auto |
| 10 | MONETISATION_CLIENT | revenus_client, depenses_client, wallet_rewards |
| 11 | DASHBOARD_CLIENT | vue_ensemble, analytics_personnel, preferences, confidentialite |
| 12 | OFFBOARDING | inactif_30j, inactif_90j, fermeture_compte, feedback |

## Règles d'application

1. Raccorder chaque phase aux systèmes 00–55 et plateformes MP01–MP20 par une matrice vérifiée ; ne pas inventer de correspondances.
2. Les étapes KYC, identité, sécurité, support, confidentialité et fermeture de compte doivent être conçues comme des workflows contrôlés et auditables.
3. Tous les dépôts, retraits, transferts, paiements, remboursements, abonnements et récompenses monétaires passent par MP01 AXIA Finance. Aucun parcours ne possède son propre grand livre.
4. Les références à « 11 plateformes » dans l'étape d'inscription sont historiques et contradictoires avec le portefeuille canonique de 20 plateformes ; elles ne sont pas utilisées comme compte officiel.
5. Les montants, bonus, frais, taux, rendements, plafonds, délais, noms de fournisseurs et promesses de performance cités dans les commentaires de la source sont des hypothèses historiques à valider. Ils ne doivent pas être affichés comme tarifs, garanties ou données réelles.
6. Les canaux de téléchargement, USSD, cartes, Mobile Money, téléconsultation, assurance, trading et livraison ne sont pas réputés intégrés par la seule présence de leur nom dans ce parcours.

## Phases

### 00 — ACQUISITION_CLIENT
- `canaux_acquisition`
- `landing_pages`
- `lead_capture`
- `tracking_acquisition`

### 01 — ONBOARDING_CLIENT
- `telechargement`
- `creation_compte`
- `kyc`
- `wallet_creation`
- `bienvenue`

### 02 — PREMIERE_UTILISATION
- `decouverte_app`
- `premier_depot`
- `premiere_carte`
- `premier_invest`

### 03 — UTILISATION_QUOTIDIENNE
- `wallet_quotidien`
- `carte_quotidien`
- `invest_quotidien`
- `trading_quotidien`
- `gestion_credit`

### 04 — FORMATION_EDUCATION
- `academy_intro`
- `cours_youtube`
- `codes_validation`
- `certificats`
- `rewards_education`

### 05 — SERVICES_AVANCES
- `assurance`
- `sante`
- `agro`
- `energie`
- `immobilier`
- `transport`
- `market_temporaire`

### 06 — COMMUNAUTE_CHAT
- `chat_prive`
- `groupes_clients`
- `groupes_officiels`
- `canaux`
- `communaute_10k`

### 07 — PARRAINAGE_FIDELITE
- `parrainage`
- `fidelite`
- `promotions`
- `rewards_quotidiens`

### 08 — SERVICES_CLIENT
- `support`
- `reclamations`
- `aide_faq`
- `urgence`

### 09 — UPGRADES_PREMIUM
- `premium_2000_xaf`
- `vip_10000_xaf`
- `entreprise_50000_xaf`
- `upgrade_auto`

### 10 — MONETISATION_CLIENT
- `revenus_client`
- `depenses_client`
- `wallet_rewards`

### 11 — DASHBOARD_CLIENT
- `vue_ensemble`
- `analytics_personnel`
- `preferences`
- `confidentialite`

### 12 — OFFBOARDING
- `inactif_30j`
- `inactif_90j`
- `fermeture_compte`
- `feedback`

## État

- Référence structurée : oui.
- Parcours relié à des contrats API vérifiés de bout en bout : non démontré.
- Paiements et intégrations externes réels : désactivés / non prouvés.
- Prochaine étape : compléter la matrice par composant avec chemin source, plateforme canonique, service transverse, chemin GitHub, contrat API, propriétaire des données, dépendances, statut, preuve et décision.
