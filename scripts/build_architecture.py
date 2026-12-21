#!/usr/bin/env python3
"""Build the versioned AXIA architecture skeleton from the canonical 00-55 map."""

import os
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ARCHITECTURE = ROOT / "architecture"

SYSTEMS = {
    "00": ("QG_DIGITAL", ["direction", "kpis_temps_reel", "equipes", "reporting", "strategie", "communication_interne"]),
    "01": ("SYSTEME_EXPLOITATION_OS_KIMIA", ["1.1_KERNEL", "1.2_NEURONES_AGENTS", "1.3_CERVEAU", "1.4_BUS", "1.5_MEMOIRE", "1.6_SERVICES", "1.7_API_SYSTEME"]),
    "02": ("ADMINISTRATION", ["2.1_RESSOURCES_HUMAINES", "2.2_BUSINESS_STRATEGIE", "2.3_COMMERCIAL_INTERNATIONAL", "2.4_COMMUNICATION", "2.5_DROIT_ENTREPRISE", "2.6_GESTION_PRODUIT", "2.7_COMMERCIAL_ACHATS", "2.8_OPERATION_EXPLOITATION", "2.9_FINANCE", "2.10_INFORMATIQUE_DOCUMENTATION", "2.11_INSPECTION_MAINTENANCE"]),
    "03": ("BUSINESS_ET_REVENUS", ["3.1_MOBILE_MONEY", "3.2_CARTES_BANCAIRES", "3.3_CRYPTO", "3.4_BANQUE_DIGITALE", "3.5_MONETISATION"]),
    "04": ("APPLICATIONS", ["4.1_MOBILE", "4.2_WEB_APPS", "4.3_DESKTOP"]),
    "05": ("SITES_INTERNET", ["site_vitrine", "portail_b2b", "marketplace", "blog", "documentation", "landing_pages", "ecommerce"]),
    "06": ("SYSTEMES_IA", ["6.1_KIMIA_LLM", "6.2_KIMIA_VISION", "6.3_KIMIA_AGENT", "6.4_SANDRA", "6.5_MODULES_AXIA"]),
    "07": ("SECURITE_GLOBALE", ["7.1_COUCHES", "7.2_CRYPTAGE", "7.3_CHAOS_SHIELD", "7.4_COMPLIANCE", "7.5"]),
    "08": ("INFRASTRUCTURE", ["docker", "kubernetes", "terraform", "ci_cd", "monitoring", "databases", "ansible", "pulumi", "vault", "service_mesh", "load_balancer", "cdn", "dns", "ssl"]),
    "09": ("DATA_ANALYTICS", ["collecte", "analyse", "dashboards", "ia_predictive", "data_warehouse", "data_lake", "etl_pipelines", "data_governance", "ml_ops", "business_intelligence"]),
    "10": ("PARTENAIRES_B2B", ["banques", "telecoms", "gouvernements", "entreprises"]),
    "11": ("LEGAL_CONFORMITE", ["rgpd", "bceao", "centif", "contrats", "propriete_intellectuelle"]),
    "12": ("DOCUMENTATION", ["architecture", "api", "neurones", "securite", "monetisation", "roadmap", "diagrammes"]),
    "13": ("TESTS_QA", ["unitaires", "integration", "E2E", "securite", "charge"]),
    "14": ("SCRIPTS", ["setup", "install", "deploy", "backup", "restore", "benchmark", "clean"]),
    "15": ("CONFIG", ["environments", "secrets", "features", "limits", "pays", "langues", "api_keys", "theme"]),
    "16": ("WORKFLOWS", ["onboarding", "kyc", "credit", "fraud", "payment", "trading", "remboursement", "support", "validation", "notification"]),
    "17": ("NOTIFICATIONS", ["email", "sms", "push", "whatsapp", "in_app", "webhook", "templates"]),
    "18": ("QUEUES", ["rabbitmq", "kafka", "redis_queue", "celery", "producers", "consumers", "dead_letter"]),
    "19": ("STORAGE", ["local", "s3", "gcs", "azure", "cdn", "media", "temp"]),
    "20": ("LOGS", ["app", "access", "audit", "security", "performance", "errors", "rotation", "archive"]),
    "21": ("TEMPLATES", ["emails", "sms", "pdf", "documents", "reports", "notifications", "legal"]),
    "22": ("SEARCH", ["elasticsearch", "meilisearch", "algolia", "indexing", "queries"]),
    "23": ("BILLING", ["invoices", "taxes", "abonnements", "paiement", "relances", "refunds", "rapports"]),
    "24": ("SUPPORT", ["tickets", "chatbot", "faq", "live_chat", "email_support", "phone", "escalade"]),
    "25": ("EDUCATION", ["cours", "certifications", "quiz", "videos", "examens", "etudiants", "formateurs"]),
    "26": ("PROJETS", ["kanban", "sprints", "taches", "gantt", "equipes", "rapports"]),
    "27": ("ANALYTICS_ADV", ["cohortes", "funnel", "retention", "ab_testing", "attribution", "predictions", "rapports"]),
    "28": ("PARTENAIRES_EXT", ["assurances", "immobilier", "ecommerce", "transport", "education", "sante", "agriculture", "energie"]),
    "29": ("API_GATEWAY", ["routes", "middleware", "auth", "rate_limit", "logs", "monitoring"]),
    "30": ("MICROSERVICES", ["auth", "user", "wallet", "payment", "notification", "ai", "security", "analytics", "document", "search"]),
    "31": ("EVENTS", ["event_bus", "event_store", "handlers", "sagas", "projections", "snapshots"]),
    "32": ("CACHE", ["redis", "memcached", "local", "cdn", "strategies"]),
    "33": ("REPORTING", ["finance", "rh", "commercial", "technique", "securite", "legal", "direction"]),
    "34": ("INTEGRATIONS", ["mtn", "wave", "orange", "moov", "airtel", "mpesa", "stripe", "paypal", "sendgrid", "twilio", "firebase", "aws", "gcp", "azure"]),
    "35": ("SDK", ["python", "javascript", "java", "php", "go", "rust", "swift", "kotlin", "docs", "examples"]),
    "36": ("CLI", ["commands", "templates", "tests", "docs"]),
    "37": ("PLUGINS", ["officiels", "communautaires", "marketplace", "sdk", "docs"]),
    "38": ("MARKETPLACE", ["apps", "themes", "plugins", "api", "paiement", "reviews"]),
    "39": ("LOCALISATION", ["fr", "en", "dioula", "wolof", "haoussa", "swahili", "arabe", "traductions"]),
    "40": ("ACCESSIBILITE", ["wcag", "audio", "braille", "langue_signes", "tests"]),
    "41": ("DEVOPS_AVANCE", ["ansible", "pulumi", "vault", "service_mesh", "chaos_engineering", "gitops"]),
    "42": ("OBSERVABILITE", ["traces", "metrics", "logs", "profiling", "rum", "synthetic"]),
    "43": ("COMPLIANCE_AVANCEE", ["gdpr", "pci_dss", "iso27001", "soc2", "bceao", "centif", "ohada", "audits"]),
    "44": ("RECHERCHE_RD", ["ia_quantique", "blockchain", "neuromorphique", "biotech", "energie", "publications", "brevets"]),
    "45": ("INCUBATEUR", ["startups", "mentors", "financement", "formation", "demo_day", "portfolio"]),
    "46": ("ACADEMY", ["cours", "certifications", "formateurs", "etudiants", "partenaires", "diplomes", "plateforme"]),
    "47": ("FONDATION", ["projets_sociaux", "education", "sante", "environnement", "financement", "benevoles", "rapports"]),
    "48": ("PRESS_MEDIA", ["communiques", "articles", "interviews", "videos", "photos", "kit_presse", "contacts"]),
    "49": ("INVESTISSEURS", ["pitch_deck", "financials", "roadshow", "term_sheets", "due_diligence", "rapports", "contacts"]),
    "50": ("BOURSE_IPO", ["preparation", "audits", "prospectus", "relations_investisseurs", "rapports_trimestriels", "gouvernance"]),
    "51": ("GOUVERNANCE", ["conseil_administration", "comite_audit", "comite_ethique", "assemblee_generale", "statuts", "rapports_annuels"]),
    "52": ("RSE_IMPACT", ["environnement", "social", "gouvernance", "rapports", "certifications", "ods_onu"]),
    "53": ("RISQUES", ["identification", "evaluation", "mitigation", "assurance", "crises", "continuite_activite"]),
    "54": ("FINANCE_AVANCEE", ["levee_fonds", "fusions_acquisitions", "valuation", "modelisation", "tresorerie_avancee", "derivees"]),
    "55": ("INNOVATION_LAB", ["prototypes", "poc", "veille", "partenariats_recherche", "startups_internes", "accelerateur", "registre_composants"]),
}

