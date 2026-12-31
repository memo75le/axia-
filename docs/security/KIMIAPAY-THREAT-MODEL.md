# KimiaPay — modèle de menace initial

**Statut :** SPECIFIED / analyse documentaire initiale  
**Date :** 31 décembre 2026  
**Périmètre :** interface de préparation `apps/kimia-pay/`, registre de propriété et contrats financiers existants.

> Ce document est un modèle de menace initial basé sur les fichiers visibles dans le dépôt. Il ne constitue ni un audit de sécurité indépendant, ni une certification, ni une preuve de conformité.

## 1. Contexte et actifs à protéger

KimiaPay est l'application financière appartenant à la filiale AXIA Banques. Elle prévoit de regrouper les services Banque, Wallet, Paiements, Transferts, Trading, Investissement, Crypto, Crédit et Banque Pro.

Actifs futurs ou présents :
- identifiants, sessions et facteurs d'authentification ;
- données de profil et d'éligibilité ;
- comptes, relevés, soldes et historiques ;
- mouvements de wallet et instructions de transfert ;
- ordres, positions et historiques de trading ;
- données d'investissement et de crédit ;
- données KYC/KYB, justificatifs et décisions de conformité ;
- clés API, secrets de prestataires, clés de signature webhook ;
- écritures du grand livre, rapprochements, journaux d'audit et reçus.

## 2. État réel constaté

- `apps/kimia-pay/index.html` est une interface statique de préparation.
- `apps/kimia-pay/app.js` ne réalise pas d'appel financier.
- Aucun compte, solde, fournisseur ou transfert réel n'est connecté dans l'interface.
- `src/payment-architecture.js` documente des contrats logiques, mais `liveProviders` est vide et `productionEnabled` vaut `false`.
- Le prototype wallet MP01 est limité au sandbox et n'est pas un compte bancaire.
- Les routes API officielles et les fournisseurs réels ne sont pas prouvés dans le périmètre examiné.

**Conséquence :** l'interface actuelle n'expose pas de flux transactionnel réel. Les risques ci-dessous concernent principalement la conception future et les risques d'une évolution non contrôlée.

## 3. Frontières de confiance

1. Navigateur / appareil du client — environnement non fiable.
2. Frontend KimiaPay — interface non autoritaire ; ne doit jamais décider seule d'un solde ou d'un statut payé.
3. Backend AXIA Banques — futur point d'application des règles métier, authentification et permissions.
4. MP01 AXIA Finance — système financier technique de référence pour Payment Core, ledger et rapprochement.
5. Prestataires externes — banque, Mobile Money, acquéreur carte, marchés, conservation crypto et crédit ; non fiables par défaut jusqu'à contractualisation et vérification.
6. Console opérateur — accès privilégié à séparer du parcours client.

## 4. Menaces principales (STRIDE)

| Menace | Scénario | Mesure de conception / contrôle |
|---|---|---|
| Usurpation | vol de compte, session ou identité opérateur | MFA adapté au risque, rotation/révocation des sessions, authentification forte et détection d'anomalies |
| Altération | modification du montant, bénéficiaire ou devise côté navigateur | validation serveur, calcul des montants côté serveur, signature et idempotence |
| Répudiation | contestation d'un transfert ou ordre | journal d'audit append-only, identifiants de corrélation, horodatage et preuve fournisseur |
| Divulgation | exposition de KYC, soldes, IBAN, portefeuilles ou positions | chiffrement en transit/au repos, minimisation, cloisonnement par client et rôle, masquage des logs |
| Déni de service | épuisement des API, OTP, cotations ou webhooks | quotas, rate limiting, délais, files bornées, circuit breakers et procédures de reprise |
| Élévation de privilèges | opérateur support accédant aux opérations ou données sensibles | RBAC/ABAC serveur, séparation des tâches, moindre privilège et approbation multi-acteurs |

## 5. Contrôles obligatoires avant toute intégration

### Identité et accès
- authentification et gestion de session côté serveur ;
- MFA pour opérations et rôles sensibles ;
- autorisation par ressource, client, organisation, pays et finalité ;
- révocation, expiration, rotation et journalisation des sessions ;
- protection contre CSRF, XSS, injection et fixation de session selon les flux.

### Paiements et transferts
- montants entiers en unités mineures et devise explicite ;
- idempotence pour intention, capture, annulation et remboursement ;
- confirmation serveur authentifiée ; jamais de validation par simple redirection ;
- signature, horodatage, anti-rejeu et vérification de provenance des webhooks ;
- rapprochement entre instruction, confirmation fournisseur et écritures MP01 ;
- plafonds, vélocité, listes de contrôle et gestion des exceptions.

### Wallet, trading, investissement et crypto
- séparer soldes bancaires, soldes wallet, actifs conservés et positions ;
- ne jamais afficher une cotation ou valeur estimée comme un solde garanti ;
- appliquer les règles de suitability/éligibilité et d'autorisation requises ;
- séparer les clés de conservation et secrets des services web ;
- interdire les retraits ou ordres sans authentification renforcée et contrôles serveur.

### Données et exploitation
- classification des données et collecte minimale ;
- chiffrement, gestion des clés hors dépôt et rotation ;
- audit protégé, surveillance et alertes ;
- sauvegardes chiffrées et tests de restauration ;
- plan d'incident, de révocation fournisseur et de retour arrière ;
- tests d'isolation multi-organisation et de contrôle d'accès.

## 6. Tests de sécurité à prévoir

| ID | Test | Critère |
|---|---|---|
| KP-SEC-001 | accès sans session | refus serveur |
| KP-SEC-002 | accès au compte d'un autre client | refus et événement d'audit |
| KP-SEC-003 | modification du montant côté navigateur | montant recalculé / requête rejetée |
| KP-SEC-004 | webhook invalide ou rejoué | rejet sans écriture financière |
| KP-SEC-005 | double soumission d'une opération | une seule opération logique |
| KP-SEC-006 | rôle support tente un transfert | refus par défaut |
| KP-SEC-007 | lecture de données KYC hors périmètre | refus et audit |
| KP-SEC-008 | prestataire indisponible / timeout | état non confirmé, reprise sûre |
| KP-SEC-009 | écart de rapprochement | alerte et traitement manuel contrôlé |
| KP-SEC-010 | secret recherché dans frontend et historique Git | aucun secret présent |

## 7. Conditions de sortie

KimiaPay ne peut passer à un statut transactionnel que lorsque :
- le backend AXIA Banques est connecté et revu ;
- les contrats API sont issus des sources officielles vérifiées ;
- chaque prestataire est autorisé, contractualisé et testé en sandbox ;
- les tests d'identité, d'autorisation, d'isolation, d'idempotence et de rapprochement réussissent ;
- les obligations réglementaires applicables sont confirmées pour chaque pays et service ;
- la supervision, la gestion d'incident, les sauvegardes et la restauration sont démontrées ;
- le propriétaire valide le lancement.

## 8. Risques résiduels et éléments à fournir

- [À FOURNIR] inventaire exact des API et exports d'intégration originaux ;
- [À FOURNIR] architecture backend cible et modèle de données financier approuvé ;
- [À FOURNIR] liste des prestataires et contrats ;
- [À FOURNIR] matrice pays / services / licences / responsables ;
- [À FOURNIR] politique KYC/KYB, AML, fraude, conservation et réclamations ;
- [À FOURNIR] résultats de tests d'intrusion et de revue indépendante.

**Conclusion :** le prototype doit rester non transactionnel. Cette analyse prépare les contrôles à construire ; elle ne prouve pas que ces contrôles sont déjà implémentés.
