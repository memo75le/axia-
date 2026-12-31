# AXIA Enterprise Core v1 — Livraison opérationnelle

## Objectif
Construire un vrai socle exécutable, testé et sécurisé conforme à la documentation technique des plateformes AXIA (`v1.0`), reliant la base PostgreSQL, le backend FastAPI `/v1` et le poste de travail web `/enterprise/`.

## Ce qui est livré dans cette branche (`axia/enterprise-core-v1`)

### 1. Base de données PostgreSQL 16 (`database/migrations/0003_enterprise_core.sql`)
- 20 tables normalisées dans le schéma `axia` : `users`, `otp_codes`, `user_sessions`, `kyc_cases`, `ledger_accounts`, `journals`, `ledger_entries`, `transfers`, `payment_requests`, `transfer_disputes`, `momo_operations`, `shop_listings`, `shop_orders`, `enterprise_orgs`, `enterprise_memberships`, `enterprise_channels`, `enterprise_messages`, `enterprise_employees`, `subsidiary_records`, `enterprise_audit_log`.
- Déclencheurs PostgreSQL `prevent_ledger_mutation()` rendant `journals`, `ledger_entries` et `enterprise_audit_log` strictement **ajout seul** (toute tentative d’`UPDATE` ou `DELETE` est rejetée au niveau SQL).

### 2. Socle backend `/v1` (`backend/app/enterprise/`)
- **Sécurité (`security.py`)** :
  - Hachage **Argon2id** des mots de passe et codes PIN (`argon2-cffi`).
  - Chiffrement **AES-256-GCM** des numéros de pièces d’identité KYC (`cryptography`).
  - Aucun secret par défaut : démarrage `/v1` refusé (`503`) si `AXIA_ENTERPRISE_JWT_SECRET` ou `AXIA_PII_ENCRYPTION_KEY` manque ou fait moins de 32 octets.
  - Jetons d’accès courts (15 min) + jetons de renouvellement révocables avec rotation.
- **Grand livre à double entrée (`ledger.py`)** :
  - Montants exclusivement en **entiers XAF** (jamais de flottants).
  - Invariant global vérifié (`sum(debits) == sum(credits)`).
  - Règle de frais de transfert : `1 %`, minimum `100 XAF`, maximum `5 000 XAF`.
  - En-tête `Idempotency-Key` obligatoire sur toute opération d’argent (rejeu sûr, conflit `409`).
  - Annulation par écriture inverse équilibrée (jamais de suppression).
- **Identité, KYC & AXIA Banques (`banking.py`)** :
  - Inscription, OTP 6 chiffres (5 min, 3 essais max), verrouillage après 5 échecs de connexion.
  - KYC chiffré, revue par un contrôleur distinct, plafonds progressifs par niveau.
  - Transferts, demandes de paiement (expiration 7 jours, paiement unique), litiges.
  - Mobile Money **PawaPay sandbox** (`MTN_MOMO_COG`, `AIRTEL_COG`) : webhook idempotent, réservation de fonds avant retrait et restitution automatique en cas d’échec, rapprochement quotidien avec détection d’écarts.
  - Cartes virtuelles tokenisées (blocage immédiat), investissement (risques acceptés, refus après clôture), ordres de trading idempotents.
- **Écosystème complet (`ecosystem.py` & `router.py`)** :
  - **AFRI-K Shop** : modération, modification réservée au vendeur, stock atomique anti-survente, séquestre libéré une seule fois par code de remise.
  - **AXIA Entreprise** : isolation multi-organisations stricte, canaux réservés aux membres, départ RH révoquant immédiatement toutes les sessions actives.
  - **AXIA IA** : marquage IA obligatoire, garde-fou de confirmation humaine sur toute opération d’argent, base documentaire à droits vérifiés (document supprimé non cité), évaluations reproductibles.
  - **Filiales & outils internes** : IMNA (anti-double réservation), A-I Kimia Solar (calculateur de dimensionnement PV + batterie) & BTP (garde-fou budget), Agri-Tech (sync versionnée + anti-survente), ASJ Juridique (ACL client/juriste), Éducation (quiz corrigé serveur + certificat), ADT Santé (consentement, isolement patient, ordonnance obligatoire, échantillons horodatés), AXIA Dev Technologie, AXIA OS Pilot (apps par rôle + lancement réservé `high_authority`), AXIA Nolva (verrouillage optimiste de versions + export).

### 3. Poste de travail web (`apps/axia-enterprise/`)
- Servi sur `/enterprise/` par le backend FastAPI.
- Thème clair sobre conforme à la section 8 (fond clair, une couleur dominante + un accent, WCAG 2.2 AA, sans emoji, sans persistance sensible en `localStorage`).
- Connecté directement aux vraies routes `/v1` avec balance comptable en direct.

## Ce qui reste bloqué hors code (décisions / partenaires externes)
- `[À FOURNIR]` Agrément ou partenariat PSP agréé zone CEMAC (nouveaux règlements décembre 2026) avant toute activation d’argent réel.
- `[À FOURNIR]` Accès réels PawaPay (production), émetteur de cartes agréé et intermédiaire de marché agréé.
- `[À FOURNIR]` Déploiement production et secrets gérés (HSM/KMS) après validation humaine.
