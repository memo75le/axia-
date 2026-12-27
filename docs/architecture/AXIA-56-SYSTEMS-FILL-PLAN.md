# AXIA — Fiches de remplissage des 56 systèmes (00–55)



**Date de relevé : 27 décembre 2026.** Cette fiche est construite à partir du registre Notion, de l'arborescence 00–55 et du TXT AXIA du 26 décembre 2026, puis comparée à l'arbre GitHub de la branche de travail.



## Ce que ce document fait



- Donne une mission à chacun des 56 systèmes.

- Inventorie les sous-dossiers réellement présents dans la branche.

- Indique les fichiers déjà présents, sans les déclarer opérationnels.

- Définit les livrables attendus avant qu'un système soit considéré comme réalisé.



## Règles de réalisation



1. Ne pas remplacer ou écraser un prototype historique sans audit et conservation.

2. Ne pas fabriquer de secrets, clés, données clients, contrats fournisseurs ou paramètres de production.

3. MP01 AXIA Finance reste l'autorité unique du grand livre, des paiements, transferts, remboursements et règlements.

4. Réutiliser les huit services transverses : AXIA ID, Gateway, Data, AI Studio, Search, Notify, Documents et Audit & Security.

5. Un dossier, un README ou un profil d'agent ne constitue pas une fonction opérationnelle.

6. Le statut opérationnel exige code, tests reproductibles, sécurité, observabilité, recette et preuve de déploiement.



## Inventaire réel de la branche



- Racines de systèmes : 56.

- Marqueurs `.gitkeep` recensés avant remplissage : 846 ; marqueurs restants après remplissage : 0.
- Répertoires qui avaient un marqueur : 846 ; chaque emplacement possède maintenant un README de référence (les README préexistants ont été préservés).

- Référence historique : environ 2 570 dossiers et 15 689 fichiers annoncés dans le TXT ; ces nombres ne sont pas une mesure actuelle vérifiée.



## Fiches par système



## 00_QG_DIGITAL

**Mission :** QG digital : gouvernance, direction, équipes, KPI, reporting et stratégie.

**Dossiers recensés :** 36

- `communication_interne/`
- `communication_interne/annonces/`
- `communication_interne/newsletter/`
- `communication_interne/reunions/`
- `direction/`
- `direction/caio/`
- `direction/cfo/`
- `direction/coo/`
- `direction/cto/`
- `direction/pdg/`
- `equipes/`
- `equipes/equipe_dev/`
- `equipes/equipe_finance/`
- `equipes/equipe_ia/`
- `equipes/equipe_marketing/`
- `equipes/equipe_securite/`
- `equipes/equipe_support/`
- `kpis_temps_reel/`
- `kpis_temps_reel/cac_ltv/`
- `kpis_temps_reel/churn_rate/`
- `kpis_temps_reel/marge_nette/`
- `kpis_temps_reel/revenus_journaliers/`
- `kpis_temps_reel/transactions/`
- `kpis_temps_reel/utilisateurs_actifs/`
- `reporting/`
- `reporting/audit_interne/`
- `reporting/rapport_annuel/`
- `reporting/rapport_hebdo/`
- `reporting/rapport_mensuel/`
- `reporting/rapport_trimestriel/`
- `strategie/`
- `strategie/analyse_concurrence/`
- `strategie/objectifs_trimestriels/`
- `strategie/roadmap_2026/`
- `strategie/roadmap_2027/`
- `strategie/veille_technologique/`

**Fichiers déjà présents (hors marqueurs) :** `README.md`, `SYSTEM_SPEC.yaml`, `communication_interne/README.md`, `communication_interne/annonces.py`, `communication_interne/newsletter.py`, `communication_interne/reunions.py`, `direction/README.md`, `direction/caio.py`, `direction/cfo.py`, `direction/coo.py`, `direction/cto.py`, `direction/pdg.py`, `equipes/README.md`, `equipes/equipe_dev.py`, `equipes/equipe_finance.py`, `equipes/equipe_ia.py`, `equipes/equipe_marketing.py`, `equipes/equipe_securite.py`, `equipes/equipe_support.py`, `kpis_temps_reel/README.md`, `kpis_temps_reel/cac_ltv.py`, `kpis_temps_reel/churn_rate.py`, `kpis_temps_reel/marge_nette.py`, `kpis_temps_reel/revenus_journaliers.py`, `kpis_temps_reel/transactions.py`, `kpis_temps_reel/utilisateurs_actifs.py`, `reporting/README.md`, `reporting/audit_interne.py`, `reporting/rapport_annuel.py`, `reporting/rapport_hebdo.py`, `reporting/rapport_mensuel.py`, `reporting/rapport_trimestriel.py`, `strategie/README.md`, `strategie/analyse_concurrence.py`, `strategie/objectifs_trimestriels.py`, `strategie/roadmap_2026.py`, `strategie/roadmap_2027.py`, `strategie/veille_technologique.py`

**Livrables à produire :** exigences validées, contrat API/événement, schéma de données, règles métier, contrôles d'accès, tests, documentation d'exploitation et preuves de recette.

**État :** SPECIFICATION_ONLY / SCAFFOLD_ONLY tant que l'implémentation et sa validation ne sont pas prouvées.

## 01_SYSTEME_EXPLOITATION

**Mission :** OS KIMIA : noyau, processus, ordonnanceur, mémoire, bus, neurones/agents et API système.

**Dossiers recensés :** 71

- `1.1_KERNEL/`
- `1.1_KERNEL/ipc/`
- `1.1_KERNEL/memoire_virtuelle/`
- `1.1_KERNEL/noyau/`
- `1.1_KERNEL/ordonnanceur/`
- `1.1_KERNEL/processus/`
- `1.1_KERNEL/prototypes/`
- `1.1_KERNEL/prototypes/legacy-v1/`
- `1.1_KERNEL/signaux/`
- `1.1_KERNEL/watchdog/`
- `1.2_NEURONES_AGENTS/`
- `1.2_NEURONES_AGENTS/base/`
- `1.2_NEURONES_AGENTS/neurone_api/`
- `1.2_NEURONES_AGENTS/neurone_app/`
- `1.2_NEURONES_AGENTS/neurone_cnk/`
- `1.2_NEURONES_AGENTS/neurone_cnk_ia/`
- `1.2_NEURONES_AGENTS/neurone_communication/`
- `1.2_NEURONES_AGENTS/neurone_decision/`
- `1.2_NEURONES_AGENTS/neurone_enigma/`
- `1.2_NEURONES_AGENTS/neurone_flux/`
- `1.2_NEURONES_AGENTS/neurone_hks/`
- `1.2_NEURONES_AGENTS/neurone_hks/I/`
- `1.2_NEURONES_AGENTS/neurone_hks/II/`
- `1.2_NEURONES_AGENTS/neurone_hks/III/`
- `1.2_NEURONES_AGENTS/neurone_hks/core/`
- `1.2_NEURONES_AGENTS/neurone_ia/`
- `1.2_NEURONES_AGENTS/neurone_mem/`
- `1.2_NEURONES_AGENTS/neurone_protocol/`
- `1.2_NEURONES_AGENTS/neurone_securite/`
- `1.2_NEURONES_AGENTS/neurone_sync/`
- `1.2_NEURONES_AGENTS/neurone_validation/`
- `1.2_NEURONES_AGENTS/registre/`
- `1.3_CERVEAU/`
- `1.3_CERVEAU/cerveau/`
- `1.3_CERVEAU/lobes/`
- `1.3_CERVEAU/lobes/central/`
- `1.3_CERVEAU/lobes/frontal/`
- `1.3_CERVEAU/lobes/limbique/`
- `1.3_CERVEAU/lobes/occipital/`
- `1.3_CERVEAU/lobes/parietal/`
- `1.3_CERVEAU/lobes/temporal/`
- `1.3_CERVEAU/prototypes/`
- `1.3_CERVEAU/prototypes/legacy-v1/`
- `1.3_CERVEAU/sandra/`
- `1.3_CERVEAU/synapse/`
- `1.4_BUS/`
- `1.4_BUS/bus/`
- `1.4_BUS/protocole/`
- `1.4_BUS/queue/`
- `1.4_BUS/routage/`
- `1.4_BUS/segment_commande/`
- `1.4_BUS/segment_flux/`
- `1.4_BUS/segment_memoire/`
- `1.4_BUS/segment_securite/`
- `1.5_MEMOIRE/`
- `1.5_MEMOIRE/cache/`
- `1.5_MEMOIRE/court_terme/`
- `1.5_MEMOIRE/index/`
- `1.5_MEMOIRE/long_terme/`
- `1.5_MEMOIRE/vectorielle/`
- `1.6_SERVICES/`
- `1.6_SERVICES/service_config/`
- `1.6_SERVICES/service_fichiers/`
- `1.6_SERVICES/service_logs/`
- `1.6_SERVICES/service_reseau/`
- `1.6_SERVICES/service_utilisateurs/`
- `1.7_API_SYSTEME/`
- `1.7_API_SYSTEME/main/`
- `1.7_API_SYSTEME/prototypes/`
- `1.7_API_SYSTEME/prototypes/legacy-v1/`
- `1.7_API_SYSTEME/routes/`

**Fichiers déjà présents (hors marqueurs) :** `1.1_KERNEL/README.md`, `1.1_KERNEL/ipc.py`, `1.1_KERNEL/memoire_virtuelle.py`, `1.1_KERNEL/noyau.py`, `1.1_KERNEL/ordonnanceur.py`, `1.1_KERNEL/processus.py`, `1.1_KERNEL/prototypes/README.md`, `1.1_KERNEL/prototypes/legacy-v1/README.md`, `1.1_KERNEL/prototypes/legacy-v1/kimia_os_complete.py`, `1.1_KERNEL/prototypes/legacy-v1/test_auth_routes.py`, `1.1_KERNEL/signaux.py`, `1.1_KERNEL/watchdog.py`, `1.2_NEURONES_AGENTS/README.md`, `1.2_NEURONES_AGENTS/base.py`, `1.2_NEURONES_AGENTS/neurone_app.py`, `1.2_NEURONES_AGENTS/neurone_cnk.py`, `1.2_NEURONES_AGENTS/neurone_cnk_api.py`, `1.2_NEURONES_AGENTS/neurone_cnk_enigma.py`, `1.2_NEURONES_AGENTS/neurone_cnk_flux.py`, `1.2_NEURONES_AGENTS/neurone_cnk_ia.py`, `1.2_NEURONES_AGENTS/neurone_cnk_protocol.py`, `1.2_NEURONES_AGENTS/neurone_cnk_securite.py`, `1.2_NEURONES_AGENTS/neurone_cnk_sync.py`, `1.2_NEURONES_AGENTS/neurone_communication.py`, `1.2_NEURONES_AGENTS/neurone_decision.py`, `1.2_NEURONES_AGENTS/neurone_flux.py`, `1.2_NEURONES_AGENTS/neurone_hks.py`, `1.2_NEURONES_AGENTS/neurone_hks_I.py`, `1.2_NEURONES_AGENTS/neurone_hks_II.py`, `1.2_NEURONES_AGENTS/neurone_hks_III.py`, `1.2_NEURONES_AGENTS/neurone_hks_core.py`, `1.2_NEURONES_AGENTS/neurone_ia.py`, `1.2_NEURONES_AGENTS/neurone_mem.py`, `1.2_NEURONES_AGENTS/neurone_securite.py`, `1.2_NEURONES_AGENTS/neurone_validation.py`, `1.2_NEURONES_AGENTS/registre.py`, `1.3_CERVEAU/README.md`, `1.3_CERVEAU/cerveau.py`, `1.3_CERVEAU/lobes/README.md`, `1.3_CERVEAU/lobes/central.py`, `1.3_CERVEAU/lobes/frontal.py`, `1.3_CERVEAU/lobes/limbique.py`, `1.3_CERVEAU/lobes/occipital.py`, `1.3_CERVEAU/lobes/parietal.py`, `1.3_CERVEAU/lobes/temporal.py`, `1.3_CERVEAU/prototypes/README.md`, `1.3_CERVEAU/prototypes/legacy-v1/KIMIA_Neural_System.jsx`, `1.3_CERVEAU/prototypes/legacy-v1/README.md`, `1.3_CERVEAU/sandra.py`, `1.3_CERVEAU/synapse.py`, `1.4_BUS/README.md`, `1.4_BUS/bus.py`, `1.4_BUS/protocole.py`, `1.4_BUS/queue.py`, `1.4_BUS/routage.py`, `1.4_BUS/segment_commande.py`, `1.4_BUS/segment_flux.py`, `1.4_BUS/segment_memoire.py`, `1.4_BUS/segment_securite.py`, `1.5_MEMOIRE/README.md`, `1.5_MEMOIRE/cache.py`, `1.5_MEMOIRE/court_terme.py`, `1.5_MEMOIRE/index.py`, `1.5_MEMOIRE/long_terme.py`, `1.5_MEMOIRE/vectorielle.py`, `1.6_SERVICES/README.md`, `1.6_SERVICES/service_config.py`, `1.6_SERVICES/service_fichiers.py`, `1.6_SERVICES/service_logs.py`, `1.6_SERVICES/service_reseau.py`, `1.6_SERVICES/service_utilisateurs.py`, `1.7_API_SYSTEME/README.md`, `1.7_API_SYSTEME/main.py`, `1.7_API_SYSTEME/prototypes/README.md`, `1.7_API_SYSTEME/prototypes/legacy-v1/README.md`, `1.7_API_SYSTEME/prototypes/legacy-v1/auth_secrets.py`, `1.7_API_SYSTEME/prototypes/legacy-v1/main.py`, `1.7_API_SYSTEME/prototypes/legacy-v1/test_auth_secrets.py`, `1.7_API_SYSTEME/routes.py`, `README.md`, `SYSTEM_SPEC.yaml`

**Livrables à produire :** exigences validées, contrat API/événement, schéma de données, règles métier, contrôles d'accès, tests, documentation d'exploitation et preuves de recette.

**État :** SPECIFICATION_ONLY / SCAFFOLD_ONLY tant que l'implémentation et sa validation ne sont pas prouvées.

## 02_SYSTEME_ADMINISTRATION

**Mission :** Administration : RH, stratégie, commerce, communication, juridique, produit, achats, opérations, finance, documentation et maintenance.

**Dossiers recensés :** 89