NESTED = {
    "00_QG_DIGITAL/direction": ["pdg", "cto", "caio", "cfo", "coo"],
    "00_QG_DIGITAL/kpis_temps_reel": ["revenus_journaliers", "utilisateurs_actifs", "transactions", "churn_rate", "cac_ltv", "marge_nette"],
    "00_QG_DIGITAL/equipes": ["equipe_dev", "equipe_ia", "equipe_securite", "equipe_marketing", "equipe_support", "equipe_finance"],
    "00_QG_DIGITAL/reporting": ["rapport_hebdo", "rapport_mensuel", "rapport_trimestriel", "rapport_annuel", "audit_interne"],
    "00_QG_DIGITAL/strategie": ["roadmap_2026", "roadmap_2027", "objectifs_trimestriels", "analyse_concurrence", "veille_technologique"],
    "00_QG_DIGITAL/communication_interne": ["annonces", "newsletter", "reunions"],
    "01_SYSTEME_EXPLOITATION_OS_KIMIA/1.2_NEURONES_AGENTS": ["base", "neurone_mem", "neurone_flux", "neurone_ia", "neurone_decision", "neurone_securite", "neurone_communication", "neurone_validation", "neurone_app", "neurone_cnk", "neurone_hks", "neurone_cnk_ia", "neurone_cnk_flux", "neurone_cnk_enigma", "neurone_cnk_protocol", "neurone_cnk_api", "neurone_cnk_sync", "neurone_cnk_securite", "registre"],
    "01_SYSTEME_EXPLOITATION_OS_KIMIA/1.3_CERVEAU": ["cerveau", "sandra", "synapse", "lobes"],
    "01_SYSTEME_EXPLOITATION_OS_KIMIA/1.3_CERVEAU/lobes": ["frontal", "temporal", "parietal", "occipital", "limbique", "central"],
    "01_SYSTEME_EXPLOITATION_OS_KIMIA/1.4_BUS": ["bus", "segment_flux", "segment_commande", "segment_memoire", "segment_securite", "protocole", "routage", "queue"],
    "01_SYSTEME_EXPLOITATION_OS_KIMIA/1.5_MEMOIRE": ["court_terme", "long_terme", "vectorielle", "cache", "index"],
    "01_SYSTEME_EXPLOITATION_OS_KIMIA/1.6_SERVICES": ["service_fichiers", "service_reseau", "service_utilisateurs", "service_logs", "service_config"],
    "02_ADMINISTRATION/2.1_RESSOURCES_HUMAINES": ["administration_rh", "paie_remuneration", "droit_social", "developpement_rh", "recrutement", "direction_rh", "secretariat"],
    "02_ADMINISTRATION/2.1_RESSOURCES_HUMAINES/paie_remuneration": ["paie", "remuneration_poste", "epargne_salariale", "mutuelle", "compensations_benefices"],
    "02_ADMINISTRATION/2.1_RESSOURCES_HUMAINES/developpement_rh": ["mobilite", "formation", "gestion_carriere", "animation"],
    "03_BUSINESS_ET_REVENUS/3.1_MOBILE_MONEY": ["mtn_momo", "wave", "orange_money", "moov_money", "airtel_money", "mpesa"],
    "03_BUSINESS_ET_REVENUS/3.2_CARTES_BANCAIRES": ["visa", "mastercard", "carte_virtuelle"],
    "03_BUSINESS_ET_REVENUS/3.3_CRYPTO": ["bitcoin", "ethereum", "usdt", "brvm"],
    "03_BUSINESS_ET_REVENUS/3.4_BANQUE_DIGITALE": ["comptes", "virements", "prets", "epargne"],
    "03_BUSINESS_ET_REVENUS/3.5_MONETISATION": ["frais_transaction", "abonnements", "commissions", "publicites", "licences_api", "interets"],
    "04_APPLICATIONS/4.1_MOBILE": ["axia_wallet", "axia_trading", "axia_credit", "axia_kyc", "axia_ecommerce", "axia_delivery", "axia_social"],
    "04_APPLICATIONS/4.2_WEB_APPS": ["admin_dashboard", "erp_web", "crm_web", "analytics_web", "support_web"],
    "04_APPLICATIONS/4.3_DESKTOP": ["axia_desktop", "axia_admin_desktop"],
    "06_SYSTEMES_IA/6.1_KIMIA_LLM": ["models", "training", "inference", "api", "rag", "prompts", "evaluation", "utils"],
    "06_SYSTEMES_IA/6.1_KIMIA_LLM/models": ["base", "fine_tuned", "quantized", "lora_adapters", "embeddings", "tokenizers", "checkpoints"],
    "06_SYSTEMES_IA/6.2_KIMIA_VISION": ["classification", "detection", "segmentation", "ocr", "face_recognition", "document_analysis"],
    "06_SYSTEMES_IA/6.3_KIMIA_AGENT": ["core", "agents", "tools", "memory", "orchestrator"],
    "06_SYSTEMES_IA/6.3_KIMIA_AGENT/agents": ["trading", "credit", "support", "vente", "fraude", "kyc"],
    "06_SYSTEMES_IA/6.4_SANDRA": ["superviseur", "coordinateur", "arbitre", "defensive", "offensive", "analytics", "rapports", "logs"],
    "06_SYSTEMES_IA/6.5_MODULES_AXIA": ["credit", "fraud", "kyc", "advisor", "aml", "market", "ops", "sandra_module"],
    "07_SECURITE_GLOBALE/7.1_COUCHES": ["post_quantique", "zero_trust", "sandra_defensive", "honeypots", "comportementale", "side_channel", "anti_timing", "memory_protection", "hsm", "canary", "ddos", "merkle", "session_binding", "dead_man"],
    "07_SECURITE_GLOBALE/7.2_CRYPTAGE": ["aes256", "rsa", "ed25519", "kyber", "dilithium"],
    "07_SECURITE_GLOBALE/7.3_CHAOS_SHIELD": ["shield", "mutator", "anomaly"],
    "07_SECURITE_GLOBALE/7.4_COMPLIANCE": ["rgpd", "bceao", "centif", "pci_dss"],
}

