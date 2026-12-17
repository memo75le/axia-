#!/usr/bin/env python3
"""Create the AXIA_IMPERIUM_KIMIA_GLOBAL repository skeleton."""

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SYST = ROOT / "AXIA_IMPERIUM_KIMIA_GLOBAL"

systems = {
    "00_QG_DIGITAL": {
        "direction": ["pdg.py", "cto.py", "caio.py", "cfo.py", "coo.py"],
        "kpis_temps_reel": ["revenus_journaliers.py", "utilisateurs_actifs.py", "transactions.py", "churn_rate.py", "cac_ltv.py", "marge_nette.py"],
        "equipes": ["equipe_dev.py", "equipe_ia.py", "equipe_securite.py", "equipe_marketing.py", "equipe_support.py", "equipe_finance.py"],
        "reporting": ["rapport_hebdo.py", "rapport_mensuel.py", "rapport_trimestriel.py", "rapport_annuel.py", "audit_interne.py"],
        "strategie": ["roadmap_2026.py", "roadmap_2027.py", "objectifs_trimestriels.py", "analyse_concurrence.py", "veille_technologique.py"],
        "communication_interne": ["annonces.py", "newsletter.py", "reunions.py"],
    },
    "01_SYSTEME_EXPLOITATION": {
        "1.1_KERNEL": ["noyau.py", "processus.py", "ordonnanceur.py", "memoire_virtuelle.py", "signaux.py", "ipc.py", "watchdog.py"],
        "1.2_NEURONES_AGENTS": ["base.py", "neurone_mem.py", "neurone_flux.py", "neurone_ia.py", "neurone_decision.py", "neurone_securite.py", "neurone_communication.py", "neurone_validation.py", "neurone_app.py", "neurone_cnk.py", "neurone_hks.py", "neurone_hks_I.py", "neurone_hks_II.py", "neurone_hks_III.py", "neurone_hks_core.py", "neurone_cnk_ia.py", "neurone_cnk_flux.py", "neurone_cnk_enigma.py", "neurone_cnk_protocol.py", "neurone_cnk_api.py", "neurone_cnk_sync.py", "neurone_cnk_securite.py", "registre.py"],
        "1.3_CERVEAU": ["cerveau.py", "sandra.py", "synapse.py", "lobes/frontal.py", "lobes/temporal.py", "lobes/parietal.py", "lobes/occipital.py", "lobes/limbique.py", "lobes/central.py"],
        "1.4_BUS": ["bus.py", "segment_flux.py", "segment_commande.py", "segment_memoire.py", "segment_securite.py", "protocole.py", "routage.py", "queue.py"],
        "1.5_MEMOIRE": ["court_terme.py", "long_terme.py", "vectorielle.py", "cache.py", "index.py"],
        "1.6_SERVICES": ["service_fichiers.py", "service_reseau.py", "service_utilisateurs.py", "service_logs.py", "service_config.py"],
        "1.7_API_SYSTEME": ["main.py", "routes.py"],
    },
    "02_SYSTEME_ADMINISTRATION": {
        "2.1_RESSOURCES_HUMAINES": {
            "administration_rh": ["metiers_emplois.py", "sirh.py", "administration_rh.py", "assistance_admin_rh.py", "gestion_admin_rh.py", "reporting_effectifs.py"],
            "paie_remuneration": ["paie.py", "remuneration_poste.py", "epargne_salariale.py", "mutuelle.py", "compensations_benefices.py"],
            "droit_social": ["droit_travail.py", "relations_sociales.py", "representant_personnel.py", "droits_social.py"],
            "developpement_rh": ["mobilite.py", "formation.py", "gestion_carriere.py", "etude_developpement.py", "animation.py"],
            "recrutement": ["recrutement.py", "integration_locale.py", "delegues_regionaux.py", "relation_communaute.py"],
            "direction_rh": ["directeur_rh.py", "enseignement_general.py", "responsabilite_generale.py", "responsabilite_multiple.py"],
            "secretariat": ["assistance_administrative.py", "assistance_sociale.py", "assistance_culturelle.py", "secretaire_direction.py"],
        },
        "2.2_BUSINESS_STRATEGIE": ["developpement_affaires.py", "etude_projet_business.py", "negociation.py", "projet_commercial.py", "projet_logistique.py", "representation_etranger.py"],
        "2.3_COMMERCIAL_INTERNATIONAL": ["contrats_achats.py", "marketing_publicite.py", "pilotage_commerce.py", "trading_interne.py", "trading_departement.py", "vente_negociation.py"],
        "2.4_COMMUNICATION": ["communication_evenementielle.py", "communication_interne.py", "communication_externe.py", "edition_fabrication.py", "media_electronique.py", "direction_communication.py"],
        "2.5_DROIT_ENTREPRISE": ["droit_affaires.py", "droit_specialise.py", "justice_generale.py", "contrats.py"],
        "2.6_GESTION_PRODUIT": ["changement_mission.py", "coordination_business.py", "centre_profit.py", "gestion_participations.py", "gestion_associations.py"],
        "2.7_COMMERCIAL_ACHATS": {
            "achats": ["achat.py", "achat_centre_prestataire.py", "achat_marketing.py", "achat_technologique.py", "achat_principal.py", "achat_services_generaux.py", "achat_technique.py", "achat_transport.py", "gestion_achat.py", "methodes_achat.py"],
            "administration_ventes": ["administration_ventes.py", "analyse_bureautique.py", "assistant_commercial.py", "assistant_gestion.py"],
            "marketing": ["marketing_publicite.py", "etude_marketing.py", "marketing_operationnel.py", "marketing_relationnel.py", "marketing_technique.py"],
            "direction_commerciale": ["responsabilite_generale.py", "charge_mission.py", "appui_technique_vente.py", "assistance_commerciale.py"],
        },
        "2.8_OPERATION_EXPLOITATION": ["exploitation_amont.py", "exploitation_kimia.py", "laboratoire_controle_qualite.py", "optimisation_flux.py", "procedes.py", "responsabilite_exploitation.py", "responsabilite_operation.py", "technologie_specialiste.py", "logistique.py", "moyens_generaux.py", "responsabilite_logistique.py", "service_interne.py", "projet.py", "recherche_developpement.py"],
        "2.9_FINANCE": ["audit_controle_interne.py", "communication_financiere.py", "comptabilite.py", "controle_gestion.py", "fiscalite.py", "gestion_financiere.py", "tresorerie.py", "analyse_financiere.py", "credit.py", "back_office_financier.py", "responsabilite_financiere.py", "systeme_information_financiere.py"],
        "2.10_INFORMATIQUE_DOCUMENTATION": ["organisation_documentaire.py", "gestion_documentaire.py", "recherche_documentation.py", "analyse_documentation.py", "responsable_documentation.py"],
        "2.11_INSPECTION_MAINTENANCE": ["inspection.py", "maintenance.py", "controle_qualite.py"],
    },
    "03_BUSINESS_REVENUS": {
        "3.1_MOBILE_MONEY": ["mtn_momo.py", "wave.py", "orange_money.py", "moov_money.py", "airtel_money.py", "mpesa.py"],
        "3.2_CARTES_BANCAIRES": ["visa.py", "mastercard.py", "carte_virtuelle.py"],
        "3.3_CRYPTO": ["bitcoin.py", "ethereum.py", "usdt.py", "brvm.py"],
        "3.4_BANQUE_DIGITALE": ["comptes.py", "virements.py", "prets.py", "epargne.py"],
        "3.5_MONETISATION": ["frais_transaction.py", "abonnements.py", "commissions.py", "publicites.py", "licences_api.py", "interets.py"],
    },
    "04_APPLICATIONS": {
        "4.1_MOBILE": ["axia_wallet/package.json", "axia_wallet/App.tsx", "axia_wallet/tsconfig.json", "axia_wallet/src/screens", "axia_wallet/src/components", "axia_wallet/src/store", "axia_wallet/src/api", "axia_wallet/src/hooks", "axia_wallet/src/theme", "axia_wallet/src/i18n", "axia_wallet/android", "axia_wallet/ios", "axia_trading", "axia_credit", "axia_kyc", "axia_ecommerce", "axia_delivery", "axia_social"],
        "4.2_WEB_APPS": ["admin_dashboard", "erp_web", "crm_web", "analytics_web", "support_web"],
        "4.3_DESKTOP": ["axia_desktop", "axia_admin_desktop"],
    },
    "05_SITES_INTERNET": {
        "5.1_SITE_VITRINE": ["package.json", "next.config.js", "pages"],
        "5.2_PORTAIL_B2B": [], "5.3_MARKETPLACE": [], "5.4_BLOG": [], "5.5_DOCUMENTATION": [], "5.6_LANDING_PAGES": [], "5.7_ECOMMERCE": [],
    },
    "06_IA_SYSTEMES": {
        "6.1_KIMIA_LLM": ["models", "training", "inference", "api"],
        "6.2_KIMIA_VISION": ["kyc_vision.py", "documents_ocr.py", "fraude_detection.py"],
        "6.3_KIMIA_AGENT": ["agent_trading.py", "agent_credit.py", "agent_support.py", "agent_vente.py"],
        "6.4_SANDRA": ["sandra_superviseur.py", "sandra_defensive.py"],
        "6.5_MODULES_AXIA": ["credit.py", "fraud.py", "kyc.py", "advisor.py", "aml.py", "market.py", "ops.py", "sandra_module.py"],
    },
    "07_SECURITE_GLOBALE": {
        "7.1_COUCHES": [f"couche_{n:02d}_{name}.py" for n, name in enumerate(["post_quantique", "zero_trust", "sandra_defensive", "honeypots", "comportementale", "side_channel", "anti_timing", "memory_protection", "hsm", "canary", "ddos", "merkle", "session_binding", "dead_man"], 1)],
        "7.2_CRYPTAGE": ["aes256.py", "rsa.py", "ed25519.py", "kyber.py", "dilithium.py"],
        "7.3_CHAOS_SHIELD": ["shield.py", "mutator.py", "anomaly.py"],
        "7.4_COMPLIANCE": ["rgpd.py", "bceao.py", "centif.py", "pci_dss.py"],
    },
    "08_INFRASTRUCTURE": {
        "8.1_DOCKER": ["docker-compose.yml", "docker-compose.prod.yml", "dockerfiles"],
        "8.2_KUBERNETES": ["deployment.yaml", "service.yaml", "ingress.yaml", "configmap.yaml"],
        "8.3_TERRAFORM": ["main.tf", "variables.tf", "outputs.tf"],
        "8.4_CI_CD": ["build.yml", "deploy.yml", "test.yml", "security.yml"],
        "8.5_MONITORING": ["prometheus.yml", "grafana.json", "loki.yml", "langfuse.yml"],
        "8.6_DATABASES": ["postgresql.py", "redis.py", "mongodb.py", "milvus.py"],
    },
    "09_DATA_ANALYTICS": ["9.1_COLLECTE", "9.2_ANALYSE", "9.3_DASHBOARDS", "9.4_IA_PREDICTIVE", "9.5_DATA_WAREHOUSE"],
    "10_PARTENAIRES_B2B": ["10.1_BANQUES", "10.2_TELECOMS", "10.3_GOUVERNEMENTS", "10.4_ENTREPRISES"],
    "11_LEGAL_CONFORMITE": ["11.1_RGPD", "11.2_BCEAO", "11.3_CENTIF", "11.4_CONTRATS", "11.5_PROPRIETE_INTELLECTUELLE"],
    "12_DOCUMENTATION": {
        "architecture.md": None, "api.md": None, "neurones.md": None, "securite.md": None,
        "monetisation.md": None, "roadmap.md": None, "diagrammes": [],
    },
    "13_TESTS_QA": ["13.1_UNITAIRES", "13.2_INTEGRATION", "13.3_E2E", "13.4_SECURITE", "13.5_CHARGE"],
    "14_SCRIPTS": ["setup.sh", "install.sh", "deploy.sh", "backup.sh", "restore.sh", "benchmark.sh", "clean.sh"],
    "15_CONFIG": {
        "environnements": ["dev.yaml", "staging.yaml", "prod.yaml"],
        "secrets": ["vault.yaml", "rotation.yaml"],
        "features": ["flags.yaml"], "limits": ["rate_limits.yaml"],
        "pays": ["CI.yaml", "SN.yaml", "CM.yaml", "BF.yaml", "ML.yaml"],
        "langues": ["fr.yaml", "en.yaml", "dioula.yaml", "wolof.yaml", "haoussa.yaml"],
        "api_keys": ["providers.yaml"], "theme": ["colors.yaml", "typography.yaml"],
    },
    "16_WORKFLOWS": {name: ["flow.py"] for name in ["onboarding", "kyc", "credit", "fraud", "payment", "trading", "remboursement", "support", "validation", "notification"]},
    "17_NOTIFICATIONS": {
        "email": ["smtp.py", "sendgrid.py", "templates"],
        "sms": ["twilio.py", "orange.py"], "push": ["firebase.py", "apns.py"],
        "whatsapp": ["business.py"], "in_app": ["notifications.py"],
        "webhook": ["dispatcher.py"], "templates": [],
    },
    "18_QUEUES": {
        "rabbitmq": ["producer.py", "consumer.py"], "kafka": ["topics.py", "consumer.py"],
        "redis_queue": ["queue.py"], "celery": ["app.py", "tasks.py"],
        "producers": [], "consumers": [], "dead_letter": ["handler.py"],
    },
    "19_STORAGE": {
        "local": ["provider.py"], "s3": ["provider.py"], "gcs": ["provider.py"], "azure": ["provider.py"],
        "cdn": ["cloudflare.py"], "media": ["images", "videos", "audio", "documents"], "temp": ["cleanup.py"],
    },
    "20_LOGS": {
        "app": ["logger.py"], "access": ["middleware.py"], "audit": ["trail.py", "immuable.py"],
        "security": ["alerts.py"], "performance": ["metrics.py"], "errors": ["tracker.py"],
        "rotation": ["logrotate.conf"], "archive": ["archiver.py"],
    },
    "21_TEMPLATES": {
        "emails": ["welcome.html", "otp.html", "invoice.html"],
        "sms": ["otp.txt", "alert.txt"],
        "pdf": ["invoice.py", "contract.py", "statement.py"],
        "documents": ["cgu.md", "cgv.md"], "reports": ["rapport.py"],
        "notifications": [], "legal": ["nda.md"],
    },
    "22_SEARCH": {
        "elasticsearch": ["client.py", "index.py"], "meilisearch": ["client.py"],
        "algolia": ["client.py"], "indexing": ["indexer.py"], "queries": ["query_builder.py"],
    },
    "23_BILLING": {
        "invoices": ["generator.py", "templates"], "taxes": ["tva.py", "irpp.py"],
        "abonnements": ["plans.py", "renouvellement.py"], "paiement": ["payment.py"],
        "relances": ["reminder.py"], "refunds": ["refund.py"], "rapports": ["report.py"],
    },
    "24_SUPPORT": {
        "tickets": ["ticket.py", "assignation.py", "resolution.py"], "chatbot": ["bot.py"],
        "faq": ["faq_data.py"], "live_chat": ["websocket.py"], "email_support": ["inbox.py"],
        "phone": ["call_center.py"], "escalade": ["escalation.py"],
    },
    "25_EDUCATION": ["cours/lesson.py", "certifications/cert.py", "quiz/quiz.py", "videos/video.py", "examens/exam.py", "etudiants/student.py", "formateurs/trainer.py"],
    "26_PROJETS": ["kanban/board.py", "sprints/sprint.py", "taches/task.py", "gantt/gantt.py", "equipes/team.py", "rapports/report.py"],
    "27_ANALYTICS_ADV": ["cohortes/cohort.py", "funnel/funnel.py", "retention/retention.py", "ab_testing/ab_test.py", "attribution/attribution.py", "predictions/predict.py", "rapports/report.py"],
    "28_PARTENAIRES_EXT": ["assurances/partner.py", "immobilier/partner.py", "ecommerce/partner.py", "transport/partner.py", "education/partner.py", "sante/partner.py", "agriculture/partner.py", "energie/partner.py"],
    "29_API_GATEWAY": {
        "routes": ["router.py"], "middleware": ["auth.py", "logger.py", "cors.py"],
        "auth": ["jwt.py"], "rate_limit": ["limiter.py"], "logs": ["access.py"], "monitoring": ["metrics.py"],
    },
    "30_MICROSERVICES": ["auth_service", "user_service", "wallet_service", "payment_service", "notification_service", "ai_service", "security_service", "analytics_service", "document_service", "search_service"],
    "31_EVENTS": {
        "event_bus": ["bus.py"], "event_store": ["store.py"], "handlers": ["handler.py"],
        "sagas": ["saga.py"], "projections": ["projection.py"], "snapshots": ["snapshot.py"],
    },
    "32_CACHE": {
        "redis": ["client.py"], "memcached": ["client.py"], "local": ["cache.py"],
        "cdn": ["cdn.py"], "strategies": ["lru.py"],
    },
    "33_REPORTING": {name: ["report.py"] for name in ["finance", "rh", "commercial", "technique", "securite", "legal", "direction"]},
    "34_INTEGRATIONS": {name: ["api.py" if name not in ("sendgrid", "twilio", "firebase", "aws", "gcp", "azure") else "api.py"] for name in ["mtn", "wave", "orange", "moov", "airtel", "mpesa", "stripe", "paypal", "sendgrid", "twilio", "firebase", "aws", "gcp", "azure"]},
    "35_SDK": ["python/sdk.py", "javascript/sdk.js", "java/sdk.java", "php/sdk.php", "go/sdk.go", "rust/sdk.rs", "swift/sdk.swift", "kotlin/sdk.kt", "docs/README.md", "examples"],
    "36_CLI": ["commands/init.py", "commands/deploy.py", "commands/user.py", "commands/module.py", "templates", "tests", "docs"],
    "37_PLUGINS": ["officiels", "communautaires", "marketplace", "sdk/sdk.py", "docs/README.md"],
    "38_MARKETPLACE": ["apps", "themes", "plugins", "api/api.py", "paiement/payment.py", "reviews"],
    "39_LOCALISATION": ["fr/common.json", "en/common.json", "dioula/common.json", "wolof/common.json", "haoussa/common.json", "swahili/common.json", "arabe/common.json", "traductions/translator.py"],
    "40_ACCESSIBILITE": ["wcag/checker.py", "audio/tts.py", "braille/converter.py", "langue_signes/signs.py", "tests/test_a11y.py"],
    "41_DEVOPS_AVANCE": ["ansible/playbook.yml", "pulumi/Pulumi.yaml", "vault/vault.hcl", "service_mesh/istio.yaml", "chaos_engineering/chaos.py", "gitops/argocd.yaml"],
    "42_OBSERVABILITE": ["traces/jaeger.py", "metrics/prometheus.py", "logs/loki.py", "profiling/profiler.py", "rum/rum.py", "synthetic/synthetic.py"],
    "43_COMPLIANCE_AVANCEE": ["gdpr/gdpr.py", "pci_dss/pci.py", "iso27001/iso.py", "soc2/soc2.py", "bceao/bceao.py", "centif/centif.py", "ohada/ohada.py", "audits/audit.py"],
    "44_RECHERCHE_RD": ["ia_quantique/research.py", "blockchain/research.py", "neuromorphique/research.py", "biotech/research.py", "energie/research.py", "publications", "brevets"],
    "45_INCUBATEUR": ["startups", "mentors", "financement", "formation", "demo_day", "portfolio"],
    "46_ACADEMY": ["cours", "certifications", "formateurs", "etudiants", "partenaires", "diplomes", "plateforme"],
    "47_FONDATION": ["projets_sociaux", "education", "sante", "environnement", "financement", "benevoles", "rapports"],
    "48_PRESS_MEDIA": ["communiques", "articles", "interviews", "videos", "photos", "kit_presse", "contacts"],
    "49_INVESTISSEURS": ["pitch_deck", "financials", "roadshow", "term_sheets", "due_diligence", "rapports", "contacts"],
    "50_BOURSE_IPO": ["preparation", "audits", "prospectus", "relations_investisseurs", "rapports_trimestriels", "gouvernance"],
    "51_GOUVERNANCE": ["conseil_administration", "comite_audit", "comite_ethique", "assemblee_generale", "statuts", "rapports_annuels"],
    "52_RSE_IMPACT": ["environnement", "social", "gouvernance", "rapports", "certifications", "ods_onu"],
    "53_RISQUES": ["identification", "evaluation", "mitigation", "assurance", "crises", "continuite_activite"],
    "54_FINANCE_AVANCEE": ["levee_fonds", "fusions_acquisitions", "valuation", "modelisation", "tresorerie_avancee", "derivees"],
    "55_INNOVATION_LAB": ["prototypes", "poc", "veille", "partenariats_recherche", "startups_internes", "accelerateur"],
}