- `2.10_INFORMATIQUE_DOCUMENTATION/`
- `2.10_INFORMATIQUE_DOCUMENTATION/analyse_documentaire/`
- `2.10_INFORMATIQUE_DOCUMENTATION/gestion/`
- `2.10_INFORMATIQUE_DOCUMENTATION/organisation/`
- `2.10_INFORMATIQUE_DOCUMENTATION/recherche/`
- `2.10_INFORMATIQUE_DOCUMENTATION/responsable_documentation/`
- `2.11_INSPECTION_MAINTENANCE/`
- `2.11_INSPECTION_MAINTENANCE/controle_qualite/`
- `2.11_INSPECTION_MAINTENANCE/inspection/`
- `2.11_INSPECTION_MAINTENANCE/maintenance/`
- `2.1_RESSOURCES_HUMAINES/`
- `2.1_RESSOURCES_HUMAINES/administration_rh/`
- `2.1_RESSOURCES_HUMAINES/developpement_rh/`
- `2.1_RESSOURCES_HUMAINES/developpement_rh/animation/`
- `2.1_RESSOURCES_HUMAINES/developpement_rh/formation/`
- `2.1_RESSOURCES_HUMAINES/developpement_rh/gestion_carriere/`
- `2.1_RESSOURCES_HUMAINES/developpement_rh/mobilite/`
- `2.1_RESSOURCES_HUMAINES/direction_rh/`
- `2.1_RESSOURCES_HUMAINES/droit_social/`
- `2.1_RESSOURCES_HUMAINES/paie_remuneration/`
- `2.1_RESSOURCES_HUMAINES/paie_remuneration/compensations_benefices/`
- `2.1_RESSOURCES_HUMAINES/paie_remuneration/epargne_salariale/`
- `2.1_RESSOURCES_HUMAINES/paie_remuneration/mutuelle/`
- `2.1_RESSOURCES_HUMAINES/paie_remuneration/paie/`
- `2.1_RESSOURCES_HUMAINES/paie_remuneration/remuneration_poste/`
- `2.1_RESSOURCES_HUMAINES/recrutement/`
- `2.1_RESSOURCES_HUMAINES/secretariat/`
- `2.2_BUSINESS_STRATEGIE/`
- `2.2_BUSINESS_STRATEGIE/developpement_affaires/`
- `2.2_BUSINESS_STRATEGIE/etude_projet_business/`
- `2.2_BUSINESS_STRATEGIE/negociation/`
- `2.2_BUSINESS_STRATEGIE/projet_commercial/`
- `2.2_BUSINESS_STRATEGIE/projet_logistique/`
- `2.2_BUSINESS_STRATEGIE/representation_etranger/`
- `2.3_COMMERCIAL_INTERNATIONAL/`
- `2.3_COMMERCIAL_INTERNATIONAL/contrats_achats/`
- `2.3_COMMERCIAL_INTERNATIONAL/marketing_publicite/`
- `2.3_COMMERCIAL_INTERNATIONAL/pilotage_commerce/`
- `2.3_COMMERCIAL_INTERNATIONAL/trading_departement/`
- `2.3_COMMERCIAL_INTERNATIONAL/trading_interne/`
- `2.3_COMMERCIAL_INTERNATIONAL/vente_negociation/`
- `2.4_COMMUNICATION/`
- `2.4_COMMUNICATION/communication_evenementielle/`
- `2.4_COMMUNICATION/direction_communication/`
- `2.4_COMMUNICATION/edition_fabrication/`
- `2.4_COMMUNICATION/externe/`
- `2.4_COMMUNICATION/interne/`
- `2.4_COMMUNICATION/media_electronique/`
- `2.5_DROIT_ENTREPRISE/`
- `2.5_DROIT_ENTREPRISE/contrats/`
- `2.5_DROIT_ENTREPRISE/droit_affaires/`
- `2.5_DROIT_ENTREPRISE/droit_specialise/`
- `2.5_DROIT_ENTREPRISE/justice_generale/`
- `2.6_GESTION_PRODUIT/`
- `2.6_GESTION_PRODUIT/centre_profit/`
- `2.6_GESTION_PRODUIT/changement_mission/`
- `2.6_GESTION_PRODUIT/coordination_business/`
- `2.6_GESTION_PRODUIT/gestion_associations/`
- `2.6_GESTION_PRODUIT/gestion_participations/`
- `2.7_COMMERCIAL_ACHATS/`
- `2.7_COMMERCIAL_ACHATS/achats/`
- `2.7_COMMERCIAL_ACHATS/achats/approvisionnement/`
- `2.7_COMMERCIAL_ACHATS/achats/commandes/`
- `2.7_COMMERCIAL_ACHATS/achats/fournisseurs/`
- `2.7_COMMERCIAL_ACHATS/achats/negociation/`
- `2.7_COMMERCIAL_ACHATS/administration_ventes/`
- `2.7_COMMERCIAL_ACHATS/direction_commerciale/`
- `2.7_COMMERCIAL_ACHATS/marketing/`
- `2.8_OPERATION_EXPLOITATION/`
- `2.8_OPERATION_EXPLOITATION/exploitation_amont/`
- `2.8_OPERATION_EXPLOITATION/exploitation_kimia/`
- `2.8_OPERATION_EXPLOITATION/laboratoire_controle_qualite/`
- `2.8_OPERATION_EXPLOITATION/logistique/`
- `2.8_OPERATION_EXPLOITATION/optimisation_flux/`
- `2.8_OPERATION_EXPLOITATION/procedes/`
- `2.8_OPERATION_EXPLOITATION/recherche_developpement/`
- `2.9_FINANCE/`
- `2.9_FINANCE/analyse_financiere/`
- `2.9_FINANCE/audit_controle_interne/`
- `2.9_FINANCE/back_office_financier/`
- `2.9_FINANCE/communication_financiere/`
- `2.9_FINANCE/comptabilite/`
- `2.9_FINANCE/controle_gestion/`
- `2.9_FINANCE/credit/`
- `2.9_FINANCE/fiscalite/`
- `2.9_FINANCE/gestion_financiere/`
- `2.9_FINANCE/responsabilite_financiere/`
- `2.9_FINANCE/systeme_information_financiere/`
- `2.9_FINANCE/tresorerie/`

**Fichiers déjà présents (hors marqueurs) :** `2.10_INFORMATIQUE_DOCUMENTATION/README.md`, `2.10_INFORMATIQUE_DOCUMENTATION/analyse_documentation.py`, `2.10_INFORMATIQUE_DOCUMENTATION/gestion_documentaire.py`, `2.10_INFORMATIQUE_DOCUMENTATION/organisation_documentaire.py`, `2.10_INFORMATIQUE_DOCUMENTATION/recherche_documentation.py`, `2.10_INFORMATIQUE_DOCUMENTATION/responsable_documentation.py`, `2.11_INSPECTION_MAINTENANCE/README.md`, `2.11_INSPECTION_MAINTENANCE/controle_qualite.py`, `2.11_INSPECTION_MAINTENANCE/inspection.py`, `2.11_INSPECTION_MAINTENANCE/maintenance.py`, `2.1_RESSOURCES_HUMAINES/README.md`, `2.1_RESSOURCES_HUMAINES/administration_rh/README.md`, `2.1_RESSOURCES_HUMAINES/administration_rh/administration_rh.py`, `2.1_RESSOURCES_HUMAINES/administration_rh/assistance_admin_rh.py`, `2.1_RESSOURCES_HUMAINES/administration_rh/gestion_admin_rh.py`, `2.1_RESSOURCES_HUMAINES/administration_rh/metiers_emplois.py`, `2.1_RESSOURCES_HUMAINES/administration_rh/reporting_effectifs.py`, `2.1_RESSOURCES_HUMAINES/administration_rh/sirh.py`, `2.1_RESSOURCES_HUMAINES/developpement_rh/README.md`, `2.1_RESSOURCES_HUMAINES/developpement_rh/animation.py`, `2.1_RESSOURCES_HUMAINES/developpement_rh/etude_developpement.py`, `2.1_RESSOURCES_HUMAINES/developpement_rh/formation.py`, `2.1_RESSOURCES_HUMAINES/developpement_rh/gestion_carriere.py`, `2.1_RESSOURCES_HUMAINES/developpement_rh/mobilite.py`, `2.1_RESSOURCES_HUMAINES/direction_rh/README.md`, `2.1_RESSOURCES_HUMAINES/direction_rh/directeur_rh.py`, `2.1_RESSOURCES_HUMAINES/direction_rh/enseignement_general.py`, `2.1_RESSOURCES_HUMAINES/direction_rh/responsabilite_generale.py`, `2.1_RESSOURCES_HUMAINES/direction_rh/responsabilite_multiple.py`, `2.1_RESSOURCES_HUMAINES/droit_social/README.md`, `2.1_RESSOURCES_HUMAINES/droit_social/droit_travail.py`, `2.1_RESSOURCES_HUMAINES/droit_social/droits_social.py`, `2.1_RESSOURCES_HUMAINES/droit_social/relations_sociales.py`, `2.1_RESSOURCES_HUMAINES/droit_social/representant_personnel.py`, `2.1_RESSOURCES_HUMAINES/paie_remuneration/README.md`, `2.1_RESSOURCES_HUMAINES/paie_remuneration/compensations_benefices.py`, `2.1_RESSOURCES_HUMAINES/paie_remuneration/epargne_salariale.py`, `2.1_RESSOURCES_HUMAINES/paie_remuneration/mutuelle.py`, `2.1_RESSOURCES_HUMAINES/paie_remuneration/paie.py`, `2.1_RESSOURCES_HUMAINES/paie_remuneration/remuneration_poste.py`, `2.1_RESSOURCES_HUMAINES/recrutement/README.md`, `2.1_RESSOURCES_HUMAINES/recrutement/delegues_regionaux.py`, `2.1_RESSOURCES_HUMAINES/recrutement/integration_locale.py`, `2.1_RESSOURCES_HUMAINES/recrutement/recrutement.py`, `2.1_RESSOURCES_HUMAINES/recrutement/relation_communaute.py`, `2.1_RESSOURCES_HUMAINES/secretariat/README.md`, `2.1_RESSOURCES_HUMAINES/secretariat/assistance_administrative.py`, `2.1_RESSOURCES_HUMAINES/secretariat/assistance_culturelle.py`, `2.1_RESSOURCES_HUMAINES/secretariat/assistance_sociale.py`, `2.1_RESSOURCES_HUMAINES/secretariat/secretaire_direction.py`, `2.2_BUSINESS_STRATEGIE/README.md`, `2.2_BUSINESS_STRATEGIE/developpement_affaires.py`, `2.2_BUSINESS_STRATEGIE/etude_projet_business.py`, `2.2_BUSINESS_STRATEGIE/negociation.py`, `2.2_BUSINESS_STRATEGIE/projet_commercial.py`, `2.2_BUSINESS_STRATEGIE/projet_logistique.py`, `2.2_BUSINESS_STRATEGIE/representation_etranger.py`, `2.3_COMMERCIAL_INTERNATIONAL/README.md`, `2.3_COMMERCIAL_INTERNATIONAL/contrats_achats.py`, `2.3_COMMERCIAL_INTERNATIONAL/marketing_publicite.py`, `2.3_COMMERCIAL_INTERNATIONAL/pilotage_commerce.py`, `2.3_COMMERCIAL_INTERNATIONAL/trading_departement.py`, `2.3_COMMERCIAL_INTERNATIONAL/trading_interne.py`, `2.3_COMMERCIAL_INTERNATIONAL/vente_negociation.py`, `2.4_COMMUNICATION/README.md`, `2.4_COMMUNICATION/communication_evenementielle.py`, `2.4_COMMUNICATION/communication_externe.py`, `2.4_COMMUNICATION/communication_interne.py`, `2.4_COMMUNICATION/direction_communication.py`, `2.4_COMMUNICATION/edition_fabrication.py`, `2.4_COMMUNICATION/media_electronique.py`, `2.5_DROIT_ENTREPRISE/README.md`, `2.5_DROIT_ENTREPRISE/contrats.py`, `2.5_DROIT_ENTREPRISE/droit_affaires.py`, `2.5_DROIT_ENTREPRISE/droit_specialise.py`, `2.5_DROIT_ENTREPRISE/justice_generale.py`, `2.6_GESTION_PRODUIT/README.md`, `2.6_GESTION_PRODUIT/centre_profit.py`, `2.6_GESTION_PRODUIT/changement_mission.py`, `2.6_GESTION_PRODUIT/coordination_business.py`, `2.6_GESTION_PRODUIT/gestion_associations.py`, `2.6_GESTION_PRODUIT/gestion_participations.py`, `2.7_COMMERCIAL_ACHATS/README.md`, `2.7_COMMERCIAL_ACHATS/achats/README.md`, `2.7_COMMERCIAL_ACHATS/achats/achat.py`, `2.7_COMMERCIAL_ACHATS/achats/achat_centre_prestataire.py`, `2.7_COMMERCIAL_ACHATS/achats/achat_marketing.py`, `2.7_COMMERCIAL_ACHATS/achats/achat_principal.py`, `2.7_COMMERCIAL_ACHATS/achats/achat_services_generaux.py`, `2.7_COMMERCIAL_ACHATS/achats/achat_technique.py`, `2.7_COMMERCIAL_ACHATS/achats/achat_technologique.py`, `2.7_COMMERCIAL_ACHATS/achats/achat_transport.py`, `2.7_COMMERCIAL_ACHATS/achats/gestion_achat.py`, `2.7_COMMERCIAL_ACHATS/achats/methodes_achat.py`, `2.7_COMMERCIAL_ACHATS/administration_ventes/README.md`, `2.7_COMMERCIAL_ACHATS/administration_ventes/administration_ventes.py`, `2.7_COMMERCIAL_ACHATS/administration_ventes/analyse_bureautique.py`, `2.7_COMMERCIAL_ACHATS/administration_ventes/assistant_commercial.py`, `2.7_COMMERCIAL_ACHATS/administration_ventes/assistant_gestion.py`, `2.7_COMMERCIAL_ACHATS/direction_commerciale/README.md`, `2.7_COMMERCIAL_ACHATS/direction_commerciale/appui_technique_vente.py`, `2.7_COMMERCIAL_ACHATS/direction_commerciale/assistance_commerciale.py`, `2.7_COMMERCIAL_ACHATS/direction_commerciale/charge_mission.py`, `2.7_COMMERCIAL_ACHATS/direction_commerciale/responsabilite_generale.py`, `2.7_COMMERCIAL_ACHATS/marketing/README.md`, `2.7_COMMERCIAL_ACHATS/marketing/etude_marketing.py`, `2.7_COMMERCIAL_ACHATS/marketing/marketing_operationnel.py`, `2.7_COMMERCIAL_ACHATS/marketing/marketing_publicite.py`, `2.7_COMMERCIAL_ACHATS/marketing/marketing_relationnel.py`, `2.7_COMMERCIAL_ACHATS/marketing/marketing_technique.py`, `2.8_OPERATION_EXPLOITATION/README.md`, `2.8_OPERATION_EXPLOITATION/exploitation_amont.py`, `2.8_OPERATION_EXPLOITATION/exploitation_kimia.py`, `2.8_OPERATION_EXPLOITATION/laboratoire_controle_qualite.py`, `2.8_OPERATION_EXPLOITATION/logistique.py`, `2.8_OPERATION_EXPLOITATION/moyens_generaux.py`, `2.8_OPERATION_EXPLOITATION/optimisation_flux.py`, `2.8_OPERATION_EXPLOITATION/procedes.py`, `2.8_OPERATION_EXPLOITATION/projet.py`, `2.8_OPERATION_EXPLOITATION/recherche_developpement.py`, `2.8_OPERATION_EXPLOITATION/responsabilite_exploitation.py`, `2.8_OPERATION_EXPLOITATION/responsabilite_logistique.py`, `2.8_OPERATION_EXPLOITATION/responsabilite_operation.py`, `2.8_OPERATION_EXPLOITATION/service_interne.py`, `2.8_OPERATION_EXPLOITATION/technologie_specialiste.py`, `2.9_FINANCE/README.md`, `2.9_FINANCE/analyse_financiere.py`, `2.9_FINANCE/audit_controle_interne.py`, `2.9_FINANCE/back_office_financier.py`, `2.9_FINANCE/communication_financiere.py`, `2.9_FINANCE/comptabilite.py`, `2.9_FINANCE/controle_gestion.py`, `2.9_FINANCE/credit.py`, `2.9_FINANCE/fiscalite.py`, `2.9_FINANCE/gestion_financiere.py`, `2.9_FINANCE/responsabilite_financiere.py`, `2.9_FINANCE/systeme_information_financiere.py`, `2.9_FINANCE/tresorerie.py`, `README.md`, `SYSTEM_SPEC.yaml`

**Livrables à produire :** exigences validées, contrat API/événement, schéma de données, règles métier, contrôles d'accès, tests, documentation d'exploitation et preuves de recette.

**État :** SPECIFICATION_ONLY / SCAFFOLD_ONLY tant que l'implémentation et sa validation ne sont pas prouvées.

## 03_BUSINESS_REVENUS

**Mission :** Business et revenus : Mobile Money, cartes, crypto, banque digitale et monétisation. Les opérations financières doivent passer par MP01.

**Dossiers recensés :** 28