IMPLEMENTATION = {
    "00": ("Documentation", "Pilotage QG et KPI en fichiers opérationnels non identifiés dans le dépôt."),
    "01": ("Partiel", "Noyau KIMIA local, registre d'agents, bus d'événements en mémoire, mémoire volatile et supervision SANDRA initiale."),
    "02": ("Structure seulement", "Les départements RH, finance et administration sont au stade de l'arborescence/documentation."),
    "03": ("Documentation", "Produits et hypothèses financiers décrits ; aucun mouvement financier réel ni connecteur de paiement n'est implémenté."),
    "04": ("Structure seulement", "Les applications ont des dossiers et README ; les interfaces ne sont pas encore connectées au backend."),
    "05": ("Structure seulement", "Les sites et vitrines sont décrits, sans application web fonctionnelle identifiée."),
    "06": ("Partiel", "Registre explicite d'agents et adaptateur Gemini configurable ; aucun LLM AXIA entraîné, vision ou agent autonome n'est livré."),
    "07": ("Partiel", "Authentification JWT et permissions RBAC initiales sont implémentées ; intégration OIDC, RLS et conformité restent à faire."),
    "08": ("Partiel", "Docker Compose et image API de développement existent ; les dossiers Kubernetes/Terraform ne sont que documentaires."),
    "09": ("Structure seulement", "Aucun pipeline data, entrepôt ou tableau de bord analytique opérationnel identifié."),
    "10": ("Structure seulement", "Aucun connecteur partenaire B2B opérationnel identifié."),
    "11": ("Documentation", "Les exigences et licences visées sont documentées ; aucune licence n'est déclarée acquise."),
    "12": ("Partiel", "Architecture, état réel, registre, parcours et documents de référence sont versionnés."),
    "13": ("Partiel", "Tests backend unitaires, API et intégration PostgreSQL sont présents ; couverture E2E/sécurité/charge non réalisée."),
    "14": ("Partiel", "Sauvegarde/restauration DB et génération de l'arborescence sont disponibles ; les déploiements ne le sont pas."),
    "15": ("Partiel", "Configuration backend et exemples d'environnement présents ; les secrets de production ne sont pas configurés."),
    "16": ("Structure seulement", "Aucun orchestrateur de parcours métier identifié."),
    "17": ("Structure seulement", "Les dossiers notifications existent ; aucun fournisseur/canal opérationnel identifié."),
    "18": ("Structure seulement", "Aucune file persistante ou infrastructure de queue implémentée."),
    "19": ("Structure seulement", "Aucun stockage objet ou service de fichiers opérationnel identifié."),
    "20": ("Partiel", "Événements d'audit persistés et route API protégée ; pas de plateforme de logs centralisée."),
    "21": ("Structure seulement", "Aucun moteur de rendu de modèles ou catalogue de templates implémenté."),
    "22": ("Structure seulement", "Le service de recherche est un emplacement documentaire, sans moteur connecté identifié."),
    "23": ("Structure seulement", "Aucun moteur de facturation ou paiement implémenté."),
    "24": ("Structure seulement", "Aucun système de tickets/support opérationnel identifié."),
    "25": ("Documentation", "L'Academy est décrite dans le parcours client, sans plateforme de cours implémentée."),
    "26": ("Structure seulement", "Aucun outil de gestion de projets intégré identifié."),
    "27": ("Structure seulement", "Aucun pipeline de cohortes, funnel ou expérimentation identifié."),
    "28": ("Structure seulement", "Les catégories partenaires sont répertoriées ; aucune intégration métier correspondante n'est validée."),
    "29": ("Partiel", "L'API FastAPI versionnée existe dans le backend ; aucune passerelle dédiée avec rate limiting/monitoring complet."),
    "30": ("Partiel", "Le backend modulaire contient des fonctions de base ; il s'agit d'un service applicatif, pas d'une suite de microservices déployés."),
    "31": ("Partiel", "Bus d'événements local au processus ; pas d'event store, de sagas ni de transport distribué."),
    "32": ("Structure seulement", "Aucun cache dédié n'est connecté ; la mémoire de travail volatile ne constitue pas un cache partagé."),
    "33": ("Structure seulement", "Aucun moteur de rapports opérationnel identifié."),
    "34": ("Partiel", "Adaptateur Gemini configurable uniquement ; aucun prestataire Mobile Money, bancaire ou paiement réel connecté."),
    "35": ("Structure seulement", "Des dossiers SDK sont présents, sans bibliothèques publiées ou exemples d'intégration identifiés."),
    "36": ("Structure seulement", "Aucune CLI AXIA implémentée."),
    "37": ("Structure seulement", "Aucun système de plugins AXIA implémenté."),
    "38": ("Documentation", "AXIA Market est décrit dans le parcours client ; aucun site ou moteur marketplace opérationnel identifié."),
    "39": ("Structure seulement", "Aucun système de traduction/localisation opérationnel identifié."),
    "40": ("Structure seulement", "Aucun dispositif d'accessibilité dédié ni tests WCAG identifiés."),
    "41": ("Structure seulement", "Dossiers d'infrastructure avancée présents dans les plans, sans configuration opérationnelle."),
    "42": ("Structure seulement", "Dossiers d'observabilité présents ; aucune stack de métriques/traces configurée dans le dépôt."),
    "43": ("Documentation", "Politiques et exigences de conformité sont documentées ; aucune certification n'est revendiquée."),
    "44": ("Documentation", "Pistes de recherche décrites, sans prototypes scientifiques livrés dans cette arborescence."),
    "45": ("Structure seulement", "Aucun programme d'incubateur implémenté."),
    "46": ("Documentation", "Cours et certifications sont décrits dans le parcours client ; aucune plateforme Academy implémentée."),
    "47": ("Structure seulement", "Aucun programme ou système de fondation implémenté."),
    "48": ("Structure seulement", "Aucun portail média ou gestion éditoriale implémenté."),
    "49": ("Documentation", "Éléments d'investissement décrits dans des documents de travail, non validés comme résultats."),
    "50": ("Structure seulement", "Aucun processus de préparation IPO implémenté."),
    "51": ("Documentation", "Gouvernance résumée dans des modèles juridiques non signés, à valider."),
    "52": ("Structure seulement", "Aucun système de reporting RSE ou certification implémenté."),
    "53": ("Documentation", "Modèles de risques et threat models documentés ; aucun dispositif complet de gestion de crise."),
    "54": ("Documentation", "Hypothèses de finance avancée dans les documents business, sans outils métier implémentés."),
    "55": ("Partiel", "AXIA Lab dispose d'un registre de composants protégé par API et PostgreSQL ; interface et exécution isolée non livrées."),
}

