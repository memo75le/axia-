# MP01 Finance — noyau comptable V1

## Intention
Construire le premier noyau métier exécutable d'AXIA Finance, sans interface, sans route API et sans prestataire. Le premier périmètre fiable est le registre comptable interne en partie double, base nécessaire avant d'ajouter paiements, crédit, trésorerie ou marchés.

## Objectifs
- Représenter les montants en unités mineures entières et une devise explicite.
- Valider les comptes et les écritures comptables.
- Imposer l'équilibre débit/crédit par écriture et l'unicité des devises dans une écriture.
- Fournir un journal append-only immuable avec protection contre les doublons d'identifiant et de clé d'idempotence.
- Calculer les soldes selon le côté normal du compte.
- Couvrir les invariants par des tests automatisés.

## Hors périmètre
- Paiement, transfert, remboursement ou règlement réel.
- API HTTP, routes, authentification, base de données, prestataire, conversion FX, intérêt, fiscalité, conformité ou connexion bancaire.
- Présenter le journal en mémoire comme un stockage durable.

## Approches
1. **Noyau de domaine pur (retenu)** : fonctions déterministes Node.js, sans dépendance, testables et indépendantes du stockage. Adapté au dépôt actuel et permet une future intégration contrôlée.
2. Service HTTP + base de données : prématuré, car les contrats API originaux, le modèle de persistance approuvé et l'environnement ne sont pas fournis.
3. Simulateur de paiement : rejeté, car il risquerait de confondre simulation et opération financière.

## Architecture retenue
Modules séparés pour comptes, montants et journal. Les montants sont des entiers sûrs en unités mineures ; aucune arithmétique monétaire en flottants. Chaque écriture contient au moins deux lignes, une seule devise, des montants strictement positifs et un total débit égal au total crédit. Le journal ajoute uniquement des écritures validées et refuse les identifiants et clés d'idempotence déjà utilisés.

## Contraintes
- Node.js >=20, ES modules, aucune dépendance ajoutée.
- AXIA Finance (MP01) reste l'unique autorité comptable et financière.
- Aucun endpoint API ne sera inventé.
- Aucune opération financière réelle n'est activée.
- Les écritures du journal sont immuables dans le processus ; la durabilité nécessitera une base de données et des contrôles séparés.

## Risques et éléments manquants
- [À FOURNIR] Plan comptable AXIA validé, règles multi-devises/FX, précision par devise, règles d'arrondi, politique de clôture et de correction.
- [À FOURNIR] Contrats API originaux, responsables métier et exigences réglementaires des pays servis.
- [ALERTE] Ce noyau ne constitue ni un système bancaire, ni un grand livre de production, ni un système de paiement certifié.
- [HYPOTHÈSE] Les montants sont exprimés dans l'unité mineure de leur devise ; le plan comptable fixe le côté normal de chaque compte.

## Critères d'acceptation
Tests couvrant montants invalides, devises invalides, comptes, écritures déséquilibrées, montants non positifs, devises mélangées, doublons, idempotence, immutabilité et soldes. Aucun test ne doit prétendre qu'une transaction réelle a eu lieu.