- `3.1_MOBILE_MONEY/`
- `3.1_MOBILE_MONEY/airtel_money/`
- `3.1_MOBILE_MONEY/moov_money/`
- `3.1_MOBILE_MONEY/mpesa/`
- `3.1_MOBILE_MONEY/mtn_momo/`
- `3.1_MOBILE_MONEY/orange_money/`
- `3.1_MOBILE_MONEY/wave/`
- `3.2_CARTES_BANCAIRES/`
- `3.2_CARTES_BANCAIRES/carte_virtuelle/`
- `3.2_CARTES_BANCAIRES/mastercard/`
- `3.2_CARTES_BANCAIRES/visa/`
- `3.3_CRYPTO/`
- `3.3_CRYPTO/bitcoin/`
- `3.3_CRYPTO/brvm/`
- `3.3_CRYPTO/ethereum/`
- `3.3_CRYPTO/usdt/`
- `3.4_BANQUE_DIGITALE/`
- `3.4_BANQUE_DIGITALE/comptes/`
- `3.4_BANQUE_DIGITALE/epargne/`
- `3.4_BANQUE_DIGITALE/prets/`
- `3.4_BANQUE_DIGITALE/virements/`
- `3.5_MONETISATION/`
- `3.5_MONETISATION/abonnements/`
- `3.5_MONETISATION/commissions/`
- `3.5_MONETISATION/frais_transaction/`
- `3.5_MONETISATION/interets/`
- `3.5_MONETISATION/licences_api/`
- `3.5_MONETISATION/publicites/`

**Fichiers déjà présents (hors marqueurs) :** `3.1_MOBILE_MONEY/README.md`, `3.1_MOBILE_MONEY/airtel_money.py`, `3.1_MOBILE_MONEY/moov_money.py`, `3.1_MOBILE_MONEY/mpesa.py`, `3.1_MOBILE_MONEY/mtn_momo.py`, `3.1_MOBILE_MONEY/orange_money.py`, `3.1_MOBILE_MONEY/wave.py`, `3.2_CARTES_BANCAIRES/README.md`, `3.2_CARTES_BANCAIRES/carte_virtuelle.py`, `3.2_CARTES_BANCAIRES/mastercard.py`, `3.2_CARTES_BANCAIRES/visa.py`, `3.3_CRYPTO/README.md`, `3.3_CRYPTO/bitcoin.py`, `3.3_CRYPTO/brvm.py`, `3.3_CRYPTO/ethereum.py`, `3.3_CRYPTO/usdt.py`, `3.4_BANQUE_DIGITALE/README.md`, `3.4_BANQUE_DIGITALE/comptes.py`, `3.4_BANQUE_DIGITALE/epargne.py`, `3.4_BANQUE_DIGITALE/prets.py`, `3.4_BANQUE_DIGITALE/virements.py`, `3.5_MONETISATION/README.md`, `3.5_MONETISATION/abonnements.py`, `3.5_MONETISATION/commissions.py`, `3.5_MONETISATION/frais_transaction.py`, `3.5_MONETISATION/interets.py`, `3.5_MONETISATION/licences_api.py`, `3.5_MONETISATION/publicites.py`, `README.md`, `SYSTEM_SPEC.yaml`

**Livrables à produire :** exigences validées, contrat API/événement, schéma de données, règles métier, contrôles d'accès, tests, documentation d'exploitation et preuves de recette.

**État :** SPECIFICATION_ONLY / SCAFFOLD_ONLY tant que l'implémentation et sa validation ne sont pas prouvées.

## 04_APPLICATIONS

**Mission :** Applications : clients mobiles, applications web et clients desktop.

**Dossiers recensés :** 205

- `4.1_MOBILE/`
- `4.1_MOBILE/axia_credit/`
- `4.1_MOBILE/axia_credit/src/`
- `4.1_MOBILE/axia_credit/src/api/`
- `4.1_MOBILE/axia_credit/src/assets/`
- `4.1_MOBILE/axia_credit/src/components/`
- `4.1_MOBILE/axia_credit/src/config/`
- `4.1_MOBILE/axia_credit/src/constants/`
- `4.1_MOBILE/axia_credit/src/hooks/`
- `4.1_MOBILE/axia_credit/src/i18n/`
- `4.1_MOBILE/axia_credit/src/navigation/`
- `4.1_MOBILE/axia_credit/src/screens/`
- `4.1_MOBILE/axia_credit/src/services/`
- `4.1_MOBILE/axia_credit/src/store/`
- `4.1_MOBILE/axia_credit/src/theme/`
- `4.1_MOBILE/axia_credit/src/types/`
- `4.1_MOBILE/axia_credit/src/utils/`
- `4.1_MOBILE/axia_delivery/`
- `4.1_MOBILE/axia_delivery/src/`
- `4.1_MOBILE/axia_delivery/src/api/`
- `4.1_MOBILE/axia_delivery/src/assets/`
- `4.1_MOBILE/axia_delivery/src/components/`
- `4.1_MOBILE/axia_delivery/src/config/`
- `4.1_MOBILE/axia_delivery/src/constants/`
- `4.1_MOBILE/axia_delivery/src/hooks/`
- `4.1_MOBILE/axia_delivery/src/i18n/`
- `4.1_MOBILE/axia_delivery/src/navigation/`
- `4.1_MOBILE/axia_delivery/src/screens/`
- `4.1_MOBILE/axia_delivery/src/services/`
- `4.1_MOBILE/axia_delivery/src/store/`
- `4.1_MOBILE/axia_delivery/src/theme/`
- `4.1_MOBILE/axia_delivery/src/types/`
- `4.1_MOBILE/axia_delivery/src/utils/`
- `4.1_MOBILE/axia_ecommerce/`
- `4.1_MOBILE/axia_ecommerce/src/`
- `4.1_MOBILE/axia_ecommerce/src/api/`
- `4.1_MOBILE/axia_ecommerce/src/assets/`
- `4.1_MOBILE/axia_ecommerce/src/components/`
- `4.1_MOBILE/axia_ecommerce/src/config/`
- `4.1_MOBILE/axia_ecommerce/src/constants/`
- `4.1_MOBILE/axia_ecommerce/src/hooks/`
- `4.1_MOBILE/axia_ecommerce/src/i18n/`
- `4.1_MOBILE/axia_ecommerce/src/navigation/`
- `4.1_MOBILE/axia_ecommerce/src/screens/`
- `4.1_MOBILE/axia_ecommerce/src/services/`
- `4.1_MOBILE/axia_ecommerce/src/store/`
- `4.1_MOBILE/axia_ecommerce/src/theme/`
- `4.1_MOBILE/axia_ecommerce/src/types/`
- `4.1_MOBILE/axia_ecommerce/src/utils/`
- `4.1_MOBILE/axia_kyc/`
- `4.1_MOBILE/axia_kyc/src/`
- `4.1_MOBILE/axia_kyc/src/api/`
- `4.1_MOBILE/axia_kyc/src/assets/`
- `4.1_MOBILE/axia_kyc/src/components/`
- `4.1_MOBILE/axia_kyc/src/config/`
- `4.1_MOBILE/axia_kyc/src/constants/`
- `4.1_MOBILE/axia_kyc/src/hooks/`
- `4.1_MOBILE/axia_kyc/src/i18n/`
- `4.1_MOBILE/axia_kyc/src/navigation/`
- `4.1_MOBILE/axia_kyc/src/screens/`
- `4.1_MOBILE/axia_kyc/src/services/`
- `4.1_MOBILE/axia_kyc/src/store/`
- `4.1_MOBILE/axia_kyc/src/theme/`
- `4.1_MOBILE/axia_kyc/src/types/`
- `4.1_MOBILE/axia_kyc/src/utils/`
- `4.1_MOBILE/axia_social/`
- `4.1_MOBILE/axia_social/src/`
- `4.1_MOBILE/axia_social/src/api/`
- `4.1_MOBILE/axia_social/src/assets/`
- `4.1_MOBILE/axia_social/src/components/`
- `4.1_MOBILE/axia_social/src/config/`
- `4.1_MOBILE/axia_social/src/constants/`
- `4.1_MOBILE/axia_social/src/hooks/`
- `4.1_MOBILE/axia_social/src/i18n/`
- `4.1_MOBILE/axia_social/src/navigation/`
- `4.1_MOBILE/axia_social/src/screens/`
- `4.1_MOBILE/axia_social/src/services/`
- `4.1_MOBILE/axia_social/src/store/`
- `4.1_MOBILE/axia_social/src/theme/`
- `4.1_MOBILE/axia_social/src/types/`
- `4.1_MOBILE/axia_social/src/utils/`
- `4.1_MOBILE/axia_trading/`
- `4.1_MOBILE/axia_trading/src/`
- `4.1_MOBILE/axia_trading/src/api/`
- `4.1_MOBILE/axia_trading/src/assets/`
- `4.1_MOBILE/axia_trading/src/components/`
- `4.1_MOBILE/axia_trading/src/config/`
- `4.1_MOBILE/axia_trading/src/constants/`
- `4.1_MOBILE/axia_trading/src/hooks/`
- `4.1_MOBILE/axia_trading/src/i18n/`
- `4.1_MOBILE/axia_trading/src/navigation/`
- `4.1_MOBILE/axia_trading/src/screens/`
- `4.1_MOBILE/axia_trading/src/services/`
- `4.1_MOBILE/axia_trading/src/store/`
- `4.1_MOBILE/axia_trading/src/theme/`
- `4.1_MOBILE/axia_trading/src/types/`
- `4.1_MOBILE/axia_trading/src/utils/`
- `4.1_MOBILE/axia_wallet/`
- `4.1_MOBILE/axia_wallet/android/`
- `4.1_MOBILE/axia_wallet/android/app/`
- `4.1_MOBILE/axia_wallet/android/app/src/`
- `4.1_MOBILE/axia_wallet/android/app/src/main/`
- `4.1_MOBILE/axia_wallet/android/app/src/main/java/`
- `4.1_MOBILE/axia_wallet/android/app/src/main/java/com/`
- `4.1_MOBILE/axia_wallet/android/app/src/main/java/com/axia/`
- `4.1_MOBILE/axia_wallet/android/app/src/main/java/com/axia/imperium/`
- `4.1_MOBILE/axia_wallet/android/app/src/main/java/com/axia/imperium/kimia/`
- `4.1_MOBILE/axia_wallet/android/app/src/main/res/`
- `4.1_MOBILE/axia_wallet/android/app/src/main/res/anim/`
- `4.1_MOBILE/axia_wallet/android/app/src/main/res/drawable/`
- `4.1_MOBILE/axia_wallet/android/app/src/main/res/values/`
- `4.1_MOBILE/axia_wallet/android/app/src/main/res/xml/`
- `4.1_MOBILE/axia_wallet/ios/`
- `4.1_MOBILE/axia_wallet/src/`
- `4.1_MOBILE/axia_wallet/src/api/`
- `4.1_MOBILE/axia_wallet/src/assets/`
- `4.1_MOBILE/axia_wallet/src/components/`
- `4.1_MOBILE/axia_wallet/src/config/`
- `4.1_MOBILE/axia_wallet/src/constants/`
- `4.1_MOBILE/axia_wallet/src/hooks/`
- `4.1_MOBILE/axia_wallet/src/i18n/`
- `4.1_MOBILE/axia_wallet/src/navigation/`
- `4.1_MOBILE/axia_wallet/src/screens/`
- `4.1_MOBILE/axia_wallet/src/screens/legacy/`
- `4.1_MOBILE/axia_wallet/src/services/`
- `4.1_MOBILE/axia_wallet/src/store/`
- `4.1_MOBILE/axia_wallet/src/theme/`
- `4.1_MOBILE/axia_wallet/src/types/`
- `4.1_MOBILE/axia_wallet/src/utils/`
- `4.2_WEB_APPS/`
- `4.2_WEB_APPS/admin_dashboard/`
- `4.2_WEB_APPS/admin_dashboard/src/`
- `4.2_WEB_APPS/admin_dashboard/src/assets/`
- `4.2_WEB_APPS/admin_dashboard/src/components/`
- `4.2_WEB_APPS/admin_dashboard/src/hooks/`
- `4.2_WEB_APPS/admin_dashboard/src/layouts/`
- `4.2_WEB_APPS/admin_dashboard/src/pages/`
- `4.2_WEB_APPS/admin_dashboard/src/services/`
- `4.2_WEB_APPS/admin_dashboard/src/store/`
- `4.2_WEB_APPS/admin_dashboard/src/styles/`
- `4.2_WEB_APPS/admin_dashboard/src/types/`
- `4.2_WEB_APPS/admin_dashboard/src/utils/`
- `4.2_WEB_APPS/analytics_web/`
- `4.2_WEB_APPS/analytics_web/src/`
- `4.2_WEB_APPS/analytics_web/src/assets/`
- `4.2_WEB_APPS/analytics_web/src/components/`
- `4.2_WEB_APPS/analytics_web/src/hooks/`
- `4.2_WEB_APPS/analytics_web/src/layouts/`
- `4.2_WEB_APPS/analytics_web/src/pages/`
- `4.2_WEB_APPS/analytics_web/src/services/`
- `4.2_WEB_APPS/analytics_web/src/store/`
- `4.2_WEB_APPS/analytics_web/src/styles/`
- `4.2_WEB_APPS/analytics_web/src/types/`
- `4.2_WEB_APPS/analytics_web/src/utils/`
- `4.2_WEB_APPS/crm_web/`
- `4.2_WEB_APPS/crm_web/src/`
- `4.2_WEB_APPS/crm_web/src/assets/`
- `4.2_WEB_APPS/crm_web/src/components/`
- `4.2_WEB_APPS/crm_web/src/hooks/`
- `4.2_WEB_APPS/crm_web/src/layouts/`
- `4.2_WEB_APPS/crm_web/src/pages/`
- `4.2_WEB_APPS/crm_web/src/services/`
- `4.2_WEB_APPS/crm_web/src/store/`
- `4.2_WEB_APPS/crm_web/src/styles/`
- `4.2_WEB_APPS/crm_web/src/types/`
- `4.2_WEB_APPS/crm_web/src/utils/`
- `4.2_WEB_APPS/erp_web/`
- `4.2_WEB_APPS/erp_web/src/`
- `4.2_WEB_APPS/erp_web/src/assets/`
- `4.2_WEB_APPS/erp_web/src/components/`
- `4.2_WEB_APPS/erp_web/src/hooks/`
- `4.2_WEB_APPS/erp_web/src/layouts/`
- `4.2_WEB_APPS/erp_web/src/pages/`
- `4.2_WEB_APPS/erp_web/src/services/`
- `4.2_WEB_APPS/erp_web/src/store/`
- `4.2_WEB_APPS/erp_web/src/styles/`
- `4.2_WEB_APPS/erp_web/src/types/`
- `4.2_WEB_APPS/erp_web/src/utils/`
- `4.2_WEB_APPS/support_web/`
- `4.2_WEB_APPS/support_web/src/`
- `4.2_WEB_APPS/support_web/src/assets/`
- `4.2_WEB_APPS/support_web/src/components/`
- `4.2_WEB_APPS/support_web/src/hooks/`
- `4.2_WEB_APPS/support_web/src/layouts/`
- `4.2_WEB_APPS/support_web/src/pages/`
- `4.2_WEB_APPS/support_web/src/services/`
- `4.2_WEB_APPS/support_web/src/store/`
- `4.2_WEB_APPS/support_web/src/styles/`
- `4.2_WEB_APPS/support_web/src/types/`
- `4.2_WEB_APPS/support_web/src/utils/`
- `4.3_DESKTOP/`
- `4.3_DESKTOP/axia_admin_desktop/`
- `4.3_DESKTOP/axia_admin_desktop/src/`
- `4.3_DESKTOP/axia_admin_desktop/src/ipc/`
- `4.3_DESKTOP/axia_admin_desktop/src/main/`
- `4.3_DESKTOP/axia_admin_desktop/src/preload/`
- `4.3_DESKTOP/axia_admin_desktop/src/renderer/`
- `4.3_DESKTOP/axia_admin_desktop/src/updater/`
- `4.3_DESKTOP/axia_desktop/`
- `4.3_DESKTOP/axia_desktop/src/`
- `4.3_DESKTOP/axia_desktop/src/ipc/`
- `4.3_DESKTOP/axia_desktop/src/main/`
- `4.3_DESKTOP/axia_desktop/src/preload/`
- `4.3_DESKTOP/axia_desktop/src/renderer/`
- `4.3_DESKTOP/axia_desktop/src/updater/`

