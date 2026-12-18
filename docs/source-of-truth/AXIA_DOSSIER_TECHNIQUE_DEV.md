================================================================================
AXIA IMPERIUM KIMIA GLOBAL
DOSSIER TECHNIQUE COMPLET POUR L'ÉQUIPE DE DÉVELOPPEMENT
Version 1.0 - 14 décembre 2026
Auteure du projet : LESSIKA DELUI-LOGICK (Lui-logick)
================================================================================

LISEZ D'ABORD
-------------
Ce document est autonome. L'équipe travaille sans la fondatrice : tout ce qu'il
faut pour construire est ici. Quand une valeur est incertaine, elle est marquée
[À TRANCHER] avec une valeur PAR DÉFAUT à appliquer sans attendre. Les valeurs
par défaut peuvent être changées plus tard dans le fichier de configuration
(15_CONFIG), jamais en dur dans le code.

Règles d'or :
  R1. Pas de simulation en production. Les simulateurs servent aux tests
      uniquement ; chaque connecteur a un mode "sandbox" et un mode "live",
      choisi par variable d'environnement.
  R2. Zéro secret dans le code. Tout passe par variables d'environnement et
      coffre de secrets (voir section 9).
  R3. Chaque algorithme porte son vrai nom (pas de "Kyber simulé", pas de
      "BLAKE3 simulé"). Un audit ou un régulateur vérifiera.
  R4. Application légère : un client supprime une app qui consomme trop de
      mémoire. Budgets de performance en section 11.
  R5. Tout est écrit, testé et documenté avant d'être livré (section 15).
  R6. Le bouton LANCER (AXIA OS Pilot) reste réservé à la haute autorité.

TABLE DES MATIÈRES
  1.  Vision, périmètre, décisions déjà prises
  2.  Architecture globale
  3.  Stack technique imposée
  4.  Organisation du dépôt
  5.  Backend : services, API, base de données
  6.  Paiements, Mobile Money, banque, cartes
  7.  Trading, crypto, BRVM, DeFi, investissement, crédit, tontine
  8.  Intelligence artificielle (AXIA IA / KIMIA / Sandra)
  9.  Cryptographie et sécurité
  10. Conformité technique (KYC, AML, données)
  11. Frontend, mobile, design system, performance
  12. AXIA OS Pilot (poste de pilotage)
  13. Produits spécifiques : KimiaPay, AFRI-K Shop, AXIA Collab, AXIA Nolva
  14. Infrastructure et DevOps
  15. Tests, qualité, observabilité
  16. Plan de livraison jusqu'à janvier 2027
  17. Annexes : constantes métier, variables d'environnement, inventaire
  18. Décisions ouvertes et valeurs par défaut

================================================================================
1. VISION, PÉRIMÈTRE, DÉCISIONS DÉJÀ PRISES
================================================================================

1.1 Vision
  Super-application financière panafricaine propulsée par IA : banque
  virtuelle, Mobile Money multi-opérateurs, paiements, trading, crypto, bourse
  (BRVM, BVMAC), investissement, micro-finance, crédit, assurance, cartes
  virtuelles, tontine, transferts diaspora.
  Marché de départ : Congo-Brazzaville (siège), puis zone CEMAC, UEMOA, Afrique
  anglophone, diaspora. Les licences sont organisées PAR RÉGION (pas par pays).

1.2 Décisions déjà prises (ne pas remettre en cause)
  D1. UNE SEULE application, une plateforme généralisée avec création de compte
      (plus de budget pour multiplier les apps). Les 74 apps / 5 apps
      historiques deviennent des MODULES de cette application.
  D2. Trois déclinaisons de l'app : Simple, Pro, Admin (mêmes modules, droits
      et densité d'écran différents).
  D3. Regroupement par plateformes : institution + finance + économie dans une
      plateforme "AXIA Banques" (trad, wallet, investissement, etc.).
      Plateformes = filiales / branches / services.
  D4. Sites : norme "N Services" = 5 sites par service (vitrine, boutique, app,
      support, média) avec sélecteur commun en en-tête.
  D5. Au début AXIA n'est pas une banque : statut visé Établissement de
      Paiement / Monnaie électronique ; partenaires en modèle distributeur.
  D6. Les IA d'Axia servent les services internes et les filiales ; elles ne
      sont pas vendues comme produit IA (pas de concurrence avec les géants).
  D7. Cible IA : Afrique d'abord (5 ans), puis monde.
  D8. Livraison : tout réel et fonctionnel pour JANVIER 2027. Pilote en
      janvier 2027 ; pas de lancement commercial avant.
  D9. Design : noir / bleu / or pour les apps ; FOND CLAIR pour les sites web.

1.3 Entités du groupe (pour modèle de données multi-société)
  Holding + filiales : IMNA Services (mobilier/immobilier), A-I Kimia Solar,
  AXIA IA (= Kimia IA), Africa Services Juridiques (ASJ), AXIA Investissements,
  Africa Développement AXIA (éducation, formation, copilotage), AXIA Dev
  Technologie (ADT : courtier, médical/pharmacie, recherche biologie).
  Autres papiers : Agri-Tech, Énergie & BTP, IMNA Stay.
  => Le modèle de données doit porter un champ entity_id (filiale) partout.

1.4 Gamme de produits (noms commerciaux)
  KimiaPay (paiement), Kimia Pro Trading, Kimia Trad, Kimia Bank virtuel,
  Kimia Bizness, carte bancaire, AXIA Pulse (réseau social financier),
  AXIA Market / AFRI-K Shop (marketplace), AXIA Collab, AXIA Nolva (éditeur de
  design), AXIA OS Pilot (poste de pilotage).

================================================================================
2. ARCHITECTURE GLOBALE
================================================================================

2.1 Couches (schéma "vue microscopique")
  L0  Utilisateurs / canaux (195 canaux : 98 sites, 74 apps, 22 plateformes+1)
  L1  Frontières : sites web, app unique (mobile/web/desktop), USSD, API
      partenaires
  L2  API Gateway + SSO (une seule entrée, authentification unique)
  L3  Microservices transverses (auth, utilisateurs, notifications, fichiers,
      recherche, facturation, journal d'audit)
  L4  Microservices métier (wallet, paiements, trading, investissement,
      crédit, assurance, cartes, KYC/AML, marketplace)
  L5  Services IA (inférence, RAG, agents, copilote, scoring, fraude)
  L6  Données et infrastructure (PostgreSQL, Redis, objet, file de messages,
      entrepôt de données, observabilité)

2.2 Principes
  - Les clients ne contiennent AUCUNE logique sensible ni secret : "interface
    pure". Tout le calcul d'argent est côté serveur.
  - Toute écriture financière est une transaction ACID dans PostgreSQL, avec
    grand livre à double entrée (voir 5.4).
  - Communication synchrone : HTTPS/JSON (REST) via la Gateway. Asynchrone :
    file d'événements (Kafka ou RabbitMQ selon 3.1).
  - Idempotence obligatoire sur toute opération d'argent (en-tête
    Idempotency-Key).
  - Chaque service possède sa base (schéma séparé minimum), pas d'accès croisé.
  - Événements immuables (event store) pour l'audit.

2.3 Découpage en services (30_MICROSERVICES)
  auth_service, user_service, wallet_service, payment_service,
  notification_service, ai_service, security_service, analytics_service,
  document_service, search_service. À ajouter : ledger_service (grand livre),
  kyc_service, aml_service, trading_service, invest_service, credit_service,
  card_service, market_service, insurance_service, rewards_service,
  chat_service, tontine_service.