SOURCES = {
    "00": ["docs/STATUS-REAL.md", "docs/AXIA-JURIDIQUE-BUSINESS.md"],
    "01": ["backend/app/core/kernel.py", "backend/app/core/agents.py", "backend/app/core/events.py", "backend/app/core/memory.py", "backend/app/core/sandra.py", "backend/tests/test_kernel.py", "backend/tests/test_memory_events.py"],
    "04": ["apps/README.md", "apps/mobile/README.md", "apps/axia-catalogue/README.md", "apps/axia-console/README.md", "apps/axia-console-dev/README.md"],
    "06": ["backend/app/core/agent_catalog.py", "backend/app/core/gemini.py", "backend/tests/test_agent_api.py"],
    "07": ["backend/app/core/authentication.py", "backend/app/core/authorization.py", "backend/tests/test_authorization.py", "security/policies/README.md"],
    "08": ["docker-compose.yml", "backend/Dockerfile", "infra/docker/README.md", "infra/kubernetes/README.md", "infra/terraform/README.md"],
    "11": ["docs/AXIA-JURIDIQUE-BUSINESS.md", "security/compliance/README.md"],
    "12": ["docs/ARCHITECTURE.md", "docs/PLATFORM-REGISTRY.md", "docs/STATUS-REAL.md", "docs/AXIA-ARBORESCENCE-DETAILLEE.md", "docs/AXIA-PARCOURS-CLIENT.md", "docs/AXIA-CODE-EXISTANT.md"],
    "13": ["backend/tests/test_api.py", "backend/tests/test_authorization.py", "backend/tests/test_db_integration.py", "backend/tests/test_kernel.py", "backend/tests/test_memory_events.py", "backend/tests/test_lab_api.py", ".github/workflows/backend-tests.yml"],
    "14": ["scripts/db-backup.sh", "scripts/db-restore.sh", "scripts/build_architecture.py"],
    "15": [".env.example", "backend/app/config.py", "packages/config/README.md"],
    "20": ["backend/app/main.py", "backend/app/db.py", "database/migrations/0002_runtime.sql"],
    "29": ["backend/app/main.py", "backend/app/config.py", "services/api-gateway/README.md"],
    "30": ["backend/app/main.py", "backend/app/db.py", "services/README.md"],
    "31": ["backend/app/core/events.py", "backend/tests/test_memory_events.py"],
    "34": ["backend/app/core/gemini.py"],
    "44": ["docs/AXIA-ARBORESCENCE-DETAILLEE.md"],
    "25": ["docs/AXIA-PARCOURS-CLIENT.md"],
    "38": ["docs/AXIA-PARCOURS-CLIENT.md", "docs/AXIA-PLATEFORMES-MP01-MP20.md"],
    "46": ["docs/AXIA-PARCOURS-CLIENT.md"],
    "42": ["observability/README.md", "observability/alerts/README.md", "observability/dashboards/README.md"],
    "43": ["security/compliance/README.md", "security/policies/README.md", "security/threat-models/README.md"],
    "49": ["docs/AXIA-JURIDIQUE-BUSINESS.md"],
    "51": ["docs/AXIA-JURIDIQUE-BUSINESS.md"],
    "53": ["security/threat-models/README.md", "docs/STATUS-REAL.md"],
    "55": ["backend/app/main.py", "backend/app/db.py", "database/migrations/0002_runtime.sql", "backend/tests/test_lab_api.py"],
}