**Fichiers déjà présents (hors marqueurs) :** `4.1_MOBILE/README.md`, `4.1_MOBILE/axia_credit/App.tsx`, `4.1_MOBILE/axia_credit/README.md`, `4.1_MOBILE/axia_credit/package.json`, `4.1_MOBILE/axia_delivery/App.tsx`, `4.1_MOBILE/axia_delivery/README.md`, `4.1_MOBILE/axia_delivery/package.json`, `4.1_MOBILE/axia_ecommerce/App.tsx`, `4.1_MOBILE/axia_ecommerce/README.md`, `4.1_MOBILE/axia_ecommerce/package.json`, `4.1_MOBILE/axia_kyc/App.tsx`, `4.1_MOBILE/axia_kyc/README.md`, `4.1_MOBILE/axia_kyc/package.json`, `4.1_MOBILE/axia_social/App.tsx`, `4.1_MOBILE/axia_social/README.md`, `4.1_MOBILE/axia_social/package.json`, `4.1_MOBILE/axia_trading/App.tsx`, `4.1_MOBILE/axia_trading/README.md`, `4.1_MOBILE/axia_trading/package.json`, `4.1_MOBILE/axia_wallet/App.tsx`, `4.1_MOBILE/axia_wallet/README.md`, `4.1_MOBILE/axia_wallet/android/README.md`, `4.1_MOBILE/axia_wallet/android/app/README.md`, `4.1_MOBILE/axia_wallet/android/app/src/README.md`, `4.1_MOBILE/axia_wallet/android/app/src/main/AndroidManifest.xml`, `4.1_MOBILE/axia_wallet/android/app/src/main/README.md`, `4.1_MOBILE/axia_wallet/android/app/src/main/java/README.md`, `4.1_MOBILE/axia_wallet/android/app/src/main/java/com/README.md`, `4.1_MOBILE/axia_wallet/android/app/src/main/java/com/axia/README.md`, `4.1_MOBILE/axia_wallet/android/app/src/main/java/com/axia/imperium/README.md`, `4.1_MOBILE/axia_wallet/android/app/src/main/java/com/axia/imperium/kimia/MainActivity.java`, `4.1_MOBILE/axia_wallet/android/app/src/main/java/com/axia/imperium/kimia/MainApplication.java`, `4.1_MOBILE/axia_wallet/android/app/src/main/java/com/axia/imperium/kimia/README.md`, `4.1_MOBILE/axia_wallet/android/app/src/main/res/README.md`, `4.1_MOBILE/axia_wallet/android/app/src/main/res/anim/README.md`, `4.1_MOBILE/axia_wallet/android/app/src/main/res/anim/fade_in.xml`, `4.1_MOBILE/axia_wallet/android/app/src/main/res/anim/slide_in_right.xml`, `4.1_MOBILE/axia_wallet/android/app/src/main/res/anim/slide_out_left.xml`, `4.1_MOBILE/axia_wallet/android/app/src/main/res/drawable/README.md`, `4.1_MOBILE/axia_wallet/android/app/src/main/res/drawable/background_main.xml`, `4.1_MOBILE/axia_wallet/android/app/src/main/res/drawable/splash.xml`, `4.1_MOBILE/axia_wallet/android/app/src/main/res/values/README.md`, `4.1_MOBILE/axia_wallet/android/app/src/main/res/values/colors.xml`, `4.1_MOBILE/axia_wallet/android/app/src/main/res/values/strings.xml`, `4.1_MOBILE/axia_wallet/android/app/src/main/res/values/styles.xml`, `4.1_MOBILE/axia_wallet/android/app/src/main/res/xml/README.md`, `4.1_MOBILE/axia_wallet/android/app/src/main/res/xml/network_security_config.xml`, `4.1_MOBILE/axia_wallet/ios/README.md`, `4.1_MOBILE/axia_wallet/package.json`, `4.1_MOBILE/axia_wallet/src/README.md`, `4.1_MOBILE/axia_wallet/src/api/README.md`, `4.1_MOBILE/axia_wallet/src/components/README.md`, `4.1_MOBILE/axia_wallet/src/hooks/README.md`, `4.1_MOBILE/axia_wallet/src/i18n/README.md`, `4.1_MOBILE/axia_wallet/src/screens/README.md`, `4.1_MOBILE/axia_wallet/src/screens/legacy/MobileMoneyScreen.tsx`, `4.1_MOBILE/axia_wallet/src/screens/legacy/README.md`, `4.1_MOBILE/axia_wallet/src/screens/legacy/WalletScreen.tsx`, `4.1_MOBILE/axia_wallet/src/store/README.md`, `4.1_MOBILE/axia_wallet/src/theme/README.md`, `4.1_MOBILE/axia_wallet/tsconfig.json`, `4.2_WEB_APPS/README.md`, `4.2_WEB_APPS/admin_dashboard/README.md`, `4.2_WEB_APPS/analytics_web/README.md`, `4.2_WEB_APPS/crm_web/README.md`, `4.2_WEB_APPS/erp_web/README.md`, `4.2_WEB_APPS/support_web/README.md`, `4.3_DESKTOP/README.md`, `4.3_DESKTOP/axia_admin_desktop/README.md`, `4.3_DESKTOP/axia_desktop/README.md`, `README.md`, `SYSTEM_SPEC.yaml`

**Livrables à produire :** exigences validées, contrat API/événement, schéma de données, règles métier, contrôles d'accès, tests, documentation d'exploitation et preuves de recette.

**État :** SPECIFICATION_ONLY / SCAFFOLD_ONLY tant que l'implémentation et sa validation ne sont pas prouvées.

## 05_SITES_INTERNET

**Mission :** Sites Internet : vitrine, B2B, marketplace, blog, documentation, landing pages et e-commerce.

**Dossiers recensés :** 157

- `5.1_SITE_VITRINE/`
- `5.1_SITE_VITRINE/api/`
- `5.1_SITE_VITRINE/pages/`
- `5.1_SITE_VITRINE/prototypes/`
- `5.1_SITE_VITRINE/prototypes/legacy-axia-app/`
- `5.1_SITE_VITRINE/public/`
- `5.1_SITE_VITRINE/src/`
- `5.1_SITE_VITRINE/tests/`
- `5.2_PORTAIL_B2B/`
- `5.2_PORTAIL_B2B/api/`
- `5.2_PORTAIL_B2B/public/`
- `5.2_PORTAIL_B2B/src/`
- `5.2_PORTAIL_B2B/tests/`
- `5.3_MARKETPLACE/`
- `5.3_MARKETPLACE/api/`
- `5.3_MARKETPLACE/public/`
- `5.3_MARKETPLACE/src/`
- `5.3_MARKETPLACE/tests/`
- `5.4_BLOG/`
- `5.4_BLOG/api/`
- `5.4_BLOG/public/`
- `5.4_BLOG/src/`
- `5.4_BLOG/tests/`
- `5.5_DOCUMENTATION/`
- `5.5_DOCUMENTATION/api/`
- `5.5_DOCUMENTATION/public/`
- `5.5_DOCUMENTATION/src/`
- `5.5_DOCUMENTATION/tests/`
- `5.6_LANDING_PAGES/`
- `5.6_LANDING_PAGES/api/`
- `5.6_LANDING_PAGES/public/`
- `5.6_LANDING_PAGES/src/`
- `5.6_LANDING_PAGES/tests/`
- `5.7_ECOMMERCE/`
- `5.7_ECOMMERCE/api/`
- `5.7_ECOMMERCE/public/`
- `5.7_ECOMMERCE/src/`
- `5.7_ECOMMERCE/tests/`
- `blog/`
- `blog/api/`
- `blog/public/`
- `blog/src/`
- `blog/src/analytics/`
- `blog/src/assets/`
- `blog/src/components/`
- `blog/src/hooks/`
- `blog/src/layouts/`
- `blog/src/pages/`
- `blog/src/seo/`
- `blog/src/services/`
- `blog/src/store/`
- `blog/src/styles/`
- `blog/src/types/`
- `blog/src/utils/`
- `blog/tests/`
- `documentation/`
- `documentation/api/`
- `documentation/public/`
- `documentation/src/`
- `documentation/src/analytics/`
- `documentation/src/assets/`
- `documentation/src/components/`
- `documentation/src/hooks/`
- `documentation/src/layouts/`
- `documentation/src/pages/`
- `documentation/src/seo/`
- `documentation/src/services/`
- `documentation/src/store/`
- `documentation/src/styles/`
- `documentation/src/types/`
- `documentation/src/utils/`
- `documentation/tests/`
- `ecommerce/`
- `ecommerce/api/`
- `ecommerce/public/`
- `ecommerce/src/`
- `ecommerce/src/analytics/`
- `ecommerce/src/assets/`
- `ecommerce/src/components/`
- `ecommerce/src/hooks/`
- `ecommerce/src/layouts/`
- `ecommerce/src/pages/`
- `ecommerce/src/seo/`
- `ecommerce/src/services/`
- `ecommerce/src/store/`
- `ecommerce/src/styles/`
- `ecommerce/src/types/`
- `ecommerce/src/utils/`
- `ecommerce/tests/`
- `landing_pages/`
- `landing_pages/api/`
- `landing_pages/public/`
- `landing_pages/src/`
- `landing_pages/src/analytics/`
- `landing_pages/src/assets/`
- `landing_pages/src/components/`
- `landing_pages/src/hooks/`
- `landing_pages/src/layouts/`
- `landing_pages/src/pages/`
- `landing_pages/src/seo/`
- `landing_pages/src/services/`
- `landing_pages/src/store/`
- `landing_pages/src/styles/`
- `landing_pages/src/types/`
- `landing_pages/src/utils/`
- `landing_pages/tests/`
- `marketplace/`
- `marketplace/api/`
- `marketplace/public/`
- `marketplace/src/`
- `marketplace/src/analytics/`
- `marketplace/src/assets/`
- `marketplace/src/components/`
- `marketplace/src/hooks/`
- `marketplace/src/layouts/`
- `marketplace/src/pages/`
- `marketplace/src/seo/`
- `marketplace/src/services/`
- `marketplace/src/store/`
- `marketplace/src/styles/`
- `marketplace/src/types/`
- `marketplace/src/utils/`
- `marketplace/tests/`
- `portail_b2b/`
- `portail_b2b/api/`
- `portail_b2b/public/`
- `portail_b2b/src/`
- `portail_b2b/src/analytics/`
- `portail_b2b/src/assets/`
- `portail_b2b/src/components/`
- `portail_b2b/src/hooks/`
- `portail_b2b/src/layouts/`
- `portail_b2b/src/pages/`
- `portail_b2b/src/seo/`
- `portail_b2b/src/services/`
- `portail_b2b/src/store/`
- `portail_b2b/src/styles/`
- `portail_b2b/src/types/`
- `portail_b2b/src/utils/`
- `portail_b2b/tests/`
- `site_vitrine/`
- `site_vitrine/api/`
- `site_vitrine/public/`
- `site_vitrine/src/`
- `site_vitrine/src/analytics/`
- `site_vitrine/src/assets/`
- `site_vitrine/src/components/`
- `site_vitrine/src/hooks/`
- `site_vitrine/src/layouts/`
- `site_vitrine/src/pages/`
- `site_vitrine/src/seo/`
- `site_vitrine/src/services/`
- `site_vitrine/src/store/`
- `site_vitrine/src/styles/`
- `site_vitrine/src/types/`
- `site_vitrine/src/utils/`
- `site_vitrine/tests/`

**Fichiers déjà présents (hors marqueurs) :** `5.1_SITE_VITRINE/README.md`, `5.1_SITE_VITRINE/next.config.js`, `5.1_SITE_VITRINE/package.json`, `5.1_SITE_VITRINE/pages/README.md`, `5.1_SITE_VITRINE/prototypes/README.md`, `5.1_SITE_VITRINE/prototypes/legacy-axia-app/README.md`, `5.1_SITE_VITRINE/prototypes/legacy-axia-app/app.js`, `5.1_SITE_VITRINE/prototypes/legacy-axia-app/index.html`, `5.1_SITE_VITRINE/prototypes/legacy-axia-app/style.css`, `5.2_PORTAIL_B2B/README.md`, `5.3_MARKETPLACE/README.md`, `5.4_BLOG/README.md`, `5.5_DOCUMENTATION/README.md`, `5.6_LANDING_PAGES/README.md`, `5.7_ECOMMERCE/README.md`, `README.md`, `SYSTEM_SPEC.yaml`

**Livrables à produire :** exigences validées, contrat API/événement, schéma de données, règles métier, contrôles d'accès, tests, documentation d'exploitation et preuves de recette.

**État :** SPECIFICATION_ONLY / SCAFFOLD_ONLY tant que l'implémentation et sa validation ne sont pas prouvées.

## 06_IA_SYSTEMES

**Mission :** Systèmes IA : KIMIA LLM, vision, agents, Sandra et modules AXIA.

**Dossiers recensés :** 114