def ensure_file(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists():
        path.touch()


def ensure_directory(path: Path) -> None:
    path.mkdir(parents=True, exist_ok=True)


def ensure_gitkeep(path: Path) -> None:
    ensure_directory(path)
    marker = path / ".gitkeep"
    if not marker.exists():
        marker.touch()


def add_entries(base: Path, entries) -> None:
    if entries is None:
        return
    if isinstance(entries, dict):
        for name, value in entries.items():
            path = base / name
            if name.endswith((".py", ".y", ".yaml", ".json", ".js", ".ts", ".tsx", ".tf", ".md", ".html", ".txt", ".conf", ".hcl", ".java", ".kt", ".php", ".rs", ".go", ".swift")):
                ensure_file(path)
            elif value is None:
                ensure_file(path)
            else:
                ensure_directory(path)
                add_entries(path, value)
                if not any(path.iterdir()):
                    ensure_gitkeep(path)
    elif isinstance(entries, list):
        for entry in entries:
            path = base / entry
            if "." in entry.rsplit("/", 1)[-1]:
                ensure_file(path)
            else:
                ensure_gitkeep(path)


SYST.mkdir(parents=True, exist_ok=True)
(SYST / "README.md").touch()
(SYST / "CHANGELOG.md").touch()
(SYST / "LICENSE").touch()
(SYST / "setup.sh").touch()

for system_name, entries in systems.items():
    base = SYST / system_name
    ensure_directory(base)
    add_entries(base, entries)

print(f"Arborescence creee sous {SYST}")
