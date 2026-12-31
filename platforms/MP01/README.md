# MP01 — AXIA Finance

Identifiant canonique de la plateforme financière AXIA ; il reste stable.

## Positionnement dans le groupe

MP01 AXIA Finance est une **plateforme technique et métier financière mutualisée** du groupe. Elle n'est pas la filiale AXIA Banques et ne remplace pas la propriété métier de ses applications.

- **AXIA Banques** est une filiale d'AXIA.
- **KimiaPay** est l'application financière appartenant à AXIA Banques.
- Les services Banque, Wallet, Paiements, Transferts, Trading, Investissement, Crypto, Crédit et Banque Pro sont proposés sous la responsabilité métier d'AXIA Banques.
- MP01 fournit les capacités financières mutualisées, notamment le Payment Core, le grand livre, les écritures, le rapprochement et les règlements, selon les droits et contrats validés.

Voir [la décision de propriété AXIA Banques / KimiaPay](../../docs/architecture/AXIA-BANQUES-KIMIAPAY-OWNERSHIP.md).

## Périmètre métier documenté

Wallet multidevises, IBAN, Mobile Money, cartes virtuelles, transferts P2P, trading crypto/BRVM/BVMAC, DeFi et staking, microfinance, prêts, tontine numérique et KYC/AML.

**Origine et fiabilité :** périmètre repris des documents AXIA fournis. Il s'agit d'une proposition de cadrage, pas d'une spécification métier validée.

## Structure du module

- [api/](api/README.md)
- [web/](web/README.md)
- [domain/](domain/README.md)
- [tests/](tests/README.md)

## État réel

**Prototype sandbox limité.** Le noyau wallet est relié à des routes de développement désactivées par défaut ; pas de persistance ni d'intégration financière. Le contrat métier peut aussi être prévisualisé sans sauvegarde.

Les mouvements financiers réels, paiements et transferts restent désactivés tant que les intégrations, contrôles et validations requis ne sont pas terminés.

## Chemins existants dans le dépôt

- [Noyau métier wallet en mémoire](../../backend/app/platforms/mp01/wallet.py)
- [Contrat métier de cette plateforme](../../backend/app/platforms/mp01/domain.py)
- [Source détaillée des périmètres proposés](../../docs/AXIA-PLATEFORMES-MP01-MP20.md)
- [Registre des 20 plateformes](../../database/seeds/0001_platforms.sql)
- [Schéma canonique](../../database/migrations/0001_core.sql)
- [Routes génériques de liste et détail](../../backend/app/main.py)
- [Contrats validables sans persistance](../../backend/app/platforms/domain_registry.py)
- [Profil d'ingénierie partagé](../../backend/app/core/platform_engineering.py)
- [Standards d'ingénierie](../../docs/ENGINEERING-STANDARDS.md)
- [Matrice polyglotte](../../docs/POLYGLOT-LANGUAGES.md)
- [Accès au registre PostgreSQL](../../backend/app/db.py)
- [Tests d'intégration du registre](../../backend/tests/test_db_integration.py)
- [État réel du dépôt](../../docs/STATUS-REAL.md)
- [Registre documentaire](../../docs/PLATFORM-REGISTRY.md)

Ces composants sont mutualisés : leur présence ne signifie pas que les fonctions propres à cette plateforme sont disponibles.

## Références sectorielles

Voir les [références d'étude sectorielles](../../docs/PLATFORM-REFERENCE-RESEARCH.md). Elles ne sont ni des exigences validées ni des intégrations effectuées.