- `6.1_KIMIA_LLM/`
- `6.1_KIMIA_LLM/api/`
- `6.1_KIMIA_LLM/api/docs/`
- `6.1_KIMIA_LLM/api/middleware/`
- `6.1_KIMIA_LLM/api/routes/`
- `6.1_KIMIA_LLM/api/schemas/`
- `6.1_KIMIA_LLM/evaluation/`
- `6.1_KIMIA_LLM/evaluation/benchmarks/`
- `6.1_KIMIA_LLM/evaluation/metrics/`
- `6.1_KIMIA_LLM/evaluation/reports/`
- `6.1_KIMIA_LLM/inference/`
- `6.1_KIMIA_LLM/inference/batching/`
- `6.1_KIMIA_LLM/inference/caching/`
- `6.1_KIMIA_LLM/inference/monitoring/`
- `6.1_KIMIA_LLM/inference/optimization/`
- `6.1_KIMIA_LLM/inference/quantization/`
- `6.1_KIMIA_LLM/inference/serving/`
- `6.1_KIMIA_LLM/models/`
- `6.1_KIMIA_LLM/models/base/`
- `6.1_KIMIA_LLM/models/checkpoints/`
- `6.1_KIMIA_LLM/models/embeddings/`
- `6.1_KIMIA_LLM/models/fine_tuned/`
- `6.1_KIMIA_LLM/models/lora_adapters/`
- `6.1_KIMIA_LLM/models/quantized/`
- `6.1_KIMIA_LLM/models/tokenizers/`
- `6.1_KIMIA_LLM/prompts/`
- `6.1_KIMIA_LLM/prompts/few_shot/`
- `6.1_KIMIA_LLM/prompts/system/`
- `6.1_KIMIA_LLM/prompts/templates/`
- `6.1_KIMIA_LLM/rag/`
- `6.1_KIMIA_LLM/rag/chains/`
- `6.1_KIMIA_LLM/rag/embeddings/`
- `6.1_KIMIA_LLM/rag/retrievers/`
- `6.1_KIMIA_LLM/rag/vector_store/`
- `6.1_KIMIA_LLM/tests/`
- `6.1_KIMIA_LLM/training/`
- `6.1_KIMIA_LLM/training/checkpoints/`
- `6.1_KIMIA_LLM/training/configs/`
- `6.1_KIMIA_LLM/training/datasets/`
- `6.1_KIMIA_LLM/training/evaluations/`
- `6.1_KIMIA_LLM/training/logs/`
- `6.1_KIMIA_LLM/training/scripts/`
- `6.1_KIMIA_LLM/utils/`
- `6.1_KIMIA_LLM/utils/helpers/`
- `6.1_KIMIA_LLM/utils/postprocessing/`
- `6.1_KIMIA_LLM/utils/preprocessing/`
- `6.2_KIMIA_VISION/`
- `6.2_KIMIA_VISION/api/`
- `6.2_KIMIA_VISION/classification/`
- `6.2_KIMIA_VISION/detection/`
- `6.2_KIMIA_VISION/document_analysis/`
- `6.2_KIMIA_VISION/face_recognition/`
- `6.2_KIMIA_VISION/models/`
- `6.2_KIMIA_VISION/models/classification/`
- `6.2_KIMIA_VISION/models/detection/`
- `6.2_KIMIA_VISION/models/document_analysis/`
- `6.2_KIMIA_VISION/models/face_recognition/`
- `6.2_KIMIA_VISION/models/ocr/`
- `6.2_KIMIA_VISION/models/segmentation/`
- `6.2_KIMIA_VISION/ocr/`
- `6.2_KIMIA_VISION/preprocessing/`
- `6.2_KIMIA_VISION/preprocessing/augmentation/`
- `6.2_KIMIA_VISION/preprocessing/filters/`
- `6.2_KIMIA_VISION/preprocessing/normalization/`
- `6.2_KIMIA_VISION/segmentation/`
- `6.2_KIMIA_VISION/tests/`
- `6.2_KIMIA_VISION/utils/`
- `6.3_KIMIA_AGENT/`
- `6.3_KIMIA_AGENT/agents/`
- `6.3_KIMIA_AGENT/agents/credit/`
- `6.3_KIMIA_AGENT/agents/fraude/`
- `6.3_KIMIA_AGENT/agents/kyc/`
- `6.3_KIMIA_AGENT/agents/support/`
- `6.3_KIMIA_AGENT/agents/trading/`
- `6.3_KIMIA_AGENT/agents/vente/`
- `6.3_KIMIA_AGENT/core/`
- `6.3_KIMIA_AGENT/core/agent_base/`
- `6.3_KIMIA_AGENT/core/memory/`
- `6.3_KIMIA_AGENT/core/planning/`
- `6.3_KIMIA_AGENT/core/reasoning/`
- `6.3_KIMIA_AGENT/core/tools/`
- `6.3_KIMIA_AGENT/docs/`
- `6.3_KIMIA_AGENT/memory/`
- `6.3_KIMIA_AGENT/memory/episodic/`
- `6.3_KIMIA_AGENT/memory/long_term/`
- `6.3_KIMIA_AGENT/memory/semantic/`
- `6.3_KIMIA_AGENT/memory/short_term/`
- `6.3_KIMIA_AGENT/monitoring/`
- `6.3_KIMIA_AGENT/orchestrator/`
- `6.3_KIMIA_AGENT/tests/`
- `6.3_KIMIA_AGENT/tools/`
- `6.3_KIMIA_AGENT/tools/api_tools/`
- `6.3_KIMIA_AGENT/tools/calculator/`
- `6.3_KIMIA_AGENT/tools/code_executor/`
- `6.3_KIMIA_AGENT/tools/database_tools/`
- `6.3_KIMIA_AGENT/tools/search_tools/`
- `6.4_SANDRA/`
- `6.4_SANDRA/analytics/`
- `6.4_SANDRA/arbitre/`
- `6.4_SANDRA/coordinateur/`
- `6.4_SANDRA/defensive/`
- `6.4_SANDRA/logs/`
- `6.4_SANDRA/offensive/`
- `6.4_SANDRA/rapports/`
- `6.4_SANDRA/superviseur/`
- `6.5_MODULES_AXIA/`
- `6.5_MODULES_AXIA/advisor/`
- `6.5_MODULES_AXIA/aml/`
- `6.5_MODULES_AXIA/credit/`
- `6.5_MODULES_AXIA/fraud/`
- `6.5_MODULES_AXIA/kyc/`
- `6.5_MODULES_AXIA/market/`
- `6.5_MODULES_AXIA/ops/`
- `6.5_MODULES_AXIA/sandra_module/`

**Fichiers déjà présents (hors marqueurs) :** `6.1_KIMIA_LLM/README.md`, `6.1_KIMIA_LLM/api/Dockerfile`, `6.1_KIMIA_LLM/api/README.md`, `6.1_KIMIA_LLM/api/app.py`, `6.1_KIMIA_LLM/api/requirements.txt`, `6.1_KIMIA_LLM/inference/.env.example`, `6.1_KIMIA_LLM/inference/README.md`, `6.1_KIMIA_LLM/inference/docker-compose.yml`, `6.1_KIMIA_LLM/inference/hermes.config.yaml.example`, `6.1_KIMIA_LLM/inference/pull-model.sh`, `6.1_KIMIA_LLM/models/README.md`, `6.1_KIMIA_LLM/tests/README.md`, `6.1_KIMIA_LLM/tests/test_gateway_contract.py`, `6.1_KIMIA_LLM/training/README.md`, `6.2_KIMIA_VISION/README.md`, `6.2_KIMIA_VISION/documents_ocr.py`, `6.2_KIMIA_VISION/fraude_detection.py`, `6.2_KIMIA_VISION/kyc_vision.py`, `6.3_KIMIA_AGENT/README.md`, `6.3_KIMIA_AGENT/agent_credit.py`, `6.3_KIMIA_AGENT/agent_support.py`, `6.3_KIMIA_AGENT/agent_trading.py`, `6.3_KIMIA_AGENT/agent_vente.py`, `6.4_SANDRA/README.md`, `6.4_SANDRA/sandra_defensive.py`, `6.4_SANDRA/sandra_superviseur.py`, `6.5_MODULES_AXIA/README.md`, `6.5_MODULES_AXIA/advisor.py`, `6.5_MODULES_AXIA/aml.py`, `6.5_MODULES_AXIA/credit.py`, `6.5_MODULES_AXIA/fraud.py`, `6.5_MODULES_AXIA/kyc.py`, `6.5_MODULES_AXIA/market.py`, `6.5_MODULES_AXIA/ops.py`, `6.5_MODULES_AXIA/sandra_module.py`, `README.md`, `SYSTEM_SPEC.yaml`

**Livrables à produire :** exigences validées, contrat API/événement, schéma de données, règles métier, contrôles d'accès, tests, documentation d'exploitation et preuves de recette.

**État :** SPECIFICATION_ONLY / SCAFFOLD_ONLY tant que l'implémentation et sa validation ne sont pas prouvées.

## 07_SECURITE_GLOBALE

**Mission :** Sécurité globale : défenses, cryptographie, conformité, tests, forensique, SOC, IAM, Vault et DLP.

**Dossiers recensés :** 45

- `7.1_COUCHES/`
- `7.1_COUCHES/anti_timing/`
- `7.1_COUCHES/canary/`
- `7.1_COUCHES/comportementale/`
- `7.1_COUCHES/ddos/`
- `7.1_COUCHES/dead_man/`
- `7.1_COUCHES/honeypots/`
- `7.1_COUCHES/hsm/`
- `7.1_COUCHES/memory_protection/`
- `7.1_COUCHES/merkle/`
- `7.1_COUCHES/post_quantique/`
- `7.1_COUCHES/sandra_defensive/`
- `7.1_COUCHES/session_binding/`
- `7.1_COUCHES/side_channel/`
- `7.1_COUCHES/zero_trust/`
- `7.2_CRYPTAGE/`
- `7.2_CRYPTAGE/aes256/`
- `7.2_CRYPTAGE/dilithium/`
- `7.2_CRYPTAGE/ed25519/`
- `7.2_CRYPTAGE/kyber/`
- `7.2_CRYPTAGE/prototypes/`
- `7.2_CRYPTAGE/prototypes/legacy-v4/`
- `7.2_CRYPTAGE/rsa/`
- `7.3_CHAOS_SHIELD/`
- `7.3_CHAOS_SHIELD/anomaly/`
- `7.3_CHAOS_SHIELD/mutator/`
- `7.3_CHAOS_SHIELD/shield/`
- `7.4_COMPLIANCE/`
- `7.4_COMPLIANCE/bceao/`
- `7.4_COMPLIANCE/centif/`
- `7.4_COMPLIANCE/pci_dss/`
- `7.4_COMPLIANCE/rgpd/`
- `7.5_AUDIT/`
- `7.5_AUDIT/dlp/`
- `7.5_AUDIT/forensique/`
- `7.5_AUDIT/iam/`
- `7.5_AUDIT/pentest/`
- `7.5_AUDIT/soc/`
- `7.5_AUDIT/vault/`
- `7.5_DLP/`
- `7.5_IAM/`
- `7.5_SOC/`
- `7.5_forensique/`
- `7.5_pentest/`
- `7.5_vault/`

**Fichiers déjà présents (hors marqueurs) :** `7.1_COUCHES/README.md`, `7.1_COUCHES/couche_01_post_quantique.py`, `7.1_COUCHES/couche_02_zero_trust.py`, `7.1_COUCHES/couche_03_sandra_defensive.py`, `7.1_COUCHES/couche_04_honeypots.py`, `7.1_COUCHES/couche_05_comportementale.py`, `7.1_COUCHES/couche_06_side_channel.py`, `7.1_COUCHES/couche_07_anti_timing.py`, `7.1_COUCHES/couche_08_memory_protection.py`, `7.1_COUCHES/couche_09_hsm.py`, `7.1_COUCHES/couche_10_canary.py`, `7.1_COUCHES/couche_11_ddos.py`, `7.1_COUCHES/couche_12_merkle.py`, `7.1_COUCHES/couche_13_session_binding.py`, `7.1_COUCHES/couche_14_dead_man.py`, `7.2_CRYPTAGE/README.md`, `7.2_CRYPTAGE/aes256.py`, `7.2_CRYPTAGE/dilithium.py`, `7.2_CRYPTAGE/ed25519.py`, `7.2_CRYPTAGE/kyber.py`, `7.2_CRYPTAGE/prototypes/README.md`, `7.2_CRYPTAGE/prototypes/legacy-v4/KIMIA_VAULT_SUPREME.py`, `7.2_CRYPTAGE/prototypes/legacy-v4/README.md`, `7.2_CRYPTAGE/rsa.py`, `7.3_CHAOS_SHIELD/README.md`, `7.3_CHAOS_SHIELD/anomaly.py`, `7.3_CHAOS_SHIELD/mutator.py`, `7.3_CHAOS_SHIELD/shield.py`, `7.4_COMPLIANCE/README.md`, `7.4_COMPLIANCE/bceao.py`, `7.4_COMPLIANCE/centif.py`, `7.4_COMPLIANCE/pci_dss.py`, `7.4_COMPLIANCE/rgpd.py`, `README.md`, `SYSTEM_SPEC.yaml`

**Livrables à produire :** exigences validées, contrat API/événement, schéma de données, règles métier, contrôles d'accès, tests, documentation d'exploitation et preuves de recette.

**État :** SPECIFICATION_ONLY / SCAFFOLD_ONLY tant que l'implémentation et sa validation ne sont pas prouvées.

## 08_INFRASTRUCTURE

**Mission :** Infrastructure : conteneurs, orchestration, IaC, CI/CD, observabilité, bases de données, réseau et secrets.

**Dossiers recensés :** 43

- `8.1_DOCKER/`
- `8.1_DOCKER/dockerfiles/`
- `8.1_DOCKER/prototypes/`
- `8.1_DOCKER/prototypes/legacy-v1/`
- `8.2_KUBERNETES/`
- `8.2_KUBERNETES/configmap/`
- `8.2_KUBERNETES/deployment/`
- `8.2_KUBERNETES/ingress/`
- `8.2_KUBERNETES/service/`
- `8.3_TERRAFORM/`
- `8.3_TERRAFORM/environments/`
- `8.3_TERRAFORM/modules/`
- `8.4_CI_CD/`
- `8.4_CI_CD/build/`
- `8.4_CI_CD/deploy/`
- `8.4_CI_CD/security/`
- `8.4_CI_CD/test/`
- `8.5_MONITORING/`
- `8.5_MONITORING/grafana/`
- `8.5_MONITORING/langfuse/`
- `8.5_MONITORING/loki/`
- `8.5_MONITORING/prometheus/`
- `8.6_DATABASES/`
- `8.6_DATABASES/milvus/`
- `8.6_DATABASES/mongodb/`
- `8.6_DATABASES/postgresql/`
- `8.6_DATABASES/redis/`
- `8.7_CDN/`
- `8.7_DNS/`
- `8.7_SSL/`
- `8.7_ansible/`
- `8.7_load_balancer/`
- `8.7_pulumi/`
- `8.7_service_mesh/`
- `8.7_vault/`
- `ansible/`
- `cdn/`
- `dns/`
- `load_balancer/`
- `pulumi/`
- `service_mesh/`
- `ssl/`
- `vault/`

**Fichiers déjà présents (hors marqueurs) :** `8.1_DOCKER/README.md`, `8.1_DOCKER/docker-compose.prod.yml`, `8.1_DOCKER/docker-compose.yml`, `8.1_DOCKER/dockerfiles/README.md`, `8.1_DOCKER/prototypes/README.md`, `8.1_DOCKER/prototypes/legacy-v1/README.md`, `8.1_DOCKER/prototypes/legacy-v1/docker-compose.yml`, `8.1_DOCKER/prototypes/legacy-v1/requirements-legacy.txt`, `8.2_KUBERNETES/README.md`, `8.2_KUBERNETES/configmap.yaml`, `8.2_KUBERNETES/deployment.yaml`, `8.2_KUBERNETES/ingress.yaml`, `8.2_KUBERNETES/service.yaml`, `8.3_TERRAFORM/README.md`, `8.3_TERRAFORM/main.tf`, `8.3_TERRAFORM/outputs.tf`, `8.3_TERRAFORM/variables.tf`, `8.4_CI_CD/README.md`, `8.4_CI_CD/build.yml`, `8.4_CI_CD/deploy.yml`, `8.4_CI_CD/security.yml`, `8.4_CI_CD/test.yml`, `8.5_MONITORING/README.md`, `8.5_MONITORING/grafana.json`, `8.5_MONITORING/langfuse.yml`, `8.5_MONITORING/loki.yml`, `8.5_MONITORING/prometheus.yml`, `8.6_DATABASES/README.md`, `8.6_DATABASES/milvus.py`, `8.6_DATABASES/mongodb.py`, `8.6_DATABASES/postgresql.py`, `8.6_DATABASES/redis.py`, `README.md`, `SYSTEM_SPEC.yaml`

**Livrables à produire :** exigences validées, contrat API/événement, schéma de données, règles métier, contrôles d'accès, tests, documentation d'exploitation et preuves de recette.

**État :** SPECIFICATION_ONLY / SCAFFOLD_ONLY tant que l'implémentation et sa validation ne sont pas prouvées.

## 09_DATA_ANALYTICS

**Mission :** Data Analytics : collecte, ETL, lake/warehouse, gouvernance, MLOps et BI.

**Dossiers recensés :** 20

- `9.analyse/`
- `9.business_intelligence/`
- `9.collecte/`
- `9.dashboards/`
- `9.data_governance/`
- `9.data_lake/`
- `9.data_warehouse/`
- `9.etl_pipelines/`
- `9.ia_predictive/`
- `9.ml_ops/`
- `analyse/`
- `business_intelligence/`
- `collecte/`
- `dashboards/`
- `data_governance/`
- `data_lake/`
- `data_warehouse/`
- `etl_pipelines/`
- `ia_predictive/`
- `ml_ops/`

**Fichiers déjà présents (hors marqueurs) :** `9.1_COLLECTE`, `9.2_ANALYSE`, `9.3_DASHBOARDS`, `9.4_IA_PREDICTIVE`, `9.5_DATA_WAREHOUSE`, `README.md`, `SYSTEM_SPEC.yaml`

**Livrables à produire :** exigences validées, contrat API/événement, schéma de données, règles métier, contrôles d'accès, tests, documentation d'exploitation et preuves de recette.

**État :** SPECIFICATION_ONLY / SCAFFOLD_ONLY tant que l'implémentation et sa validation ne sont pas prouvées.

## 10_PARTENAIRES_B2B

**Mission :** Partenaires B2B : banques, télécoms, gouvernements et entreprises.

**Dossiers recensés :** 8

- `10.banques/`
- `10.entreprises/`
- `10.gouvernements/`
- `10.telecoms/`
- `banques/`
- `entreprises/`
- `gouvernements/`
- `telecoms/`

**Fichiers déjà présents (hors marqueurs) :** `10.1_BANQUES`, `10.2_TELECOMS`, `10.3_GOUVERNEMENTS`, `10.4_ENTREPRISES`, `README.md`, `SYSTEM_SPEC.yaml`

