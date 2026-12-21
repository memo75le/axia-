# AXIA — Code existant dans le projet

Inventaire des éléments présents dans les fichiers du projet AXIA, avec leur état réel.

## Backend FastAPI (`main.py`, v3.0.0)

- Auth : register, login, logout, refresh (JWT HS256, 8 h).
- Wallet : balance, qr, total-balance ; transferts : send, history.
- Mobile Money : providers (MTN, Wave, Orange, Moov, Wizall, UBA Leo), deposit, withdraw, status.
- Trading : prices (15 actifs), buy, sell, swap.
- IA : chat, analyze-portfolio, investment-advice.
- Investissement, DeFi (pools, stake), cartes virtuelles, KYC, IBAN, profil, types de prêts, health.
- **État réel** : routes avec données de démonstration et TODO (pas de base de données, login sans vérification de mot de passe, réponses IA codées en dur). Les valeurs secrètes par défaut doivent être remplacées.

## KIMIA Vault Supreme (`KIMIA_VAULT_SUPREME.py`)

Chiffrement en couches (AES-256-GCM, ChaCha20-Poly1305, deux couches supplémentaires), dérivation Scrypt + Argon2id, HMAC-SHA3-512, anti-rejeu, limitation de tentatives, RSA-4096 et Ed25519.

- **État réel** : la « couche XSalsa20 » est de l'AES-GCM et la « couche Kyber » est du ChaCha20 (simulations indiquées dans le code). Les affirmations du type « 10^38 années » sont du marketing, pas une preuve. À faire relire par un cryptographe avant tout usage financier. Le mot de passe utilisateur ne doit pas être « chiffré » mais haché (Argon2id).

## KIMIA OS (`kimia_os_complete.py`)

Noyau (processus, mémoire), AI Core (templates de génération de code, pas de LLM branché), Code Engine (exécution sandbox avec scan statique), Module System (10 modules intégrés), Chaos Shield (mutation de configuration, détection d'anomalies Isolation Forest). Tests intégrés.

## Prototype neuronal (`KIMIA_Neural_System.jsx`)

Simulation React d'un neurone avec sous-agents, bus, formules KIMIA (accélérations, SAG, EEI, synchronisation de phase).

## Application mobile (React Native)

`WalletScreen.tsx`, `MobileMoneyScreen.tsx` ; Android : manifeste (`com.axia.imperium.kimia`), `MainActivity`, `MainApplication`, styles, couleurs (palette noir/or), animations, configuration réseau (HTTPS uniquement), icônes et splash SVG, 16+ icônes de services, bannières, 8 captures d'écran (SVG).

## Déploiement et documentation

`docker-compose.yml` (API x4, PostgreSQL 16, Redis 7, Nginx), `requirements.txt`, `DEPLOY.md`, `API.md`, `LEGAL.md`, `README.md`, `README_COMPLET.md`.

## Prototypes Nextgen Global

Plusieurs `index.html` (portefeuille, QG, accueil), `newfile.py` (lancement Colab), `buildozer.spec`. Les chiffres du QG (clients, flux) sont des valeurs d'exemple.

## Points d'attention

- Les PDF d'identité parlent d'un projet souverain basé à Brazzaville (Congo), alors que le Pacte et le Business Plan situent le siège à Abidjan (Côte d'Ivoire). À harmoniser.
- Les documents qualifient le projet de « pré-incorporation », mais le pacte cite un RCCM avec numéro à compléter.
- Les chiffres d'API.md et de main.py diffèrent (par exemple taux des prêts, APY des projets, assets). À aligner sur une source unique.
- Aucun paiement réel n'est connecté.