MODULE_SOURCES = {
    "01/1.1_KERNEL": ["backend/app/core/kernel.py", "backend/tests/test_kernel.py"],
    "01/1.2_NEURONES_AGENTS": ["backend/app/core/agents.py", "backend/app/core/agent_catalog.py", "backend/tests/test_agent_api.py"],
    "01/1.3_CERVEAU": ["backend/app/core/sandra.py"],
    "01/1.4_BUS": ["backend/app/core/events.py", "backend/tests/test_memory_events.py"],
    "01/1.5_MEMOIRE": ["backend/app/core/memory.py", "backend/tests/test_memory_events.py"],
    "01/1.7_API_SYSTEME": ["backend/app/main.py", "backend/tests/test_api.py"],
    "04/4.1_MOBILE": ["apps/mobile/README.md"],
    "04/4.2_WEB_APPS": ["apps/axia-console/README.md", "apps/axia-console-dev/README.md"],
    "04/4.3_DESKTOP": ["apps/README.md"],
    "06/6.3_KIMIA_AGENT": ["backend/app/core/agent_catalog.py", "backend/tests/test_agent_api.py"],
    "06/6.4_SANDRA": ["backend/app/core/sandra.py"],
    "07/7.4_COMPLIANCE": ["security/compliance/README.md"],
    "03/3.1_MOBILE_MONEY": ["docs/AXIA-PARCOURS-CLIENT.md", "docs/AXIA-PLATEFORMES-MP01-MP20.md"],
    "03/3.2_CARTES_BANCAIRES": ["docs/AXIA-PARCOURS-CLIENT.md", "docs/AXIA-PLATEFORMES-MP01-MP20.md"],
    "03/3.3_CRYPTO": ["docs/AXIA-PARCOURS-CLIENT.md", "docs/AXIA-PLATEFORMES-MP01-MP20.md"],
    "03/3.4_BANQUE_DIGITALE": ["docs/AXIA-PARCOURS-CLIENT.md"],
    "03/3.5_MONETISATION": ["docs/AXIA-PARCOURS-CLIENT.md"],
    "08/databases": ["database/migrations/0001_core.sql", "database/migrations/0002_runtime.sql", "database/seeds/0001_platforms.sql"],
    "08/docker": ["docker-compose.yml", "backend/Dockerfile"],
    "12/architecture": ["docs/ARCHITECTURE.md", "docs/REPOSITORY-TREE.md"],
    "12/api": ["backend/app/main.py", "docs/PLATFORM-REGISTRY.md"],
    "13/unitaires": ["backend/tests/test_kernel.py", "backend/tests/test_memory_events.py"],
    "13/integration": ["backend/tests/test_db_integration.py"],
    "13/securite": ["backend/tests/test_authorization.py"],
    "14/backup": ["scripts/db-backup.sh", "scripts/db-restore.sh"],
    "20/audit": ["backend/app/main.py", "backend/app/db.py", "database/migrations/0002_runtime.sql"],
    "29/routes": ["backend/app/main.py"],
    "29/auth": ["backend/app/core/authentication.py", "backend/app/core/authorization.py"],
    "31/event_bus": ["backend/app/core/events.py"],
    "25/cours": ["docs/AXIA-PARCOURS-CLIENT.md"],
    "38/apps": ["docs/AXIA-PARCOURS-CLIENT.md", "docs/AXIA-PLATEFORMES-MP01-MP20.md"],
    "46/plateforme": ["docs/AXIA-PARCOURS-CLIENT.md"],
    "55/registre_composants": ["backend/app/main.py", "backend/app/db.py", "database/migrations/0002_runtime.sql", "backend/tests/test_lab_api.py"],
}