**Livrables à produire :** exigences validées, contrat API/événement, schéma de données, règles métier, contrôles d'accès, tests, documentation d'exploitation et preuves de recette.

**État :** SPECIFICATION_ONLY / SCAFFOLD_ONLY tant que l'implémentation et sa validation ne sont pas prouvées.

## 11_LEGAL_CONFORMITE

**Mission :** Legal & conformité : RGPD, BCEAO, CENTIF, contrats et propriété intellectuelle.

**Dossiers recensés :** 10

- `11.BCEAO/`
- `11.CENTIF/`
- `11.RGPD/`
- `11.contrats/`
- `11.propriete_intellectuelle/`
- `bceao/`
- `centif/`
- `contrats/`
- `propriete_intellectuelle/`
- `rgpd/`

**Fichiers déjà présents (hors marqueurs) :** `11.1_RGPD`, `11.2_BCEAO`, `11.3_CENTIF`, `11.4_CONTRATS`, `11.5_PROPRIETE_INTELLECTUELLE`, `README.md`, `SYSTEM_SPEC.yaml`

**Livrables à produire :** exigences validées, contrat API/événement, schéma de données, règles métier, contrôles d'accès, tests, documentation d'exploitation et preuves de recette.

**État :** SPECIFICATION_ONLY / SCAFFOLD_ONLY tant que l'implémentation et sa validation ne sont pas prouvées.

## 12_DOCUMENTATION

**Mission :** Documentation : architecture, API, agents, sécurité, monétisation, roadmap et diagrammes.

**Dossiers recensés :** 10

- `api/`
- `architecture/`
- `architecture/legacy/`
- `diagrammes/`
- `legacy/`
- `legacy/source/`
- `monetisation/`
- `neurones/`
- `roadmap/`
- `securite/`

**Fichiers déjà présents (hors marqueurs) :** `README.md`, `SYSTEM_SPEC.yaml`, `api.md`, `architecture.md`, `architecture/README.md`, `architecture/legacy/Arborescence-legacy.txt`, `architecture/legacy/Parcours_client-legacy.txt`, `architecture/legacy/README.md`, `diagrammes/README.md`, `legacy/API.md`, `legacy/DEPLOY.md`, `legacy/LEGAL.md`, `legacy/README-source.md`, `legacy/README.md`, `legacy/README_COMPLET.md`, `legacy/REPONSE_QUESTIONS.md`, `legacy/manifest.json`, `legacy/source/AXIA_MEGA_CODE_NOTION.txt`, `legacy/source/README.md`, `monetisation.md`, `neurones.md`, `roadmap.md`, `securite.md`

**Livrables à produire :** exigences validées, contrat API/événement, schéma de données, règles métier, contrôles d'accès, tests, documentation d'exploitation et preuves de recette.

**État :** SPECIFICATION_ONLY / SCAFFOLD_ONLY tant que l'implémentation et sa validation ne sont pas prouvées.

## 13_TESTS_QA

**Mission :** Tests & QA : tests unitaires, intégration, E2E, sécurité et charge.

**Dossiers recensés :** 10

- `13.E2E/`
- `13.charge/`
- `13.integration/`
- `13.securite/`
- `13.unitaires/`
- `charge/`
- `e2e/`
- `integration/`
- `securite/`
- `unitaires/`

**Fichiers déjà présents (hors marqueurs) :** `13.1_UNITAIRES`, `13.2_INTEGRATION`, `13.3_E2E`, `13.4_SECURITE`, `13.5_CHARGE`, `README.md`, `SYSTEM_SPEC.yaml`

**Livrables à produire :** exigences validées, contrat API/événement, schéma de données, règles métier, contrôles d'accès, tests, documentation d'exploitation et preuves de recette.

**État :** SPECIFICATION_ONLY / SCAFFOLD_ONLY tant que l'implémentation et sa validation ne sont pas prouvées.

## 14_SCRIPTS

**Mission :** Scripts : installation, configuration, déploiement, sauvegarde, restauration et benchmark.

**Dossiers recensés :** 8

- `backup/`
- `benchmark/`
- `clean/`
- `deploy/`
- `install/`
- `legacy/`
- `restore/`
- `setup/`

**Fichiers déjà présents (hors marqueurs) :** `README.md`, `SYSTEM_SPEC.yaml`, `backup.sh`, `benchmark.sh`, `clean.sh`, `deploy.sh`, `install.sh`, `legacy/README.md`, `legacy/Script_arborescence.sh`, `restore.sh`, `setup.sh`

**Livrables à produire :** exigences validées, contrat API/événement, schéma de données, règles métier, contrôles d'accès, tests, documentation d'exploitation et preuves de recette.

**État :** SPECIFICATION_ONLY / SCAFFOLD_ONLY tant que l'implémentation et sa validation ne sont pas prouvées.

## 15_CONFIG

**Mission :** Configuration : environnements, paramètres, pays, langues, limites, références de secrets et fonctionnalités.

**Dossiers recensés :** 16

- `api_keys/`
- `environnements/`
- `environnements/dev/`
- `environnements/prod/`
- `environnements/staging/`
- `features/`
- `langues/`
- `limits/`
- `pays/`
- `pays/BF/`
- `pays/CI/`
- `pays/CM/`
- `pays/ML/`
- `pays/SN/`
- `secrets/`
- `theme/`

**Fichiers déjà présents (hors marqueurs) :** `README.md`, `SYSTEM_SPEC.yaml`, `api_keys/README.md`, `api_keys/providers.yaml`, `environnements/README.md`, `environnements/dev.yaml`, `environnements/prod.yaml`, `environnements/staging.yaml`, `features/README.md`, `features/flags.yaml`, `langues/README.md`, `langues/dioula.yaml`, `langues/en.yaml`, `langues/fr.yaml`, `langues/haoussa.yaml`, `langues/wolof.yaml`, `limits/README.md`, `limits/rate_limits.yaml`, `pays/BF.yaml`, `pays/CI.yaml`, `pays/CM.yaml`, `pays/ML.yaml`, `pays/README.md`, `pays/SN.yaml`, `secrets/README.md`, `secrets/rotation.yaml`, `secrets/vault.yaml`, `theme/README.md`, `theme/colors.yaml`, `theme/typography.yaml`

**Livrables à produire :** exigences validées, contrat API/événement, schéma de données, règles métier, contrôles d'accès, tests, documentation d'exploitation et preuves de recette.

**État :** SPECIFICATION_ONLY / SCAFFOLD_ONLY tant que l'implémentation et sa validation ne sont pas prouvées.

## 16_WORKFLOWS

**Mission :** Workflows : onboarding, KYC, crédit, fraude, paiement, trading, remboursement, support, validation et notifications.

**Dossiers recensés :** 10

- `credit/`
- `fraud/`
- `kyc/`
- `notification/`
- `onboarding/`
- `payment/`
- `remboursement/`
- `support/`
- `trading/`
- `validation/`

**Fichiers déjà présents (hors marqueurs) :** `README.md`, `SYSTEM_SPEC.yaml`, `credit/README.md`, `credit/flow.py`, `fraud/README.md`, `fraud/flow.py`, `kyc/README.md`, `kyc/flow.py`, `notification/README.md`, `notification/flow.py`, `onboarding/README.md`, `onboarding/flow.py`, `payment/README.md`, `payment/flow.py`, `remboursement/README.md`, `remboursement/flow.py`, `support/README.md`, `support/flow.py`, `trading/README.md`, `trading/flow.py`, `validation/README.md`, `validation/flow.py`

**Livrables à produire :** exigences validées, contrat API/événement, schéma de données, règles métier, contrôles d'accès, tests, documentation d'exploitation et preuves de recette.

**État :** SPECIFICATION_ONLY / SCAFFOLD_ONLY tant que l'implémentation et sa validation ne sont pas prouvées.

## 17_NOTIFICATIONS

**Mission :** Notifications : email, SMS, push, WhatsApp, in-app, webhooks et modèles.

**Dossiers recensés :** 8

- `email/`
- `email/templates/`
- `in_app/`
- `push/`
- `sms/`
- `templates/`
- `webhook/`
- `whatsapp/`

**Fichiers déjà présents (hors marqueurs) :** `README.md`, `SYSTEM_SPEC.yaml`, `email/README.md`, `email/sendgrid.py`, `email/smtp.py`, `email/templates/README.md`, `in_app/README.md`, `in_app/notifications.py`, `push/README.md`, `push/apns.py`, `push/firebase.py`, `sms/README.md`, `sms/orange.py`, `sms/twilio.py`, `templates/README.md`, `webhook/README.md`, `webhook/dispatcher.py`, `whatsapp/README.md`, `whatsapp/business.py`

**Livrables à produire :** exigences validées, contrat API/événement, schéma de données, règles métier, contrôles d'accès, tests, documentation d'exploitation et preuves de recette.

**État :** SPECIFICATION_ONLY / SCAFFOLD_ONLY tant que l'implémentation et sa validation ne sont pas prouvées.

## 18_QUEUES

**Mission :** Queues : producteurs, consommateurs, files, traitement différé et dead-letter.

**Dossiers recensés :** 7

- `celery/`
- `consumers/`
- `dead_letter/`
- `kafka/`
- `producers/`
- `rabbitmq/`
- `redis_queue/`

**Fichiers déjà présents (hors marqueurs) :** `README.md`, `SYSTEM_SPEC.yaml`, `celery/README.md`, `celery/app.py`, `celery/tasks.py`, `consumers/README.md`, `dead_letter/README.md`, `dead_letter/handler.py`, `kafka/README.md`, `kafka/consumer.py`, `kafka/topics.py`, `producers/README.md`, `rabbitmq/README.md`, `rabbitmq/consumer.py`, `rabbitmq/producer.py`, `redis_queue/README.md`, `redis_queue/queue.py`

**Livrables à produire :** exigences validées, contrat API/événement, schéma de données, règles métier, contrôles d'accès, tests, documentation d'exploitation et preuves de recette.

**État :** SPECIFICATION_ONLY / SCAFFOLD_ONLY tant que l'implémentation et sa validation ne sont pas prouvées.

## 19_STORAGE

**Mission :** Storage : stockage local, objet, CDN, médias et fichiers temporaires.

**Dossiers recensés :** 11

- `azure/`
- `cdn/`
- `gcs/`
- `local/`
- `media/`
- `media/audio/`
- `media/documents/`
- `media/images/`
- `media/videos/`
- `s3/`
- `temp/`

**Fichiers déjà présents (hors marqueurs) :** `README.md`, `SYSTEM_SPEC.yaml`, `azure/README.md`, `azure/provider.py`, `cdn/README.md`, `cdn/cloudflare.py`, `gcs/README.md`, `gcs/provider.py`, `local/README.md`, `local/provider.py`, `media/README.md`, `media/audio/README.md`, `media/documents/README.md`, `media/images/README.md`, `media/videos/README.md`, `s3/README.md`, `s3/provider.py`, `temp/README.md`, `temp/cleanup.py`

**Livrables à produire :** exigences validées, contrat API/événement, schéma de données, règles métier, contrôles d'accès, tests, documentation d'exploitation et preuves de recette.

**État :** SPECIFICATION_ONLY / SCAFFOLD_ONLY tant que l'implémentation et sa validation ne sont pas prouvées.

## 20_LOGS

**Mission :** Logs : application, accès, audit, sécurité, performance, erreurs et archivage.

**Dossiers recensés :** 8

- `access/`
- `app/`
- `archive/`
- `audit/`
- `errors/`
- `performance/`
- `rotation/`
- `security/`

**Fichiers déjà présents (hors marqueurs) :** `README.md`, `SYSTEM_SPEC.yaml`, `access/README.md`, `access/middleware.py`, `app/README.md`, `app/logger.py`, `archive/README.md`, `archive/archiver.py`, `audit/README.md`, `audit/immuable.py`, `audit/trail.py`, `errors/README.md`, `errors/tracker.py`, `performance/README.md`, `performance/metrics.py`, `rotation/README.md`, `rotation/logrotate.conf`, `security/README.md`, `security/alerts.py`

**Livrables à produire :** exigences validées, contrat API/événement, schéma de données, règles métier, contrôles d'accès, tests, documentation d'exploitation et preuves de recette.

**État :** SPECIFICATION_ONLY / SCAFFOLD_ONLY tant que l'implémentation et sa validation ne sont pas prouvées.

## 21_TEMPLATES

**Mission :** Templates : emails, SMS, PDF, documents, rapports, notifications et documents juridiques.

**Dossiers recensés :** 7

- `documents/`
- `emails/`
- `legal/`
- `notifications/`
- `pdf/`
- `reports/`
- `sms/`

**Fichiers déjà présents (hors marqueurs) :** `README.md`, `SYSTEM_SPEC.yaml`, `documents/README.md`, `documents/cgu.md`, `documents/cgv.md`, `emails/README.md`, `emails/invoice.html`, `emails/otp.html`, `emails/welcome.html`, `legal/README.md`, `legal/nda.md`, `notifications/README.md`, `pdf/README.md`, `pdf/contract.py`, `pdf/invoice.py`, `pdf/statement.py`, `reports/README.md`, `reports/rapport.py`, `sms/README.md`, `sms/alert.txt`, `sms/otp.txt`

**Livrables à produire :** exigences validées, contrat API/événement, schéma de données, règles métier, contrôles d'accès, tests, documentation d'exploitation et preuves de recette.

**État :** SPECIFICATION_ONLY / SCAFFOLD_ONLY tant que l'implémentation et sa validation ne sont pas prouvées.

## 22_SEARCH

**Mission :** Search : moteurs de recherche, indexation et construction des requêtes.

**Dossiers recensés :** 5

- `algolia/`
- `elasticsearch/`
- `indexing/`
- `meilisearch/`
- `queries/`

**Fichiers déjà présents (hors marqueurs) :** `README.md`, `SYSTEM_SPEC.yaml`, `algolia/README.md`, `algolia/client.py`, `elasticsearch/README.md`, `elasticsearch/client.py`, `elasticsearch/index.py`, `indexing/README.md`, `indexing/indexer.py`, `meilisearch/README.md`, `meilisearch/client.py`, `queries/README.md`, `queries/query_builder.py`

**Livrables à produire :** exigences validées, contrat API/événement, schéma de données, règles métier, contrôles d'accès, tests, documentation d'exploitation et preuves de recette.

**État :** SPECIFICATION_ONLY / SCAFFOLD_ONLY tant que l'implémentation et sa validation ne sont pas prouvées.

## 23_BILLING

**Mission :** Billing : factures, taxes, abonnements, paiements, relances, remboursements et rapports.

**Dossiers recensés :** 8

- `abonnements/`
- `invoices/`
- `invoices/templates/`
- `paiement/`
- `rapports/`
- `refunds/`
- `relances/`
- `taxes/`

**Fichiers déjà présents (hors marqueurs) :** `README.md`, `SYSTEM_SPEC.yaml`, `abonnements/README.md`, `abonnements/plans.py`, `abonnements/renouvellement.py`, `invoices/README.md`, `invoices/generator.py`, `invoices/templates/README.md`, `paiement/README.md`, `paiement/payment.py`, `rapports/README.md`, `rapports/report.py`, `refunds/README.md`, `refunds/refund.py`, `relances/README.md`, `relances/reminder.py`, `taxes/README.md`, `taxes/irpp.py`, `taxes/tva.py`

**Livrables à produire :** exigences validées, contrat API/événement, schéma de données, règles métier, contrôles d'accès, tests, documentation d'exploitation et preuves de recette.

**État :** SPECIFICATION_ONLY / SCAFFOLD_ONLY tant que l'implémentation et sa validation ne sont pas prouvées.

## 24_SUPPORT

**Mission :** Support : tickets, FAQ, chatbot, chat, email, téléphone et escalade.

**Dossiers recensés :** 7

- `chatbot/`
- `email_support/`
- `escalade/`
- `faq/`
- `live_chat/`
- `phone/`
- `tickets/`