2.4 Modèle "app unique"
  Navigation par modules chargés à la demande (lazy loading). Le menu affiche
  seulement les modules autorisés par : pays, niveau KYC, abonnement
  (Simple / Premium 2000 XAF / VIP 10000 XAF / Entreprise 50000 XAF), rôle
  (client, collaborateur, terrain, partenaire, filiale/pays, admin).
  Menu cible (issu de "AXIA ULTRA PRO") : Investir, Micro-Finance, Bourse,
  Trading, Community ; tiroir : Compte, Finance, Outils, Sécurité.

================================================================================
3. STACK TECHNIQUE IMPOSÉE
================================================================================

3.1 Choix (à respecter sauf blocage technique documenté)
  Backend       : Python 3.12, FastAPI, Pydantic v2, SQLAlchemy 2 (async),
                  Alembic (migrations), Uvicorn/Gunicorn.
                  (Option Node.js/TypeScript pour AXIA Collab et temps réel.)
  Base          : PostgreSQL 16 (principale), Redis 7 (cache, sessions, rate
                  limit), Milvus ou pgvector (vecteurs IA), S3-compatible
                  (objets/KYC), ClickHouse ou BigQuery (analytique).
  Messages      : Kafka (événements financiers) + Celery/RQ (tâches).
  Mobile/Web    : React Native 0.73+ (TypeScript), Zustand + Immer, React
                  Navigation, Reanimated, Keychain/Keystore, biométrie.
                  Web : React + PWA. Desktop : Electron (ou Tauri, plus léger).
                  Packaging APK : Capacitor/Cordova/PWABuilder pour la version
                  web empaquetée.
  Temps réel    : WebSocket (prix, notifications, chat), Socket.IO pour Collab.
  Cloud         : Google Cloud (Cloud Run, GKE), Firebase (push, analytics,
                  crashlytics). Données africaines en priorité sur serveurs
                  locaux (Côte d'Ivoire/Congo) + réplication chiffrée Europe.
                  [À TRANCHER] hébergeur local ; défaut : GCP europe-west1 +
                  réplique, le temps d'obtenir un datacenter local.
  Conteneurs    : Docker, Kubernetes, Terraform, ArgoCD (GitOps).
  CI/CD         : GitHub Actions (build, test, scan sécurité, déploiement).
  Observabilité : Prometheus, Grafana, Loki, Jaeger/OpenTelemetry, Sentry.
  IA            : PyTorch, Hugging Face Transformers, vLLM (inférence),
                  LoRA/QLoRA (affinage), LangChain/LlamaIndex (RAG, optionnel),
                  MLflow (suivi), llama.cpp / GGUF (modèles légers).

3.2 Conventions de code
  - Python : ruff + black + mypy (strict), docstrings en français.
  - TypeScript : eslint + prettier, strict mode.
  - Commits : Conventional Commits ; branches : main (protégée), develop,
    feature/*. Revue de code obligatoire (2 relecteurs pour l'argent).
  - Versionnage sémantique ; changelog automatique.
  - Chaque fichier source porte l'en-tête de propriété :
    "AXIA IMPERIUM KIMIA GLOBAL - Author : LESSIKA DELUI-LOGICK -
     License : Digital Private Property - © AXIA Global Labs".

================================================================================
4. ORGANISATION DU DÉPÔT
================================================================================

4.1 Monorepo "AXIA_IMPERIUM_KIMIA_GLOBAL" (55 blocs, résumé)
  00_QG_DIGITAL            direction, KPI temps réel, reporting, stratégie
  01_SYSTEME_EXPLOITATION  noyau, agents/neurones, cerveau, bus, mémoire,
                           services, API système (AXIA OS)
  02_SYSTEME_ADMINISTRATION RH, business, commercial, communication, droit,
                           gestion produit, achats, opérations, finance,
                           documentation, inspection/maintenance
  03_BUSINESS_REVENUS      mobile money, cartes, crypto/BRVM, banque digitale,
                           monétisation
  04_APPLICATIONS          mobile, web apps, desktop
  05_SITES_INTERNET        vitrine, portail B2B, marketplace, blog, doc, landing
  06_IA_SYSTEMES           KIMIA LLM, VISION, AGENT, SANDRA, modules AXIA
  07_SECURITE_GLOBALE      couches, cryptage, chaos shield, compliance
  08_INFRASTRUCTURE        docker, k8s, terraform, CI/CD, monitoring, bases
  09_DATA_ANALYTICS        collecte, entrepôt, lac, ETL, MLOps, BI
  10_PARTENAIRES_B2B ... 55_INNOVATION_LAB (voir fichiers Arborescence et
  Script arborescence fournis ; le script génère ~15 689 fichiers vides à
  REMPLIR, chacun avec l'en-tête de propriété et un TODO).

4.2 À AJOUTER à l'arborescence (manques identifiés)
  - Niveau "Plateformes" : une plateforme par filiale/branche/service.
  - Niveau "Filiales" : un dossier par filiale (voir 1.3) avec ses apps,
    sites, plateformes et documents.
  - Sites : appliquer la norme 5 sites par service (AXIA_SITES_NORME_5 : 34
    sites statiques déjà fournis : 6 services x 5 + groupe, plateforme, b2b,
    académie).
  - Un dossier "spécial KimiaPay" rangé aux chemins de l'arborescence
    entreprise.
  - Parcours client (AXIA_CUSTOMER_JOURNEY, 00 à 12) : chaque fichier .go
    listé correspond à une fonction/endpoint ; voir section 6 et 7 pour le
    mapping. [À TRANCHER] langage du parcours : l'arborescence cite .go
    (Go). Défaut : Go uniquement pour les services à très forte charge
    (paiement, passerelle) ; le reste en Python/TypeScript.

4.3 Règle de remplissage des fichiers vides
  Un fichier n'est "terminé" que s'il contient : code fonctionnel, types,
  gestion d'erreurs, journalisation, test unitaire, docstring. Interdit :
  "TODO" livré, "pass", données factices en production.

================================================================================
5. BACKEND : SERVICES, API, BASE DE DONNÉES
================================================================================

5.1 Conventions API
  - Base : https://api.axia-imperium.com/v2 (prod), http://localhost:8080 (dev).
  - Auth : Authorization: Bearer <JWT>. Access token court (15 min à 24 h
    selon profil ; défaut 1 h) + refresh token 30 j rotatif, stocké hashé,
    révocable (liste de révocation Redis).
  - Format réponse : {status, message, data, timestamp, request_id}.
  - Erreurs : codes stables {code, message, details}. Jamais de trace interne.
  - Pagination : page/limit (max 200) ou curseur.
  - Idempotency-Key obligatoire sur POST d'argent. Rate limit : 60 req/min par
    utilisateur (défaut), plus strict sur login/OTP.
  - Documentation OpenAPI générée ; Swagger fermé en production (accès admin).
  - Versionnage /v2 ; pas de rupture sans /v3.

5.2 Routes de référence (existantes dans les spécifications)
  AUTH      POST /api/auth/register, /login, /refresh, /logout
            (inscription : génère AXIA ID "@prenom.axia", IBAN, parrainage)
  WALLET    GET /api/wallet/balance, /api/wallet/qr, /api/user/total-balance
  TRANSFERT POST /api/transfer/send ; GET /api/transfer/history
  MOBILE $  GET /api/mobilemoney/providers ; POST /deposit, /withdraw ;
            GET /status/{ref}
  TRADING   GET /api/trading/prices, /orderbook/{asset} ;
            POST /buy, /sell, /swap
  INVEST    GET /api/invest/projects, /portfolio ; POST /buy
  DEFI      GET /api/defi/pools ; POST /stake, /claim/{id}
  PRÊTS     GET /api/loan/types ; POST /request (à ajouter)
  IA        POST /api/ai/chat, /analyze-portfolio, /investment-advice
  CARTES    POST /api/card/create (+ gel, plafonds, détail)
  KYC       POST /api/kyc/submit ; GET /api/kyc/status
  BANQUE    GET /api/banking/iban
  PROFIL    GET /api/user/profile
  WebSocket wss://ws.axia-imperium.com/v2?token=<JWT>
            messages : subscribe, price_update, transaction, alert_triggered
  À CRÉER   (parcours client) : parrainage, fidélité/rewards, assurance,
            santé (télémédecine), agro, énergie (PAYG), immobilier, transport,
            market temporaire, chat/groupes/tontine, réclamations, urgence
            (carte volée, compte compromis, récupération), offboarding.

5.3 Base de données (tables minimales, PostgreSQL)
  Tous les tables : id (UUID v7), entity_id, created_at, updated_at,
  deleted_at (suppression logique), created_by.
  users(id, phone, email, axia_id, pseudo, password_hash, country, lang,
        tier, kyc_level, status, referral_code, referred_by)
  devices(user_id, device_id, push_token, last_seen, trusted)
  sessions(user_id, refresh_hash, ip, device_id, expires_at, revoked)
  kyc_files(user_id, level, doc_type, storage_key, status, reviewer, notes)
  accounts(id, user_id, currency, type[cash|crypto|invest|defi|savings|
           rewards|coffre], iban, status)
  ledger_entries(id, tx_id, account_id, debit, credit, currency, ts)
         -> double entrée : somme des débits = somme des crédits par tx_id.
  transactions(id, type, status, amount, fee, currency, reference,
               idempotency_key, provider, provider_ref, meta JSONB)
  mm_operations(tx_id, provider, phone, operation, ussd_code, expires_at)
  assets(symbol, type, name) ; prices(symbol, price_usd, price_xaf, ts)
  orders(user_id, asset, side, type, qty, price, status, fee)
  positions(user_id, asset, qty, avg_cost)
  invest_projects(id, name, country, sector, apy, risk, min_amount, funded_pct)
  investments(user_id, project_id, amount, duration_m, status)
  defi_pools(id, name, apy, tvl, lock_days, risk) ; stakes(...)
  loans(user_id, type, amount, rate, duration_m, status, score)
  loan_schedule(loan_id, due_date, principal, interest, paid)
  cards(user_id, network, pan_token, last4, expiry, status, limits JSONB)
  insurance_policies(...), claims(...)
  rewards(user_id, kind, amount, ts) ; referrals(referrer, referred, bonus)
  chat_rooms, chat_members, messages ; tontines, tontine_rounds
  tickets(support), complaints(réclamations)
  audit_log(actor, action, object, before, after, ip, ts)  -> immuable
  aml_alerts(user_id, tx_id, score, status, centif_ref)
  Règle : PAN de carte JAMAIS stocké en clair (tokenisation via prestataire
  PCI-DSS ou chiffrement avec HSM). Aucun numéro de carte dans les journaux.

5.4 Grand livre et soldes
  - Le solde n'est jamais un champ modifiable librement : il est dérivé du
    grand livre (ou matérialisé et vérifié en continu).
  - Transfert = 1 transaction SQL qui écrit au moins 2 lignes (débit/crédit) +
    1 ligne de frais, avec verrou par compte (SELECT ... FOR UPDATE) dans un
    ordre fixe (anti-interblocage).
  - Rapprochement quotidien automatique avec chaque opérateur (Mobile Money,
    banque) ; écarts -> alerte et file de traitement manuel.
  - Devises : XAF/XOF (parité fixe), USD, EUR, cryptos. Décimaux stricts
    (NUMERIC), jamais de flottants pour l'argent.

5.5 Nouveautés demandées (fiabilité)
  - Système de réparation automatique des tâches sur les machines clientes :
    agent léger (watchdog) qui vérifie santé de l'app, relance les processus,
    purge les caches, re-télécharge les fichiers corrompus, journalise et
    remonte au serveur. Reprise des tâches échouées via file avec retries
    exponentiels et "dead letter queue".
  - Mises à jour à chaud (CodePush ou équivalent) sans passer par le store.

================================================================================
6. PAIEMENTS, MOBILE MONEY, BANQUE, CARTES
================================================================================

6.1 Opérateurs et agrégateur
  MTN MoMo (CI, CM, GH, NG, CG, RDC, SN, RW, UG), Wave (CI, SN, ML, BF, GN),
  Orange Money (CI, SN, ML, CM, MG), Moov (CI, BJ, TG, BF, ML), Wizall (SN,
  ML, BF), UBA Leo (NG, GH, CI, SN, CM), Airtel Money, M-Pesa. Agrégateur
  PawaPay en priorité (un seul contrat, plusieurs opérateurs) ; connecteurs
  directs en second.
  Pour chaque opérateur : dossier connecteur (34_INTEGRATIONS/<op>) avec
  client API, signatures, webhooks, tests sandbox, tableau d'erreurs.

6.2 Interface connecteur (obligatoire, identique pour tous)
  initiate_deposit(user, phone, amount, currency) -> {ref, status, ussd}
  initiate_withdrawal(...)
  get_status(ref)
  handle_webhook(payload, signature) -> vérification de signature, anti-rejeu
  reconcile(date) -> liste des opérations de la journée
  Machine d'états : CREATED -> PENDING -> (SUCCESS | FAILED | EXPIRED |
  REVERSED). Aucune écriture au grand livre avant SUCCESS confirmé
  (dépôt) ; blocage préalable des fonds pour un retrait.

6.3 Flux dépôt Mobile Money
  1) client choisit opérateur + numéro + montant ; 2) vérification limites KYC ;
  3) appel opérateur ; 4) attente webhook/poll ; 5) crédit du wallet + frais ;
  6) notification push/SMS ; 7) trace d'audit. Délai de péremption configuré
  par opérateur. Webhooks idempotents.

6.4 Frais de référence (configurables, tableau de config)
  P2P interne : 0,1 %. KimiaPay transfert : 1 % (min 100, max 5 000 XAF).
  Retrait Mobile Money : 1 % (UBA 0,5 %). Dépôt : gratuit (MTN, Wave), 0,5 %
  (Orange, Moov, Wizall), 0,3 % (UBA). Achat/vente crypto : 0,2 %. Swap :
  0,1 % + 0,1 % glissement. Carte virtuelle : 15 000 FCFA (création).
  Plafonds opérateur (par défaut) : MTN 5M, Wave 2M, Orange 3M, Moov 2M,
  Wizall 1M, UBA 50M FCFA. [À TRANCHER] frais définitifs avec les opérateurs.
  Le service "Value Engine" (spread FX, breakage, fuites de valeur) lit ces
  tables ; moteur de taux AXIA exprimé en XAF.

6.5 Banque virtuelle (Kimia Bank virtuel)
  - IBAN interne au format pays (CI00AXIA..., CG14... pour Congo), BIC/SWIFT
    fournis par la banque partenaire (Ecobank CI cité dans le pacte).
  - Virements SEPA/SWIFT/RTGS via le partenaire bancaire (rails à tarif
    partenaire). Comptes multi-devises, coffre-fort d'épargne, USDT.
  - Comptes d'épargne : livret 4 %, bon de caisse 5 %, mix 4-8 % (parcours).

6.6 Cartes
  Visa/Mastercard virtuelles émises via un émetteur partenaire (BIN sponsor).
  Création < 5 s, activation, paiement en ligne, NFC (tap), gel/dégel,
  plafonds temps réel, retrait GAB (carte physique plus tard). Types par
  niveau : Golden = Visa virtuelle 500K/j cashback 1 % ; Platinum = Mastercard
  2M/j 2 % ; Omega = Visa Infinite 5M/j 3,5 %. Tokenisation obligatoire
  (PCI-DSS) ; 3-D Secure ; notifications à chaque usage.

6.7 Niveaux clients
  BRONZE (0), SILVER (500K FCFA, cashback 0,5 %), GOLDEN (5M, 1 %, carte Visa),
  PLATINUM (50M, 2 %, prêts prioritaires), OMEGA (500M, service dédié).
  [À TRANCHER] le code actuel utilise BASIQUE/GOLDEN ; défaut : adopter les 5
  niveaux ci-dessus partout.

================================================================================
7. TRADING, CRYPTO, BRVM, DEFI, INVESTISSEMENT, CRÉDIT, TONTINE
================================================================================

7.1 Actifs (15 de départ)
  BTC, ETH, SOL, BNB, MATIC, XRP, ADA, DOGE, USDC, USDT, LINK, GOLD, XAF,
  SNTS (action BRVM), ECOB (Ecobank). Ajouts : BANGE (BVMAC), AAPL (NYSE).
  Source de prix : agrégation de 2 fournisseurs minimum (ex. CoinGecko +
  Binance) avec médiane et rejet des valeurs aberrantes ; cache 5 s ; BRVM/
  BVMAC via flux officiel ou partenaire de données.
  Les prix du fichier main.py sont des EXEMPLES : à remplacer par le flux réel.

7.2 Moteur d'ordres
  - Ordres market et limit ; carnet interne ; exécution sur liquidité d'un
    courtier/échange partenaire (pas de garde d'actifs sans licence adaptée :
    [À TRANCHER] modèle courtier/distributeur au démarrage).
  - Chaque ordre : contrôle fonds, limites, KYC, AML, puis écriture grand livre.
  - Swap : taux + marge ; alertes de prix (déclenchement via WebSocket).
  - Copy Trading : commission 10 % des gains ; AXIA Pulse (flux social).
  - Signaux premium IA (5 000 FCFA/mois) : produits par le service IA, avec
    mention de risque obligatoire. Pas de promesse de rendement garanti.

7.3 DeFi / Staking (7 pools de référence)
  BTC-FLEX 8,5 % flexible ; ETH-STAKE 18,5 % flexible ; SOL-DEL 12,2 % 3 j ;
  BNB-POOL 15,4 % 7 j ; FCFA-STABLE 8,5 % flexible ; FCFA-3M 12 % 90 j ;
  FCFA-12M 18 % 365 j. Marge de la plateforme : 2 % d'écart de pool.
  Intérêts calculés par un job quotidien (idempotent), crédités au grand livre.

7.4 Investissement / micro-finance
  Projets locaux (1 284 en base cible) : fiche, risque, rendement, % financé,
  ticket minimum. Exemples : Mapina Solar CI, Abidjan Immo REIT, EnergyTech CI,
  Gold Mining Ghana, AgroTech Sahel, HealthTech CI, Agri-Congo Brazza,
  TechHub Dakar. Commission d'origination 2 %. Scoring crédit IA (0-850) en
  < 100 ms. Affichage des rendements : toujours "indicatif, non garanti".

7.5 Crédit
  Types : Micro (jusqu'à 500K-2M FCFA, 6 mois), Business/PME (jusqu'à
  10-200M, 36 mois), Crypto (100M max, 24 mois), Immobilier (500M, 60 mois).
  Flux : demande -> scoring -> décision -> décaissement -> échéancier ->
  remboursement automatique depuis wallet -> relances. Taux affichés : TAEG
  clair avant signature. [À TRANCHER] taux définitifs ; les fichiers donnent
  2,5-14,5 % selon documents ; parcours client cite 8 %/mois pour micro :
  défaut = utiliser la table de config et afficher le TAEG réglementaire.

7.6 Tontine numérique
  Smart-contract ou règles serveur : groupe, cotisation, ordre de rotation,
  pénalités, déblocage automatique. Ex. 10 membres x 200 000 FCFA. Journal
  immuable des cotisations.

7.7 Assurance (2027) et services avancés
  Micro-assurance CIMA : santé 500 XAF/mois, décès 500, moto 1 000, boutique
  1 500 ; déclaration de sinistre par photo (analyse vision) ; indemnisation
  automatique. Télémédecine (1 000 XAF), agro (cultures, météo, prix marché),
  énergie (kits solaires 150W/500W, PAYG 1 000 XAF/jour, IoT), immobilier
  (annonces, loyer auto depuis wallet), transport/livraison, market temporaire
  (annonce 7/15/30 j). Chaque service = module + service backend + écrans.

7.8 Rewards, fidélité, parrainage
  Bonus bienvenue +500 XAF ; login quotidien +50 ; vidéo +100 ; partage +100 ;
  trade +200 ; série 7 jours +1 000 ; parrainage 1 000 XAF (25 000 dans la doc
  API : [À TRANCHER], défaut 1 000). Cashback 1-2 %. Certificats Bronze à
  Diamant (académie). Anti-abus : un compte = un appareil/KYC, plafonds
  quotidiens, détection de fermes à comptes (module fraude).

================================================================================
8. INTELLIGENCE ARTIFICIELLE (AXIA IA / KIMIA / SANDRA)
================================================================================

8.1 Composants
  a) KIMIA LLM : modèle de langage financier africain (base Llama 3.1 70B ou
     équivalent ouvert), affiné par LoRA/QLoRA, quantifié (GGUF/AWQ) pour
     coûts réduits. Langues : fr, en, dioula, wolof, haoussa, twi, bamiléké,
     swahili, lingala (+ arabe).
  b) KIMIA VISION : OCR/KYC documents, vérification faciale, détection de
     faux documents, analyse de photo de sinistre.
  c) KIMIA AGENT : agents spécialisés (trading, crédit, support, vente,
     fraude, KYC) avec outils (API, base, recherche, calculatrice, exécuteur
     de code sandbox) et mémoire (court, long terme, épisodique, sémantique).
  d) SANDRA : superviseur/coordinateur/arbitre des IA, volets défensif et
     offensif (tests internes), analytics, rapports.
  e) KIMIA GUARD : fraude/AML temps réel (réseau de neurones sur graphe +
     Isolation Forest), score 0-100, gel préventif au-dessus de 85.
  f) Copilote : un seul agent qui pilote le compte sur tous les modules
     (remplace "l'IA qui dirige les 74 apps").

8.2 Architecture d'inférence (maîtriser le coût serveur)
  - Routeur de modèles : petit modèle (3-8B quantifié) pour 80 % des demandes
    (FAQ, navigation, résumés) ; grand modèle (70B) seulement pour l'analyse
    complexe. Décision par un classifieur de difficulté.
  - vLLM avec batching continu, cache de préfixes, cache sémantique des
    réponses fréquentes, streaming des tokens.
  - Exécution partielle sur l'appareil (petit modèle local) quand possible.
  - Files par priorité (VIP > Premium > Simple) ; dégradation gracieuse.
  - Limites : [À TRANCHER] la fondatrice veut une IA "illimitée" ; l'ancien
    plan prévoyait 33 messages/jour et limites par abonnement. Défaut
    technique : "usage équitable" = illimité en pratique pour les textes
    courts, avec plafond de sécurité anti-abus (ex. 500 requêtes/jour) et
    quotas souples sur le modèle 70B. Tout est en configuration, pas en code.

8.3 Données et entraînement
  Corpus : textes BCEAO/BEAC/COBAC, BRVM/BVMAC, Mobile Money, droit OHADA,
  langues africaines, dialogues de support (anonymisés), documents internes
  Axia. Objectif documenté : 2,4 trillions de tokens (long terme ; démarrer
  avec corpus ouverts + synthétiques). Pipeline : collecte -> nettoyage ->
  dédoublonnage -> filtrage qualité -> tokenisation -> pré-entraînement ou
  affinage -> évaluation -> déploiement. Outils : datasets/, scripts/,
  configs/, evaluations/, MLflow, versions de modèles signées.
  Évaluations obligatoires avant mise en prod : justesse financière,
  langues africaines, sécurité (jailbreak), biais, hallucinations, latence.
  Objectif qualité : au moins le niveau d'un grand modèle généraliste sur les
  domaines africains ciblés. [Cible, à mesurer avec benchmarks internes.]

8.4 Méthode FMV (fusion de modèles ouverts) - plan de la fondatrice
  1) Inventorier ~700 modèles/bibliothèques libres ; 2) vérifier chaque
  licence et la consigner ; 3) étudier/réécrire/améliorer ligne par ligne ;
  4) fusionner les parties communes dans "ZÉRO" (usage interne seulement,
  multi-licences, non exploitable commercialement) ; 5) découper Zéro en
  fragments, 1 mois d'étude par fragment, contrôle par inspecteur avec barème
  de 100 points + évaluations automatiques ; 6) créer "SANDRA 1" à partir de
  l'étude, avec SA PROPRE licence ; 7) IA suivantes = améliorations de Sandra ;
  8) l'IA finale génère 4 IA temporaires utilisées 2 ans.
  Garde-fou technique : un registre de provenance (qui a écrit quoi, depuis
  quelle source, sous quelle licence) pour que Sandra 1 reste exploitable
  commercialement. Les poids/code sous licence copyleft ne passent jamais en
  production sans validation juridique (filiale ASJ).

8.4b Planning IA open source (poids du modèle et agents)
  T1 : infrastructure GPU + registre de licences + pipeline de données.
  T2 : affinage KIMIA v1 (7-8B) + RAG financier + évaluations.
  T3 : KIMIA 70B + agents (crédit, fraude, KYC, support).
  T4 : copilote unifié + durcissement + audit externe.
  (Jalons à recaler sur la date réelle de livraison de janvier 2027.)

8.5 Sécurité de l'IA (guardrails)
  - Filtrage des entrées/sorties ; refus de conseil financier "garanti" ;
    avertissements de risque ; pas de données d'un client visibles pour un
    autre (isolation stricte du contexte et du RAG par utilisateur).
  - Les actions d'argent proposées par l'IA exigent une confirmation humaine
    (PIN/biométrie). L'IA ne peut jamais valider seule un transfert.
  - Journal complet des prompts/réponses (données personnelles masquées).
  - Anti-injection de prompt : contenus externes traités comme données.
  - Révision humaine des décisions de crédit refusées (droit de recours).

8.6 Serveur MCP Axia (connecteur personnalisé)
  Service MCP (code sur GitHub) exposant des outils en LECTURE d'abord :
  état du projet, journaux, tâches, documents. Auth par jeton à portée
  limitée ; liste blanche d'actions ; journal d'audit. Les outils d'écriture
  ne s'ajoutent qu'après revue. Une URL auto-hébergée qui parle à un modèle
  utilise une clé API officielle du fournisseur choisi : prévoir une
  variable AI_PROVIDER_KEY côté serveur, jamais côté client.

8.7 AXIA OS (noyau génératif) - existant à conserver
  Le fichier kimia_os_complete.py contient : noyau (processus, mémoire),
  AI Core (intentions -> génération de code), Code Engine (sandbox, scan AST,
  timeout 30 s), Module System (10 modules, rechargement à chaud), Chaos Shield
  (mutation périodique de configuration, blocage IP, niveaux de menace),
  AnomalyDetector (Isolation Forest). À industrialiser : remplacer les gabarits
  par appels au vrai LLM, isoler l'exécution dans conteneurs (gVisor/Firecracker),
  limiter le réseau et le disque, ressources par cgroups.

================================================================================
9. CRYPTOGRAPHIE ET SÉCURITÉ
================================================================================

9.1 Spécification à implémenter (noms réels)
  Transport      : TLS 1.3 uniquement, HSTS, certificats gérés (Let's Encrypt
                   ou CA), pinning de certificat dans l'app mobile (clés de
                   secours incluses, expiration documentée).
  Données au repos : AES-256-GCM (chiffrement d'enveloppe : clé de données par
                   enregistrement/fichier, chiffrée par une clé maître dans
                   KMS/HSM). Nonces uniques de 96 bits, jamais réutilisés.
  Mots de passe  : Argon2id (m=64 Mo, t=3, p=4 au minimum), sel unique,
                   "poivre" secret côté serveur. Jamais réversible.
  Code PIN       : 4-6 chiffres + limitation de tentatives + stockage dérivé
                   (pas de PIN en clair).
  Signatures     : Ed25519 (jetons, documents, mises à jour signées).
  Échange de clés: X25519 ; hybride post-quantique X25519 + ML-KEM-768
                   (Kyber, standard NIST FIPS 203) via liboqs/OpenSSL 3.5+.
                   Signatures post-quantiques : ML-DSA (Dilithium, FIPS 204)
                   pour les documents longue durée (cf. 07_SECURITE/dilithium).
  Intégrité      : HMAC-SHA-256 ou SHA3-512 ; comparaison à temps constant.
  JWT            : EdDSA (Ed25519) ou RS256 de préférence à HS256 ; kid pour
                   la rotation ; claims minimaux ; liste de révocation.
  Rotation des clés : clés de session/messagerie à rotation courte (la
                   documentation commerciale mentionne 3 minutes : applicable
                   aux clés de session éphémères ; clés maîtres : rotation
                   planifiée 90 jours + rotation immédiate sur incident).
  Aléa           : secrets.token_bytes / CSPRNG système uniquement.
  Couches multiples : une seule couche AES-256-GCM bien gérée suffit pour la
                   confidentialité+intégrité. Le code existant (KimiaVault
                   Supreme, 4 couches) peut servir de base de départ mais :
                   (a) renommer les couches selon l'algorithme réel,
                   (b) retirer toute allégation chiffrée du type "10^38 ans",
                   (c) remplacer "lock()" pour les mots de passe par Argon2id,
                   (d) corriger l'anti-rejeu (un message légitime ne doit pas
                       être rejeté à son premier déchiffrement ; le rejeu se
                       détecte sur l'enregistrement des nonces AU CHIFFREMENT
                       côté récepteur d'une requête, avec horodatage borné),
                   (e) supprimer les secrets par défaut du code.
  Vérifier par un audit externe avant la prod.

9.2 Gestion des secrets
  Coffre (HashiCorp Vault ou GCP Secret Manager), accès par identité de
  service, secrets injectés au démarrage, rotation automatique, aucune clé
  dans Git (scan gitleaks en CI). Variables critiques : AXIA_MASTER_KEY,
  AXIA_JWT_SECRET (ou clé privée Ed25519), DATABASE_URL, REDIS_URL,
  POSTGRES_PASSWORD, REDIS_PASSWORD, clés opérateurs, AI_PROVIDER_KEY.
  Génération : openssl rand -base64 48 (jamais de valeur d'exemple).

9.3 Défense en profondeur (14 couches visées, 07_SECURITE_GLOBALE)
  Post-quantique, zéro-confiance (chaque appel authentifié/autorisé),
  Sandra défensive, pots de miel, analyse comportementale, protection canaux
  auxiliaires/temps constant, mémoire (effacement des clés), HSM, canaris,
  anti-DDoS (CDN/WAF, limitation), arbre de Merkle (journal inviolable),
  liaison de session à l'appareil, "dead man switch".
  Concrètement à livrer : WAF + CDN (Cloudflare ou équivalent ; la fondatrice
  le trouve complexe : l'équipe configure tout et fournit un runbook),
  rate limiting, CAPTCHA adaptatif, détection d'anomalie, blocage IP, journal
  d'audit chaîné (hash de l'entrée précédente) et ancré périodiquement.

9.4 Application mobile
  FLAG_SECURE (anti-capture), détection root/jailbreak, intégrité de l'app
  (Play Integrity / App Attest), stockage Keychain/Keystore, biométrie,
  verrouillage après inactivité, obfuscation (R8/Hermes), HTTPS seul
  (cleartext interdit, sauf localhost en debug), aucune donnée sensible dans
  les logs ni le presse-papiers, deep links axia:// validés.

9.5 Chaos Shield (existant) - spécification de production
  Mutation contrôlée de l'EXTÉRIEUR (préfixes d'API temporaires, ports,
  limites) sans jamais casser les clients légitimes : les apps obtiennent la
  configuration courante via un canal authentifié ; intérieur stable (règles
  fixes, logs immuables, service continu). Réponses par niveau : LOW (log),
  MEDIUM (rate limit strict), HIGH (blocage 1 h + preuve de travail),
  CRITICAL (blocage + alerte + forensique), ATTACK (blocage permanent).

9.6 Réponse à incident
  Runbooks : fuite de clé, compte compromis, fraude massive, panne opérateur,
  attaque DDoS, perte de données. Récupération de compte : partage de secret
  Shamir 3 sur 5 (parcours "urgence"). Notification des autorités et des
  clients dans les délais légaux. Exercice de crise semestriel.

================================================================================
10. CONFORMITÉ TECHNIQUE (KYC, AML, DONNÉES)
================================================================================

10.1 KYC (3 niveaux)
  N1 : téléphone + e-mail, limite 200 000 FCFA/mois.
  N2 : CNI/passeport + selfie biométrique (KIMIA Vision), limite 1M FCFA/mois.
  N3 : justificatif de domicile + origine des fonds, illimité (hors limites
       réglementaires), vérification < 48 h.
  Délais N1-N2 < 3 minutes. Mise à jour KYC tous les 2 ans (6 mois pour
  Golden+). Canaux : app, webcam PC, agent physique (Nokia/USSD), photo
  smartphone. Vérification de liveness, comparaison faciale, contrôle MRZ,
  listes de sanctions/PEP. Revue humaine pour les cas incertains.
  [À TRANCHER] seuils : valeurs ci-dessus par défaut, à ajuster selon la
  réglementation de chaque région.

10.2 AML / LCB-FT
  Surveillance temps réel (règles + modèle). Déclaration automatique à
  l'autorité de renseignement financier (CENTIF/ANIF selon pays) pour toute
  transaction suspecte > 5 000 000 FCFA (seuil configurable). Gel préventif si
  score > 85. Rapport mensuel automatique au régulateur via API officielle.
  KYB pour comptes professionnels. Conservation des données : 10 ans pour les
  pièces de transaction (à confirmer par région).

10.3 Données personnelles
  Consentement explicite, finalités listées, droit d'accès/export/effacement
  (30 j max), DPO désigné, registre des traitements, analyses d'impact.
  Localisation : données africaines hébergées en priorité localement, réplique
  chiffrée en Europe ; aucun transfert vers les USA/Chine sans consentement
  explicite de l'utilisateur ET accord de la fondatrice. Minimisation : ne pas
  collecter la localisation sauf option. Pseudonymisation pour l'analytique.

10.4 Fiscalité (paramétrage)
  IS 30 %, TVA 18 % sur services numériques (Côte d'Ivoire ; taux par pays),
  taxes sur Mobile Money 0,2-5 % selon pays. Matrice fiscale par pays client
  (B2C/B2B) en table de config ; factures conformes générées automatiquement
  (23_BILLING).

10.5 Licences et statuts (impact technique)
  Chaque service reste désactivé dans un pays tant que le drapeau
  "licence_ok(pays, service)" est faux (15_CONFIG/features/flags.yaml). Un
  dossier de licence par service et par région est alimenté par la
  documentation technique (architecture, sécurité, KYC/AML, continuité).
  Rapports exigés : audits de sécurité, pen-tests, plan de continuité.

================================================================================
11. FRONTEND, MOBILE, DESIGN SYSTEM, PERFORMANCE
================================================================================

11.1 Écrans de l'app unique (référence : 24 écrans + parcours client)
  Login, Register (+KYC), Home/Dashboard, Wallet(s), Send/Receive/QR,
  Mobile Money, Markets, Trading, Invest, DeFi, Crypto, Cards, NFT, Loans,
  AI (KIMIA), Assurance, Santé, Agro, Énergie, Immobilier, Market, Chat/
  Groupes/Tontine, Academy, Rewards, Support/Réclamations, Profil/Sécurité,
  Paramètres (langue, notifications, 2FA, biométrie, thème, confidentialité).
  Schéma d'écrans "atomique" (AFRI-K Shop) : atomes -> molécules -> modules.

11.2 Design system (tokens)
  App : noir/bleu/or. Couleurs : #0E0E10 (fond), #1B2230 (surface),
  #D4A62A (or), or impérial #FFD200, or base #C8960C, émeraude #00D97E,
  saphir #0EA5E9, cramoisi #E84545, violet #8B5CF6. Opérateurs : MTN #FFCC00,
  Wave #1A73E8, Orange #FF6600, Moov #0066CC. Polices : Orbitron (titres),
  Share Tech Mono (chiffres), police système pour le corps.
  Sites web : FOND CLAIR (pas de noir). Thème sombre/clair sélectionnable.
  Plan Figma : 12 pages, 50+ écrans, 200+ icônes ; 20 cartes virtuelles, 300
  fonds d'écran, ~45 maquettes, logos (globe doré, "APG" encre/portefeuille
  réservé aux écrans d'erreur). Fichier tokens : src/theme/tokens.ts.

11.3 Budgets de performance (R4)
  - Taille APK/AAB < 30 Mo (modules chargés à la demande, images WebP/SVG).
  - Mémoire en usage normal < 150 Mo ; démarrage à froid < 2,5 s sur
    téléphone d'entrée de gamme (Tecno/Itel, Android 8+, 2 Go RAM).
  - Hermes activé, listes virtualisées, pas de rendu inutile (memo), images
    redimensionnées côté serveur, pagination, mise en cache locale.
  - Mode hors-ligne : lecture du solde/historique en cache, file d'actions
    synchronisée au retour du réseau (jamais d'argent hors-ligne sans
    validation serveur). Mode "léger" 2G/3G. Canal USSD pour téléphones de
    base (Nokia).
  - Tests de performance sur appareils réels avant chaque version.

11.4 Internationalisation
  fr, en, dioula, wolof, haoussa, swahili, arabe, lingala (+ twi, bamiléké).
  Fichiers JSON par langue (39_LOCALISATION), pluriels/formats de devise
  selon locale, droite-à-gauche pour l'arabe, traduction vérifiée par locuteurs.

11.5 Accessibilité
  WCAG AA, lecteur d'écran, tailles de police dynamiques, contrastes, voix
  (TTS), options pour malvoyants.

11.6 Sites web (norme 5 sites par service)
  Statique rapide (Astro/Next.js export), SEO, hreflang, accessibilité, en-tête
  commun avec sélecteur de services, pages juridiques, formulaires reliés à
  l'API, analytics respectueux (consentement). Livrables déjà fournis :
  AXIA_SITES_NORME_5.zip (34 sites) à compléter.

================================================================================
12. AXIA OS POSTE DE PILOTAGE (PC + TÉLÉPHONE)
================================================================================

12.1 Exigences (non négociables)
  - Application bureau (Electron/Tauri) + mobile : bureau, menu Démarrer,
    module "Pilotage", zones de travail.
  - Comptes créés par les RH uniquement ; rôles et droits par zone.
  - Bouton LANCER réservé à la haute autorité (double validation, journal
    d'audit, authentification forte). "Pas de simulation" : LANCER exécute
    réellement, étape par étape.
  - Enveloppe pilote : 2026 = préparation, budget 600 M FCFA (~1 M USD),
    surplus max 30 % (pilote 780 M FCFA) : contrats 20 %, publicité 15 %,
    fonds de secours 20 %, fonds 15 %, salaires 3 mois 20 %, marketing 10 %.
    (Ces répartitions alimentent le module budget.)
  - Pilote en janvier 2027 ; hors pilote = siège pays en ligne.

12.2 Modules
  Pilotage (tâches, jalons, états), RH (comptes, droits), Finance (budget,
  trésorerie), Conformité (licences, dossiers), Technique (déploiements,
  santé), IA (copilote), Documents (Drive), Journal d'audit.

================================================================================
13. PRODUITS SPÉCIFIQUES
================================================================================

13.1 KimiaPay (sous-projet d'Axia)
  Paiement/transfert panafricain. Stack : React Native + Node. Composants :
  moteur de taux AXIA (XAF), Canal AXIA à 3 niveaux, registre Mobile Money
  panafricain, frais 1 % (100-5 000 XAF), "Patrol Mesh" (surveillance des
  flux), "Value Engine" (spread FX, breakage, fuites de valeur). Opérateurs
  via PawaPay + connecteurs. Pas de simulation. Design noir/bleu/or, ~45
  maquettes, 20 cartes, 300 fonds d'écran.

13.2 AFRI-K Shop (marketplace vente/revente)
  3 apps (Simple, Pro, Admin) ; V2 cross-border Afrique <-> Monde (flux local,
  export, diaspora). Fonctions : catalogue, négociation, paiement Mobile
  Money, séquestre (escrow) jusqu'à livraison, suivi colis, avis, litiges.
  Commission 2,5 % (AXIA Market B2B, 2027).

13.3 AXIA Collab (MVP 6 semaines)
  React, Node.js, PostgreSQL, Socket.IO, Docker : messagerie d'équipe, tâches,
  fichiers, appels. Chiffrement de bout en bout optionnel (X25519 +
  AES-256-GCM / ChaCha20-Poly1305).

13.4 AXIA Nolva (éditeur de design type Canva, sans outil externe)
  Éditeur web (canvas : Konva/Fabric.js ou moteur maison), calques, texte,
  formes, bibliothèque d'assets, modèles, export PNG/PDF/SVG, animations et
  génération vidéo (timeline + rendu FFmpeg/WebCodecs), collaboration
  temps réel. Sert à produire les maquettes KimiaPay et AFRI-K Shop.

13.5 Jeux / autres chantiers (hors cœur financier, à planifier à part)
  Jeu pixel "Slime d'Afrique", RPG "FUSION : L'Ère des 22", Capafy (agent IA
  pour jeunes entrepreneurs), livres KDP. Ne pas mélanger avec le dépôt
  financier ; dépôts séparés.

================================================================================
14. INFRASTRUCTURE ET DEVOPS
================================================================================

14.1 Environnements
  dev, staging (copie anonymisée), prod. Config par environnement dans
  15_CONFIG/environnements/{dev,staging,prod}.yaml ; secrets hors Git.

14.2 Conteneurs et orchestration
  Un Dockerfile par service (image minimale, utilisateur non root, scan
  Trivy). docker-compose pour le local (API, Postgres 16, Redis 7, nginx).
  Kubernetes en prod : Deployment, Service, Ingress, ConfigMap, HPA
  (autoscaling), PodDisruptionBudget, NetworkPolicy (zéro-confiance),
  ressources requests/limits. Exemple actuel : 4 réplicas, 2 CPU/4 Go.
  Service mesh (Istio) pour mTLS interne.

14.3 CI/CD (GitHub Actions)
  build -> tests unitaires -> lint/types -> scan dépendances (pip-audit,
  npm audit) -> scan secrets -> scan SAST -> build image -> scan image ->
  déploiement staging -> tests E2E -> approbation manuelle -> prod (canari
  puis progressif) -> retour arrière automatique si taux d'erreurs élevé.

14.4 Bases de données
  PostgreSQL : réplication, sauvegarde quotidienne chiffrée + journaux WAL
  (restauration à un instant donné), test de restauration mensuel.
  RPO <= 5 min, RTO <= 1 h pour les services financiers. Redis en haute
  disponibilité avec mot de passe. Sauvegardes dans 3 juridictions/zones
  distinctes (chiffrées).

14.5 Réseau et edge
  CDN + WAF + anti-DDoS ; DNS redondant ; certificats automatiques ; domaines :
  axia-imperium.com, api., app., portal., ws., docs. ; API Gateway (Kong/
  Envoy/Apigee) avec auth, quotas, journaux.

14.6 Monitoring (08_INFRASTRUCTURE/8.5, 42_OBSERVABILITE)
  Métriques Prometheus + tableaux Grafana ; logs Loki ; traces Jaeger/
  OpenTelemetry ; alertes (Alertmanager -> SMS/WhatsApp/e-mail) ; sondes
  synthétiques ; RUM mobile ; tableau de bord KPI (revenus, utilisateurs
  actifs, transactions, churn, CAC/LTV, marge nette) pour le QG.

14.7 Coûts (priorité)
  Le serveur est trop cher à cause de l'IA : voir 8.2 (routage, quantification,
  cache). Utiliser des instances préemptibles pour l'entraînement, des GPU à
  la demande pour l'inférence, l'autoscaling à zéro la nuit pour les services
  non critiques, et des quotas budgétaires avec alertes.

14.8 Continuité d'activité
  Plan de reprise documenté, bascule de région, mode dégradé (lecture seule +
  paiements prioritaires), communication de crise.

================================================================================
15. TESTS, QUALITÉ, OBSERVABILITÉ
================================================================================

15.1 Pyramide de tests
  Unitaires (couverture >= 80 %, >= 95 % pour grand livre, crypto, frais),
  intégration (base réelle en conteneur), contrats API (Pact), E2E (Playwright
  web ; Detox mobile), charge (k6/Locust : objectif 1 000 req/s soutenues par
  service critique), sécurité (OWASP ASVS, pen-test externe), chaos
  engineering, tests de restauration.
15.2 Tests spécifiques financiers
  Propriétés : somme des débits = crédits ; solde jamais négatif sauf découvert
  autorisé ; idempotence (rejouer 10 fois = 1 effet) ; concurrence (100
  transferts simultanés sur un compte) ; arrondis ; conversion de devises ;
  rapprochement opérateur.
15.3 Définition de "terminé"
  Code revu, tests verts, doc à jour (API + runbook), migration réversible,
  métriques/alertes ajoutées, revue sécurité pour tout ce qui touche argent,
  données personnelles ou crypto.
15.4 Qualité IA
  Jeux d'évaluation versionnés ; seuils de non-régression ; revue humaine
  d'échantillons ; suivi des hallucinations et refus ; red-teaming.

================================================================================
16. PLAN DE LIVRAISON JUSQU'À JANVIER 2027
================================================================================

Hypothèse : l'équipe démarre dès réception. Les jalons sont par ORDRE ; ajuster
les dates à la taille réelle de l'équipe. Priorité = ce qui rend le pilote
exploitable en janvier 2027.

PHASE 0 - Fondations (semaines 1-2)
  Monorepo + CI/CD, environnements, Docker/K8s de base, secrets, Gateway,
  auth + comptes + RH, grand livre, base de données, observabilité minimale.
PHASE 1 - Cœur financier (semaines 3-6)
  Wallet, transferts P2P, KYC N1-N2, connecteurs Mobile Money (PawaPay +
  MTN/Orange/Wave/Moov) en sandbox puis live, rapprochement, frais, notifs,
  app unique (Simple) : login, wallet, envoi/réception, Mobile Money.
PHASE 2 - Produits (semaines 5-9)
  Cartes virtuelles, banque virtuelle (IBAN), trading/crypto/BRVM (courtier
  partenaire), invest/DeFi, crédit, rewards/parrainage, chat/tontine.
PHASE 3 - IA (semaines 4-10, en parallèle)
  Routeur de modèles, KIMIA v1 (affinage 7-8B), RAG, copilote, KIMIA GUARD
  (fraude/AML), scoring crédit, Vision KYC.
PHASE 4 - Poste de pilotage (semaines 8-10)
  AXIA OS Pilot (PC + mobile), droits RH, module Pilotage, bouton LANCER avec
  double validation, journal d'audit.
PHASE 5 - Durcissement (semaines 10-12)
  Audit crypto/sécurité externe, pen-test, charge, restauration, conformité
  (dossiers de licences), accessibilité, performance sur appareils bas de
  gamme, correction.
PHASE 6 - Pilote (janvier 2027)
  Déploiement progressif (canari), supervision 24/7, collecte des retours,
  corrections rapides. Pas d'ouverture publique avant la validation des
  licences concernées.
Hors scope initial : assurance, santé, agro, énergie, immobilier, NFT, marché
B2B (2027), Europe/USA, IPO.

================================================================================
17. ANNEXES
================================================================================

17.1 Constantes métier (valeurs par défaut, en configuration)
  KYC limites/mois : N1 200 000 ; N2 1 000 000 ; N3 illimité (FCFA).
  AML : déclaration > 5 000 000 FCFA ; gel si score > 85.
  Frais : voir 6.4. Staking : voir 7.3. Niveaux : voir 6.7.
  Tentatives de connexion : 5 échecs -> blocage 300 s (puis progressif).
  JWT : accès 1 h, refresh 30 j. Rate limit : 60 req/min.
  Taxes : TVA 18 % (CI), IS 30 %.
  Abonnements : Premium 2 000 XAF, VIP 10 000, Entreprise 50 000.
  Rewards : voir 7.8. Cumul de promotions : plafonné à -30 %.

17.2 Variables d'environnement (liste minimale)
  AXIA_ENV, AXIA_MASTER_KEY, AXIA_JWT_SECRET (ou JWT_PRIVATE_KEY),
  DATABASE_URL, REDIS_URL, POSTGRES_PASSWORD, REDIS_PASSWORD,
  PAWAPAY_API_KEY, MTN_MOMO_*, ORANGE_MONEY_*, WAVE_*, MOOV_*, WIZALL_*,
  UBA_*, FIREBASE_*, SENDGRID_API_KEY, TWILIO_*, AI_PROVIDER_KEY,
  KYC_PROVIDER_*, CARD_ISSUER_*, MARKET_DATA_*, SENTRY_DSN, ALLOWED_ORIGINS.
  Fichier .env.example fourni sans valeurs ; chaque service valide ses
  variables au démarrage et refuse de démarrer si une valeur est absente ou
  égale à une valeur d'exemple.

17.3 Inventaire du code déjà fourni (réutilisable comme point de départ)
  main.py               API FastAPI ~40 routes (données factices à remplacer)
  KIMIA_VAULT_SUPREME.py module de chiffrement (à corriger selon 9.1)
  kimia_os_complete.py  noyau/AI Core/Code Engine/Modules/Chaos Shield
  KIMIA_Neural_System   simulateur de formules (visualisation)
  WalletScreen.tsx, MobileMoneyScreen.tsx   écrans React Native
  AndroidManifest.xml, MainActivity/MainApplication.java, styles/strings/
  colors.xml, network_security_config.xml   base Android
  SVG : icônes, bannières, splash, 8 captures de principe
  docker-compose.yml, requirements.txt, buildozer.spec (prototype Kivy)
  Documents : business plan, pacte, NDA, conformité, gouvernance,
  constitution, bouclier juridique, délégation, charte SPV
  Arborescences : 55 blocs (script + arbre), parcours client 00-12, V5.1
  (4 blocs : imports, backend 43 domaines, frontend, infrastructure)
  Nettoyage requis : de nombreux index.html "Nextgen" en doublon (prototypes
  anciens) -> les fusionner/supprimer ; les chiffres affichés (ex. 1 250 400
  clients, flux 34 865 000 FCFA) sont des maquettes, pas des données réelles.

17.4 Incohérences relevées dans les sources (valeurs par défaut retenues)
  - Prix/actifs : 11 (doc API) vs 15 (plan) -> 15 actifs.
  - Pools DeFi : 4 (code) vs 7 (doc) -> 7 pools.
  - Niveaux : BASIQUE/GOLDEN vs BRONZE..OMEGA -> 5 niveaux.
  - Parrainage : 1 000 vs 25 000 XAF -> 1 000 (config).
  - Taux de crédit : plusieurs tables -> table unique en config + TAEG.
  - Frais transfert : 0,1 % (P2P) vs 1 % (KimiaPay) -> deux produits, deux
    lignes de config.
  - Pays d'origine : Côte d'Ivoire (documents) vs Congo-Brazzaville (projet) ->
    siège opérationnel Brazzaville ; le droit/juridiction des documents sera
    validé par un avocat (OHADA).
  - Débits : "pas de lancement avant janvier 2027" vs plan 2025-2026 des
    documents -> la date de référence est JANVIER 2027.

================================================================================
18. DÉCISIONS OUVERTES ET VALEURS PAR DÉFAUT
================================================================================
  [1] Hébergeur local des données -> GCP europe-west1 + réplique, puis local.
  [2] Quotas IA -> usage équitable, plafond anti-abus, quotas souples sur 70B.
  [3] Langage des services du parcours client -> Python/TS, Go si charge.
  [4] Modèle de courtage trading -> courtier/distributeur au départ.
  [5] Frais et taux finaux -> tables de config, valeurs de 17.1.
  [6] Seuils KYC par région -> valeurs de 17.1, ajustables.
  [7] Émetteur de cartes / banque partenaire -> à contractualiser ; interfaces
      d'abstraction prêtes (CardIssuer, BankRail) pour changer sans refonte.
  [8] Choix Kafka vs RabbitMQ -> Kafka pour événements financiers, Celery pour
      tâches.
  [9] Electron vs Tauri pour le poste de pilotage -> Tauri (plus léger).
  [10] Fournisseur KYC/biométrie -> interface KycProvider ; implémentation
       interne (KIMIA Vision) + option prestataire.
  Pour toute autre question : appliquer le principe le plus SÛR (sécurité >
  conformité > fiabilité > coût > rapidité), l'écrire dans un fichier
  DECISIONS.md du dépôt avec date et justification, et continuer.

================================================================================
FIN DU DOSSIER - AXIA IMPERIUM KIMIA GLOBAL
© LESSIKA DELUI-LOGICK - AXIA Global Labs - Digital Private Property
================================================================================