MODULE_STATUS = {
    "04/4.1_MOBILE": ("Structure seulement", "Seul le README de l'application est présent ; aucun code mobile fonctionnel n'est identifié."),
    "04/4.2_WEB_APPS": ("Structure seulement", "Les espaces web ont des README de cadrage ; les interfaces ne sont pas livrées."),
    "04/4.3_DESKTOP": ("Structure seulement", "Aucune application desktop n'est implémentée."),
    "06/6.1_KIMIA_LLM": ("Structure seulement", "Aucun modèle AXIA entraîné ou pipeline d'inférence LLM propre n'est livré."),
    "06/6.2_KIMIA_VISION": ("Structure seulement", "Aucun pipeline de vision par ordinateur n'est livré."),
    "06/6.3_KIMIA_AGENT": ("Partiel", "Registre explicite et route d'agent existent ; exécution facultative via fournisseur externe, sans autonomie ni accès direct à GitHub."),
    "06/6.4_SANDRA": ("Partiel", "Superviseur local déterministe ; pas de modèle IA connecté."),
    "06/6.5_MODULES_AXIA": ("Structure seulement", "Aucun module métier IA listé n'est implémenté comme service."),
    "03/3.1_MOBILE_MONEY": ("Documentation", "Les fournisseurs sont mentionnés dans les documents ; aucun connecteur de paiement réel n'est raccordé."),
    "03/3.2_CARTES_BANCAIRES": ("Documentation", "Les cartes sont décrites dans les documents ; aucun émetteur ou processeur n'est connecté."),
    "03/3.3_CRYPTO": ("Documentation", "Les actifs et parcours sont décrits ; aucun service d'échange connecté n'est livré."),
    "03/3.4_BANQUE_DIGITALE": ("Documentation", "Comptes, virements, prêts et épargne sont des périmètres prévus, non des services opérationnels."),
    "03/3.5_MONETISATION": ("Documentation", "Tarifs et revenus sont des hypothèses des documents, pas une facturation opérationnelle."),
    "07/7.4_COMPLIANCE": ("Documentation", "Les répertoires décrivent les exigences ; aucune licence ou certification n'est déclarée acquise."),
    "25/cours": ("Documentation", "Le parcours client décrit les cours ; aucune plateforme d'apprentissage n'est livrée."),
    "38/apps": ("Documentation", "La marketplace est décrite dans les documents ; aucun catalogue applicatif opérationnel n'est livré."),
    "46/plateforme": ("Documentation", "L'Academy est décrite dans les documents ; aucune plateforme de cours opérationnelle n'est livrée."),
    "08/docker": ("Partiel", "Compose et image de développement existent ; cela ne constitue pas un déploiement de production."),
    "08/kubernetes": ("Structure seulement", "README de cadrage uniquement ; aucun manifeste de déploiement opérationnel identifié."),
    "08/terraform": ("Structure seulement", "README de cadrage uniquement ; aucune infrastructure Terraform opérationnelle identifiée."),
    "12/architecture": ("Documentation", "Documentation d'architecture versionnée ; ce n'est pas une architecture entièrement réalisée."),
    "12/api": ("Partiel", "API FastAPI et registre des plateformes livrés dans le backend."),
    "13/unitaires": ("Partiel", "Tests unitaires présents pour noyau, mémoire et événements."),
    "13/integration": ("Partiel", "Tests d'intégration PostgreSQL présents."),
    "13/securite": ("Partiel", "Tests d'autorisation présents ; ils ne remplacent pas un audit de sécurité."),
    "14/backup": ("Partiel", "Scripts de sauvegarde/restauration versionnés ; exécution de production à configurer."),
    "20/audit": ("Partiel", "Événements d'audit persistés et route protégée ; pas de SIEM ni centralisation de logs."),
    "29/routes": ("Partiel", "Routes API versionnées présentes dans le backend."),
    "29/auth": ("Partiel", "Validation JWT et permissions RBAC initiales ; fournisseur OIDC réel non raccordé."),
    "31/event_bus": ("Partiel", "Bus d'événements en mémoire, limité à une instance."),
    "55/registre_composants": ("Partiel", "Registre persistant AXIA Lab ; ni interface de laboratoire ni exécution sandboxée."),
}