**Fichiers déjà présents (hors marqueurs) :** `README.md`, `SYSTEM_SPEC.yaml`, `chatbot/README.md`, `chatbot/bot.py`, `email_support/README.md`, `email_support/inbox.py`, `escalade/README.md`, `escalade/escalation.py`, `faq/README.md`, `faq/faq_data.py`, `live_chat/README.md`, `live_chat/websocket.py`, `phone/README.md`, `phone/call_center.py`, `tickets/README.md`, `tickets/assignation.py`, `tickets/resolution.py`, `tickets/ticket.py`

**Livrables à produire :** exigences validées, contrat API/événement, schéma de données, règles métier, contrôles d'accès, tests, documentation d'exploitation et preuves de recette.

**État :** SPECIFICATION_ONLY / SCAFFOLD_ONLY tant que l'implémentation et sa validation ne sont pas prouvées.

## 25_EDUCATION

**Mission :** Education : cours, certifications, quiz, vidéos, examens, étudiants et formateurs.

**Dossiers recensés :** 7

- `certifications/`
- `cours/`
- `etudiants/`
- `examens/`
- `formateurs/`
- `quiz/`
- `videos/`

**Fichiers déjà présents (hors marqueurs) :** `README.md`, `SYSTEM_SPEC.yaml`, `certifications/README.md`, `certifications/cert.py`, `cours/README.md`, `cours/lesson.py`, `etudiants/README.md`, `etudiants/student.py`, `examens/README.md`, `examens/exam.py`, `formateurs/README.md`, `formateurs/trainer.py`, `quiz/README.md`, `quiz/quiz.py`, `videos/README.md`, `videos/video.py`

**Livrables à produire :** exigences validées, contrat API/événement, schéma de données, règles métier, contrôles d'accès, tests, documentation d'exploitation et preuves de recette.

**État :** SPECIFICATION_ONLY / SCAFFOLD_ONLY tant que l'implémentation et sa validation ne sont pas prouvées.

## 26_PROJETS

**Mission :** Projets : kanban, sprints, tâches, Gantt, équipes et rapports.

**Dossiers recensés :** 6

- `equipes/`
- `gantt/`
- `kanban/`
- `rapports/`
- `sprints/`
- `taches/`

**Fichiers déjà présents (hors marqueurs) :** `README.md`, `SYSTEM_SPEC.yaml`, `equipes/README.md`, `equipes/team.py`, `gantt/README.md`, `gantt/gantt.py`, `kanban/README.md`, `kanban/board.py`, `rapports/README.md`, `rapports/report.py`, `sprints/README.md`, `sprints/sprint.py`, `taches/README.md`, `taches/task.py`

**Livrables à produire :** exigences validées, contrat API/événement, schéma de données, règles métier, contrôles d'accès, tests, documentation d'exploitation et preuves de recette.

**État :** SPECIFICATION_ONLY / SCAFFOLD_ONLY tant que l'implémentation et sa validation ne sont pas prouvées.

## 27_ANALYTICS_ADV

**Mission :** Analytics avancée : cohortes, funnel, rétention, tests A/B, attribution, prédictions et rapports.

**Dossiers recensés :** 7

- `ab_testing/`
- `attribution/`
- `cohortes/`
- `funnel/`
- `predictions/`
- `rapports/`
- `retention/`

**Fichiers déjà présents (hors marqueurs) :** `README.md`, `SYSTEM_SPEC.yaml`, `ab_testing/README.md`, `ab_testing/ab_test.py`, `attribution/README.md`, `attribution/attribution.py`, `cohortes/README.md`, `cohortes/cohort.py`, `funnel/README.md`, `funnel/funnel.py`, `predictions/README.md`, `predictions/predict.py`, `rapports/README.md`, `rapports/report.py`, `retention/README.md`, `retention/retention.py`

**Livrables à produire :** exigences validées, contrat API/événement, schéma de données, règles métier, contrôles d'accès, tests, documentation d'exploitation et preuves de recette.

**État :** SPECIFICATION_ONLY / SCAFFOLD_ONLY tant que l'implémentation et sa validation ne sont pas prouvées.

## 28_PARTENAIRES_EXT

**Mission :** Partenaires externes : assurance, immobilier, e-commerce, transport, éducation, santé, agriculture et énergie.

**Dossiers recensés :** 8

- `agriculture/`
- `assurances/`
- `ecommerce/`
- `education/`
- `energie/`
- `immobilier/`
- `sante/`
- `transport/`

**Fichiers déjà présents (hors marqueurs) :** `README.md`, `SYSTEM_SPEC.yaml`, `agriculture/README.md`, `agriculture/partner.py`, `assurances/README.md`, `assurances/partner.py`, `ecommerce/README.md`, `ecommerce/partner.py`, `education/README.md`, `education/partner.py`, `energie/README.md`, `energie/partner.py`, `immobilier/README.md`, `immobilier/partner.py`, `sante/README.md`, `sante/partner.py`, `transport/README.md`, `transport/partner.py`

**Livrables à produire :** exigences validées, contrat API/événement, schéma de données, règles métier, contrôles d'accès, tests, documentation d'exploitation et preuves de recette.

**État :** SPECIFICATION_ONLY / SCAFFOLD_ONLY tant que l'implémentation et sa validation ne sont pas prouvées.

## 29_API_GATEWAY

**Mission :** API Gateway : routes, middleware, authentification, rate limit, logs et monitoring.

**Dossiers recensés :** 6

- `auth/`
- `logs/`
- `middleware/`
- `monitoring/`
- `rate_limit/`
- `routes/`

**Fichiers déjà présents (hors marqueurs) :** `README.md`, `SYSTEM_SPEC.yaml`, `auth/README.md`, `auth/jwt.py`, `logs/README.md`, `logs/access.py`, `middleware/README.md`, `middleware/auth.py`, `middleware/cors.py`, `middleware/logger.py`, `monitoring/README.md`, `monitoring/metrics.py`, `rate_limit/README.md`, `rate_limit/limiter.py`, `routes/README.md`, `routes/router.py`

**Livrables à produire :** exigences validées, contrat API/événement, schéma de données, règles métier, contrôles d'accès, tests, documentation d'exploitation et preuves de recette.

**État :** SPECIFICATION_ONLY / SCAFFOLD_ONLY tant que l'implémentation et sa validation ne sont pas prouvées.

## 30_MICROSERVICES

**Mission :** Microservices : services de domaine isolés, contrats, données et déploiement indépendant.

**Dossiers recensés :** 20

- `ai/`
- `ai_service/`
- `analytics/`
- `analytics_service/`
- `auth/`
- `auth_service/`
- `document/`
- `document_service/`
- `notification/`
- `notification_service/`
- `payment/`
- `payment_service/`
- `search/`
- `search_service/`
- `security/`
- `security_service/`
- `user/`
- `user_service/`
- `wallet/`
- `wallet_service/`

**Fichiers déjà présents (hors marqueurs) :** `README.md`, `SYSTEM_SPEC.yaml`, `ai_service/README.md`, `analytics_service/README.md`, `auth_service/README.md`, `document_service/README.md`, `notification_service/README.md`, `payment_service/README.md`, `search_service/README.md`, `security_service/README.md`, `user_service/README.md`, `wallet_service/README.md`

**Livrables à produire :** exigences validées, contrat API/événement, schéma de données, règles métier, contrôles d'accès, tests, documentation d'exploitation et preuves de recette.

**État :** SPECIFICATION_ONLY / SCAFFOLD_ONLY tant que l'implémentation et sa validation ne sont pas prouvées.

## 31_EVENTS

**Mission :** Events : event bus, event store, handlers, sagas, projections et snapshots.

**Dossiers recensés :** 6

- `event_bus/`
- `event_store/`
- `handlers/`
- `projections/`
- `sagas/`
- `snapshots/`

**Fichiers déjà présents (hors marqueurs) :** `README.md`, `SYSTEM_SPEC.yaml`, `event_bus/README.md`, `event_bus/bus.py`, `event_store/README.md`, `event_store/store.py`, `handlers/README.md`, `handlers/handler.py`, `projections/README.md`, `projections/projection.py`, `sagas/README.md`, `sagas/saga.py`, `snapshots/README.md`, `snapshots/snapshot.py`

**Livrables à produire :** exigences validées, contrat API/événement, schéma de données, règles métier, contrôles d'accès, tests, documentation d'exploitation et preuves de recette.

**État :** SPECIFICATION_ONLY / SCAFFOLD_ONLY tant que l'implémentation et sa validation ne sont pas prouvées.

## 32_CACHE

**Mission :** Cache : Redis, Memcached, mémoire locale, CDN et stratégies d'invalidation.

**Dossiers recensés :** 5

- `cdn/`
- `local/`
- `memcached/`
- `redis/`
- `strategies/`

**Fichiers déjà présents (hors marqueurs) :** `README.md`, `SYSTEM_SPEC.yaml`, `cdn/README.md`, `cdn/cdn.py`, `local/README.md`, `local/cache.py`, `memcached/README.md`, `memcached/client.py`, `redis/README.md`, `redis/client.py`, `strategies/README.md`, `strategies/lru.py`

**Livrables à produire :** exigences validées, contrat API/événement, schéma de données, règles métier, contrôles d'accès, tests, documentation d'exploitation et preuves de recette.

**État :** SPECIFICATION_ONLY / SCAFFOLD_ONLY tant que l'implémentation et sa validation ne sont pas prouvées.

## 33_REPORTING

**Mission :** Reporting : rapports finance, RH, commercial, technique, sécurité, juridique et direction.

**Dossiers recensés :** 7

- `commercial/`
- `direction/`
- `finance/`
- `legal/`
- `rh/`
- `securite/`
- `technique/`

**Fichiers déjà présents (hors marqueurs) :** `README.md`, `SYSTEM_SPEC.yaml`, `commercial/README.md`, `commercial/report.py`, `direction/README.md`, `direction/report.py`, `finance/README.md`, `finance/report.py`, `legal/README.md`, `legal/report.py`, `rh/README.md`, `rh/report.py`, `securite/README.md`, `securite/report.py`, `technique/README.md`, `technique/report.py`

**Livrables à produire :** exigences validées, contrat API/événement, schéma de données, règles métier, contrôles d'accès, tests, documentation d'exploitation et preuves de recette.

**État :** SPECIFICATION_ONLY / SCAFFOLD_ONLY tant que l'implémentation et sa validation ne sont pas prouvées.

## 34_INTEGRATIONS

**Mission :** Integrations : opérateurs, banques, paiements, communication, cloud et services externes.

**Dossiers recensés :** 14

- `airtel/`
- `aws/`
- `azure/`
- `firebase/`
- `gcp/`
- `moov/`
- `mpesa/`
- `mtn/`
- `orange/`
- `paypal/`
- `sendgrid/`
- `stripe/`
- `twilio/`
- `wave/`

**Fichiers déjà présents (hors marqueurs) :** `README.md`, `SYSTEM_SPEC.yaml`, `airtel/README.md`, `airtel/api.py`, `aws/README.md`, `aws/api.py`, `azure/README.md`, `azure/api.py`, `firebase/README.md`, `firebase/api.py`, `gcp/README.md`, `gcp/api.py`, `moov/README.md`, `moov/api.py`, `mpesa/README.md`, `mpesa/api.py`, `mtn/README.md`, `mtn/api.py`, `orange/README.md`, `orange/api.py`, `paypal/README.md`, `paypal/api.py`, `sendgrid/README.md`, `sendgrid/api.py`, `stripe/README.md`, `stripe/api.py`, `twilio/README.md`, `twilio/api.py`, `wave/README.md`, `wave/api.py`

**Livrables à produire :** exigences validées, contrat API/événement, schéma de données, règles métier, contrôles d'accès, tests, documentation d'exploitation et preuves de recette.

**État :** SPECIFICATION_ONLY / SCAFFOLD_ONLY tant que l'implémentation et sa validation ne sont pas prouvées.

## 35_SDK

**Mission :** SDK : bibliothèques clientes Python, JavaScript, Java, PHP, Go, Rust, Swift, Kotlin, documentation et exemples.

**Dossiers recensés :** 10

- `docs/`
- `examples/`
- `go/`
- `java/`
- `javascript/`
- `kotlin/`
- `php/`
- `python/`
- `rust/`
- `swift/`

**Fichiers déjà présents (hors marqueurs) :** `README.md`, `SYSTEM_SPEC.yaml`, `docs/README.md`, `examples/README.md`, `go/README.md`, `go/sdk.go`, `java/README.md`, `java/sdk.java`, `javascript/README.md`, `javascript/sdk.js`, `kotlin/README.md`, `kotlin/sdk.kt`, `php/README.md`, `php/sdk.php`, `python/README.md`, `python/sdk.py`, `rust/README.md`, `rust/sdk.rs`, `swift/README.md`, `swift/sdk.swift`

**Livrables à produire :** exigences validées, contrat API/événement, schéma de données, règles métier, contrôles d'accès, tests, documentation d'exploitation et preuves de recette.

**État :** SPECIFICATION_ONLY / SCAFFOLD_ONLY tant que l'implémentation et sa validation ne sont pas prouvées.

## 36_CLI

**Mission :** CLI : commandes d'initialisation, déploiement, gestion des utilisateurs, modules, templates, tests et docs.

**Dossiers recensés :** 8

- `commands/`
- `commands/deploy/`
- `commands/init/`
- `commands/module/`
- `commands/user/`
- `docs/`
- `templates/`
- `tests/`

**Fichiers déjà présents (hors marqueurs) :** `README.md`, `SYSTEM_SPEC.yaml`, `commands/README.md`, `commands/deploy.py`, `commands/init.py`, `commands/module.py`, `commands/user.py`, `docs/README.md`, `templates/README.md`, `tests/README.md`

**Livrables à produire :** exigences validées, contrat API/événement, schéma de données, règles métier, contrôles d'accès, tests, documentation d'exploitation et preuves de recette.

**État :** SPECIFICATION_ONLY / SCAFFOLD_ONLY tant que l'implémentation et sa validation ne sont pas prouvées.

## 37_PLUGINS

**Mission :** Plugins : plugins officiels et communautaires, marketplace, SDK et documentation.

**Dossiers recensés :** 5

- `communautaires/`
- `docs/`
- `marketplace/`
- `officiels/`
- `sdk/`

**Fichiers déjà présents (hors marqueurs) :** `README.md`, `SYSTEM_SPEC.yaml`, `communautaires/README.md`, `docs/README.md`, `marketplace/README.md`, `officiels/README.md`, `sdk/README.md`, `sdk/sdk.py`

**Livrables à produire :** exigences validées, contrat API/événement, schéma de données, règles métier, contrôles d'accès, tests, documentation d'exploitation et preuves de recette.

**État :** SPECIFICATION_ONLY / SCAFFOLD_ONLY tant que l'implémentation et sa validation ne sont pas prouvées.

## 38_MARKETPLACE

**Mission :** Marketplace : catalogue d'applications, thèmes, plugins, API, paiement et avis.

**Dossiers recensés :** 6

- `api/`
- `apps/`
- `paiement/`
- `plugins/`
- `reviews/`
- `themes/`

**Fichiers déjà présents (hors marqueurs) :** `README.md`, `SYSTEM_SPEC.yaml`, `api/README.md`, `api/api.py`, `apps/README.md`, `paiement/README.md`, `paiement/payment.py`, `plugins/README.md`, `reviews/README.md`, `themes/README.md`

**Livrables à produire :** exigences validées, contrat API/événement, schéma de données, règles métier, contrôles d'accès, tests, documentation d'exploitation et preuves de recette.

**État :** SPECIFICATION_ONLY / SCAFFOLD_ONLY tant que l'implémentation et sa validation ne sont pas prouvées.

## 39_LOCALISATION

**Mission :** Localisation : langues, traductions, formats régionaux et ressources linguistiques.

**Dossiers recensés :** 8

- `arabe/`
- `dioula/`
- `en/`
- `fr/`
- `haoussa/`
- `swahili/`
- `traductions/`
- `wolof/`

