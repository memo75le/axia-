# Registre des connecteurs AXIA

Ce registre transforme l'inventaire du dossier technique en contrats de configuration. Il ne prétend pas que les fournisseurs ont déjà accordé un accès API ou qu'une intégration réseau est opérationnelle.

## Inventaire

| Famille | Connecteurs prévus | Priorité / état |
|---|---|---|
| Paiement agrégé | PawaPay | Agrégateur prioritaire ; accès et contrat à obtenir |
| Mobile Money direct | MTN MoMo, Wave, Orange Money, Moov, Wizall, UBA Leo | Secours après l'agrégateur |
| Mobile Money complémentaire | Airtel Money, M-Pesa | Selon pays et disponibilité contractuelle |
| Banque | BankRail / banque partenaire | Partenaire et spécification API à confirmer |
| Cartes | CardIssuer / BIN sponsor Visa ou Mastercard | Émetteur partenaire, PCI-DSS et 3-D Secure requis |
| Identité | KYC Provider, KIMIA Vision interne | Prestataire optionnel ; KIMIA Vision interne à développer et auditer |
| Intelligence artificielle | AI Provider | Fournisseur à choisir ; clé officielle côté serveur |
| Notifications | Firebase, SendGrid, Twilio | À configurer selon les comptes et contrats |
| Marchés | Market Data Provider | Source de données et droits d'utilisation à contractualiser |
| Observabilité | Sentry | Optionnel |
| Agentique | Serveur MCP AXIA | Lecture seule au départ ; jetons à portée limitée et audit |

## Contrat commun Mobile Money

Les adaptateurs de paiement doivent exposer les opérations suivantes, avec types et erreurs documentés :

- `initiate_deposit(user, phone, amount, currency)`
- `initiate_withdrawal(user, phone, amount, currency)`
- `get_status(ref)`
- `handle_webhook(payload, signature)`
- `reconcile(date)`

Machine d'état : `CREATED -> PENDING -> SUCCESS | FAILED | EXPIRED | REVERSED`. Vérifier signature, anti-rejeu et idempotence des webhooks. Aucun crédit au grand livre avant confirmation serveur du succès. Un retrait doit réserver les fonds avant l'appel fournisseur.

## Règles d'activation

1. Tous les connecteurs sont en `sandbox` par défaut.
2. Aucun secret dans Git, le navigateur, les applications mobiles, les journaux ou les tests. Utiliser les variables d'environnement et un coffre de secrets.
3. La présence d'une variable ne prouve ni la validité d'une clé ni le bon fonctionnement du fournisseur.
4. Le passage en `live` exige contrat, identifiants de production, tests de conformité, revue sécurité, rapprochement, approbation explicite et activation par environnement.
5. Aucun transfert, dépôt, retrait, émission de carte ou action financière ne peut être exécuté par un agent IA sans confirmation humaine forte.
6. Le serveur MCP commence en lecture seule (état projet, journaux, tâches, documents). Les outils d'écriture restent désactivés jusqu'à revue.
7. Les simulateurs sont réservés aux tests. Ils ne doivent jamais être présentés comme des fournisseurs réels en production.

## Statut de cette livraison

Le dépôt contient le registre canonique, les noms de variables, un modèle `.env.example`, des contrôles de configuration et des tests unitaires. Les clients HTTP propres à chaque fournisseur, les signatures/webhooks réels et les appels API ne sont pas activés : ils nécessitent les spécifications officielles, comptes marchands et clés des fournisseurs. Les partenaires bancaires et cartes restent à contractualiser.