def repo_link(readme: Path, source: str) -> str:
    target = ROOT / source
    if not target.exists():
        raise FileNotFoundError(f"Implementation reference does not exist: {source}")
    relative = Path(os.path.relpath(target, readme.parent))
    return f"[`{source}`]({relative.as_posix()})"


def write_readme(
    path: Path,
    title: str,
    children: list[str] | None = None,
    status: str | None = None,
    details: str | None = None,
    sources: list[str] | None = None,
) -> None:
    path.mkdir(parents=True, exist_ok=True)
    lines = [
        f"# {title}",
        "",
    ]
    if status:
        lines.extend([f"**Statut : {status}.** {details or ''}", ""])
    else:
        lines.extend([
            "**Statut : structure de référence.** Ce dossier décrit un périmètre prévu, pas une preuve d'implémentation.",
            "",
        ])
    if sources:
        lines.extend(["## Chemins existants dans le dépôt", ""])
        lines.extend(f"- {repo_link(path / 'README.md', source)}" for source in sources)
        lines.append("")
    elif status:
        lines.extend(["Aucun fichier d'implémentation directement rattaché à ce périmètre n'a été identifié.", ""])
    if children:
        lines.extend(["## Modules", ""])
        for child in children:
            lines.append(f"- [`{child}/`](./{child}/README.md)")
        lines.append("")
    (path / "README.md").write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    ARCHITECTURE.mkdir(parents=True, exist_ok=True)
    index = [
        "# AXIA — Arborescence et état d'avancement 00–55",
        "",
        "Chaque système renvoie vers son dossier et les chemins réels du dépôt déjà associés.",
        "Les statuts distinguent le code réellement présent des structures/documentations seules.",
        "",
        "| Code | Système | Statut | Documentation |",
        "| --- | --- | --- | --- |",
    ]
    for number, (name, _) in SYSTEMS.items():
        status, _ = IMPLEMENTATION[number]
        index.append(f"| {number} | {name} | {status} | [`README.md`](./{number}_{name}/README.md) |")
    index.extend(["", "Les chemins indiqués dans les README système sont des liens relatifs vérifiés vers le dépôt.", ""])
    (ARCHITECTURE / "README.md").write_text("\n".join(index), encoding="utf-8")

    for number, (name, children) in SYSTEMS.items():
        system = ARCHITECTURE / f"{number}_{name}"
        status, details = IMPLEMENTATION[number]
        sources = SOURCES.get(number, [])
        write_readme(system, f"{number} — {name}", children, status, details, sources)
        for child in children:
            key = f"{number}/{child}"
            module_sources = MODULE_SOURCES.get(key)
            module_status, module_details = MODULE_STATUS.get(
                key,
                (
                    "Structure seulement",
                    "Aucune réalisation spécifique à ce sous-module n'est identifiée.",
                ),
            )
            write_readme(
                system / child,
                f"{number} — {name} / {child}",
                status=module_status,
                details=module_details,
                sources=module_sources,
            )

    for relative, children in NESTED.items():
        node = ARCHITECTURE / relative
        title = " / ".join(relative.split("/"))
        system_number = relative.split("_", maxsplit=1)[0]
        module_key = f"{system_number}/{relative.split('/')[-1]}"
        sources = MODULE_SOURCES.get(module_key)
        module_status, module_details = MODULE_STATUS.get(
            module_key,
            (
                IMPLEMENTATION[system_number][0] if sources else "Structure seulement",
                "Chemins associés à ce périmètre ; voir les limites décrites dans le README du système."
                if sources
                else "Aucun fichier d'implémentation directement associé à ce sous-module n'a été identifié.",
            ),
        )
        write_readme(
            node,
            title,
            children,
            status=module_status,
            details=module_details,
            sources=sources,
        )
        for child in children:
            write_readme(
                node / child,
                f"{title} / {child}",
                status="Structure seulement",
                details="Aucun fichier d'implémentation directement associé à ce sous-module n'a été identifié.",
            )

    print(f"Architecture créée : {len(SYSTEMS)} systèmes dans {ARCHITECTURE}")


if __name__ == "__main__":
    main()