**Fichiers déjà présents (hors marqueurs) :** `README.md`, `SYSTEM_SPEC.yaml`, `arabe/README.md`, `arabe/common.json`, `dioula/README.md`, `dioula/common.json`, `en/README.md`, `en/common.json`, `fr/README.md`, `fr/common.json`, `haoussa/README.md`, `haoussa/common.json`, `swahili/README.md`, `swahili/common.json`, `traductions/README.md`, `traductions/translator.py`, `wolof/README.md`, `wolof/common.json`

**Livrables à produire :** exigences validées, contrat API/événement, schéma de données, règles métier, contrôles d'accès, tests, documentation d'exploitation et preuves de recette.

**État :** SPECIFICATION_ONLY / SCAFFOLD_ONLY tant que l'implémentation et sa validation ne sont pas prouvées.

## 40_ACCESSIBILITE

**Mission :** Accessibilité : WCAG, audio, braille, langue des signes et tests.

**Dossiers recensés :** 5

- `audio/`
- `braille/`
- `langue_signes/`
- `tests/`
- `wcag/`

**Fichiers déjà présents (hors marqueurs) :** `README.md`, `SYSTEM_SPEC.yaml`, `audio/README.md`, `audio/tts.py`, `braille/README.md`, `braille/converter.py`, `langue_signes/README.md`, `langue_signes/signs.py`, `tests/README.md`, `tests/test_a11y.py`, `wcag/README.md`, `wcag/checker.py`

**Livrables à produire :** exigences validées, contrat API/événement, schéma de données, règles métier, contrôles d'accès, tests, documentation d'exploitation et preuves de recette.

**État :** SPECIFICATION_ONLY / SCAFFOLD_ONLY tant que l'implémentation et sa validation ne sont pas prouvées.

## 41_DEVOPS_AVANCE

**Mission :** DevOps avancé : IaC, Vault, service mesh, chaos engineering et GitOps.

**Dossiers recensés :** 6

- `ansible/`
- `chaos_engineering/`
- `gitops/`
- `pulumi/`
- `service_mesh/`
- `vault/`

**Fichiers déjà présents (hors marqueurs) :** `README.md`, `SYSTEM_SPEC.yaml`, `ansible/README.md`, `ansible/playbook.yml`, `chaos_engineering/README.md`, `chaos_engineering/chaos.py`, `gitops/README.md`, `gitops/argocd.yaml`, `pulumi/Pulumi.yaml`, `pulumi/README.md`, `service_mesh/README.md`, `service_mesh/istio.yaml`, `vault/README.md`, `vault/vault.hcl`

**Livrables à produire :** exigences validées, contrat API/événement, schéma de données, règles métier, contrôles d'accès, tests, documentation d'exploitation et preuves de recette.

**État :** SPECIFICATION_ONLY / SCAFFOLD_ONLY tant que l'implémentation et sa validation ne sont pas prouvées.

## 42_OBSERVABILITE

**Mission :** Observabilité : traces, métriques, logs, profiling, RUM et tests synthétiques.

**Dossiers recensés :** 6

- `logs/`
- `metrics/`
- `profiling/`
- `rum/`
- `synthetic/`
- `traces/`

**Fichiers déjà présents (hors marqueurs) :** `README.md`, `SYSTEM_SPEC.yaml`, `logs/README.md`, `logs/loki.py`, `metrics/README.md`, `metrics/prometheus.py`, `profiling/README.md`, `profiling/profiler.py`, `rum/README.md`, `rum/rum.py`, `synthetic/README.md`, `synthetic/synthetic.py`, `traces/README.md`, `traces/jaeger.py`

**Livrables à produire :** exigences validées, contrat API/événement, schéma de données, règles métier, contrôles d'accès, tests, documentation d'exploitation et preuves de recette.

**État :** SPECIFICATION_ONLY / SCAFFOLD_ONLY tant que l'implémentation et sa validation ne sont pas prouvées.

## 43_COMPLIANCE_AVANCEE

**Mission :** Conformité avancée : GDPR, PCI DSS, ISO 27001, SOC 2, BCEAO, CENTIF, OHADA et audits.

**Dossiers recensés :** 8

- `audits/`
- `bceao/`
- `centif/`
- `gdpr/`
- `iso27001/`
- `ohada/`
- `pci_dss/`
- `soc2/`

**Fichiers déjà présents (hors marqueurs) :** `README.md`, `SYSTEM_SPEC.yaml`, `audits/README.md`, `audits/audit.py`, `bceao/README.md`, `bceao/bceao.py`, `centif/README.md`, `centif/centif.py`, `gdpr/README.md`, `gdpr/gdpr.py`, `iso27001/README.md`, `iso27001/iso.py`, `ohada/README.md`, `ohada/ohada.py`, `pci_dss/README.md`, `pci_dss/pci.py`, `soc2/README.md`, `soc2/soc2.py`

**Livrables à produire :** exigences validées, contrat API/événement, schéma de données, règles métier, contrôles d'accès, tests, documentation d'exploitation et preuves de recette.

**État :** SPECIFICATION_ONLY / SCAFFOLD_ONLY tant que l'implémentation et sa validation ne sont pas prouvées.

## 44_RECHERCHE_RD

**Mission :** Recherche & développement : recherche IA, blockchain, neuromorphique, biotech, énergie, publications et brevets.

**Dossiers recensés :** 7

- `biotech/`
- `blockchain/`
- `brevets/`
- `energie/`
- `ia_quantique/`
- `neuromorphique/`
- `publications/`

**Fichiers déjà présents (hors marqueurs) :** `README.md`, `SYSTEM_SPEC.yaml`, `biotech/README.md`, `biotech/research.py`, `blockchain/README.md`, `blockchain/research.py`, `brevets/README.md`, `energie/README.md`, `energie/research.py`, `ia_quantique/README.md`, `ia_quantique/research.py`, `neuromorphique/README.md`, `neuromorphique/research.py`, `publications/README.md`

**Livrables à produire :** exigences validées, contrat API/événement, schéma de données, règles métier, contrôles d'accès, tests, documentation d'exploitation et preuves de recette.

**État :** SPECIFICATION_ONLY / SCAFFOLD_ONLY tant que l'implémentation et sa validation ne sont pas prouvées.

## 45_INCUBATEUR

**Mission :** Incubateur : startups, mentors, financement, formation, démonstrations et portefeuille.

**Dossiers recensés :** 6

- `demo_day/`
- `financement/`
- `formation/`
- `mentors/`
- `portfolio/`
- `startups/`

**Fichiers déjà présents (hors marqueurs) :** `README.md`, `SYSTEM_SPEC.yaml`, `demo_day/README.md`, `financement/README.md`, `formation/README.md`, `mentors/README.md`, `portfolio/README.md`, `startups/README.md`

**Livrables à produire :** exigences validées, contrat API/événement, schéma de données, règles métier, contrôles d'accès, tests, documentation d'exploitation et preuves de recette.

**État :** SPECIFICATION_ONLY / SCAFFOLD_ONLY tant que l'implémentation et sa validation ne sont pas prouvées.

## 46_ACADEMY

**Mission :** Academy : cours, certifications, formateurs, étudiants, partenaires et diplômes.

**Dossiers recensés :** 7

- `certifications/`
- `cours/`
- `diplomes/`
- `etudiants/`
- `formateurs/`
- `partenaires/`
- `plateforme/`

**Fichiers déjà présents (hors marqueurs) :** `README.md`, `SYSTEM_SPEC.yaml`, `certifications/README.md`, `cours/README.md`, `diplomes/README.md`, `etudiants/README.md`, `formateurs/README.md`, `partenaires/README.md`, `plateforme/README.md`

**Livrables à produire :** exigences validées, contrat API/événement, schéma de données, règles métier, contrôles d'accès, tests, documentation d'exploitation et preuves de recette.

**État :** SPECIFICATION_ONLY / SCAFFOLD_ONLY tant que l'implémentation et sa validation ne sont pas prouvées.

## 47_FONDATION

**Mission :** Fondation : projets sociaux, éducation, santé, environnement, bénévolat et rapports d'impact.

**Dossiers recensés :** 7

- `benevoles/`
- `education/`
- `environnement/`
- `financement/`
- `projets_sociaux/`
- `rapports/`
- `sante/`

**Fichiers déjà présents (hors marqueurs) :** `README.md`, `SYSTEM_SPEC.yaml`, `benevoles/README.md`, `education/README.md`, `environnement/README.md`, `financement/README.md`, `projets_sociaux/README.md`, `rapports/README.md`, `sante/README.md`

**Livrables à produire :** exigences validées, contrat API/événement, schéma de données, règles métier, contrôles d'accès, tests, documentation d'exploitation et preuves de recette.

**État :** SPECIFICATION_ONLY / SCAFFOLD_ONLY tant que l'implémentation et sa validation ne sont pas prouvées.

## 48_PRESS_MEDIA

**Mission :** Presse & médias : communiqués, articles, interviews, médias, kit presse et contacts.

**Dossiers recensés :** 7

- `articles/`
- `communiques/`
- `contacts/`
- `interviews/`
- `kit_presse/`
- `photos/`
- `videos/`

**Fichiers déjà présents (hors marqueurs) :** `README.md`, `SYSTEM_SPEC.yaml`, `articles/README.md`, `communiques/README.md`, `contacts/README.md`, `interviews/README.md`, `kit_presse/README.md`, `photos/README.md`, `videos/README.md`

**Livrables à produire :** exigences validées, contrat API/événement, schéma de données, règles métier, contrôles d'accès, tests, documentation d'exploitation et preuves de recette.

**État :** SPECIFICATION_ONLY / SCAFFOLD_ONLY tant que l'implémentation et sa validation ne sont pas prouvées.

## 49_INVESTISSEURS

**Mission :** Investisseurs : pitch deck, états financiers, roadshow, term sheets, due diligence et rapports.

**Dossiers recensés :** 7

- `contacts/`
- `due_diligence/`
- `financials/`
- `pitch_deck/`
- `rapports/`
- `roadshow/`
- `term_sheets/`

**Fichiers déjà présents (hors marqueurs) :** `README.md`, `SYSTEM_SPEC.yaml`, `contacts/README.md`, `due_diligence/README.md`, `financials/README.md`, `pitch_deck/README.md`, `rapports/README.md`, `roadshow/README.md`, `term_sheets/README.md`

**Livrables à produire :** exigences validées, contrat API/événement, schéma de données, règles métier, contrôles d'accès, tests, documentation d'exploitation et preuves de recette.

**État :** SPECIFICATION_ONLY / SCAFFOLD_ONLY tant que l'implémentation et sa validation ne sont pas prouvées.

## 50_BOURSE_IPO

**Mission :** Bourse & IPO : préparation, audits, prospectus, rapports et relations investisseurs.

**Dossiers recensés :** 6

- `audits/`
- `gouvernance/`
- `preparation/`
- `prospectus/`
- `rapports_trimestriels/`
- `relations_investisseurs/`

**Fichiers déjà présents (hors marqueurs) :** `README.md`, `SYSTEM_SPEC.yaml`, `audits/README.md`, `gouvernance/README.md`, `preparation/README.md`, `prospectus/README.md`, `rapports_trimestriels/README.md`, `relations_investisseurs/README.md`

**Livrables à produire :** exigences validées, contrat API/événement, schéma de données, règles métier, contrôles d'accès, tests, documentation d'exploitation et preuves de recette.

**État :** SPECIFICATION_ONLY / SCAFFOLD_ONLY tant que l'implémentation et sa validation ne sont pas prouvées.

## 51_GOUVERNANCE

**Mission :** Gouvernance : conseil, comités, assemblées, statuts et rapports.

**Dossiers recensés :** 6

- `assemblee_generale/`
- `comite_audit/`
- `comite_ethique/`
- `conseil_administration/`
- `rapports_annuels/`
- `statuts/`

**Fichiers déjà présents (hors marqueurs) :** `README.md`, `SYSTEM_SPEC.yaml`, `assemblee_generale/README.md`, `comite_audit/README.md`, `comite_ethique/README.md`, `conseil_administration/README.md`, `rapports_annuels/README.md`, `statuts/README.md`

**Livrables à produire :** exigences validées, contrat API/événement, schéma de données, règles métier, contrôles d'accès, tests, documentation d'exploitation et preuves de recette.

**État :** SPECIFICATION_ONLY / SCAFFOLD_ONLY tant que l'implémentation et sa validation ne sont pas prouvées.

## 52_RSE_IMPACT

**Mission :** RSE & impact : environnement, social, gouvernance, ODD et certifications.

**Dossiers recensés :** 6

- `certifications/`
- `environnement/`
- `gouvernance/`
- `ods_onu/`
- `rapports/`
- `social/`

**Fichiers déjà présents (hors marqueurs) :** `README.md`, `SYSTEM_SPEC.yaml`, `certifications/README.md`, `environnement/README.md`, `gouvernance/README.md`, `ods_onu/README.md`, `rapports/README.md`, `social/README.md`

**Livrables à produire :** exigences validées, contrat API/événement, schéma de données, règles métier, contrôles d'accès, tests, documentation d'exploitation et preuves de recette.

**État :** SPECIFICATION_ONLY / SCAFFOLD_ONLY tant que l'implémentation et sa validation ne sont pas prouvées.

## 53_RISQUES

**Mission :** Risques : identification, évaluation, mitigation, assurance, crise et continuité.

**Dossiers recensés :** 6

- `assurance/`
- `continuite_activite/`
- `crises/`
- `evaluation/`
- `identification/`
- `mitigation/`

**Fichiers déjà présents (hors marqueurs) :** `README.md`, `SYSTEM_SPEC.yaml`, `assurance/README.md`, `continuite_activite/README.md`, `crises/README.md`, `evaluation/README.md`, `identification/README.md`, `mitigation/README.md`

**Livrables à produire :** exigences validées, contrat API/événement, schéma de données, règles métier, contrôles d'accès, tests, documentation d'exploitation et preuves de recette.

**État :** SPECIFICATION_ONLY / SCAFFOLD_ONLY tant que l'implémentation et sa validation ne sont pas prouvées.

## 54_FINANCE_AVANCEE

**Mission :** Finance avancée : levée de fonds, M&A, valorisation, modélisation, trésorerie et dérivés.

**Dossiers recensés :** 6

- `derivees/`
- `fusions_acquisitions/`
- `levee_fonds/`
- `modelisation/`
- `tresorerie_avancee/`
- `valuation/`

**Fichiers déjà présents (hors marqueurs) :** `README.md`, `SYSTEM_SPEC.yaml`, `derivees/README.md`, `fusions_acquisitions/README.md`, `levee_fonds/README.md`, `modelisation/README.md`, `tresorerie_avancee/README.md`, `valuation/README.md`

**Livrables à produire :** exigences validées, contrat API/événement, schéma de données, règles métier, contrôles d'accès, tests, documentation d'exploitation et preuves de recette.

**État :** SPECIFICATION_ONLY / SCAFFOLD_ONLY tant que l'implémentation et sa validation ne sont pas prouvées.

## 55_INNOVATION_LAB

**Mission :** Innovation Lab : prototypes, POC, veille, recherche, publications, startups internes et accélération.

**Dossiers recensés :** 8

- `accelerateur/`
- `partenariats_recherche/`
- `poc/`
- `prototypes/`
- `prototypes/nextgen-colab/`
- `prototypes/nextgen-kivy/`
- `startups_internes/`
- `veille/`

**Fichiers déjà présents (hors marqueurs) :** `README.md`, `SYSTEM_SPEC.yaml`, `accelerateur/README.md`, `partenariats_recherche/README.md`, `poc/README.md`, `prototypes/README.md`, `prototypes/nextgen-colab/README.md`, `prototypes/nextgen-colab/newfile.py`, `prototypes/nextgen-kivy/README.md`, `prototypes/nextgen-kivy/buildozer.spec`, `startups_internes/README.md`, `veille/README.md`

**Livrables à produire :** exigences validées, contrat API/événement, schéma de données, règles métier, contrôles d'accès, tests, documentation d'exploitation et preuves de recette.

**État :** SPECIFICATION_ONLY / SCAFFOLD_ONLY tant que l'implémentation et sa validation ne sont pas prouvées.