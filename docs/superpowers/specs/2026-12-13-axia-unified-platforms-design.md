# AXIA — Architecture unifiée des trois premières plateformes

Date : 2026-12-13
Statut : proposition à valider avant implémentation
Périmètre : AXIA CENTRAL, AXIA FINANCE et AXIA MARKET

## Intention

Construire les trois premières plateformes du groupe comme un écosystème cohérent : un compte AXIA unique, une navigation commune et des services partagés, tout en isolant les responsabilités, les données et les permissions de chaque produit.

## Objectifs

- Permettre à un utilisateur de se connecter une fois avec AXIA ID et d'accéder aux produits auxquels il est autorisé.
- Faire d'AXIA CENTRAL le portail d'accueil, de navigation et de pilotage.
- Préparer AXIA FINANCE pour les parcours bancaires, wallet, paiements, bourse, trading et investissements, sans exécuter d'opération réelle avant validation des prestataires et obligations applicables.
- Faire d'AXIA MARKET une marketplace d'intermédiation : vendeurs tiers, acheteurs, catalogues, commandes, commissions, livraison et litiges.
- Garder une séparation nette entre identité, finance, commerce et administration.
- Prévoir des exigences réglementaires configurables par pays, produit et activité, avec blocage par défaut si une validation manque.

## Hors périmètre de cette première livraison

- Aucune ouverture de compte bancaire réelle, conservation de fonds, exécution d'ordre boursier ou transfert réel.
- Aucun encaissement, versement ou paiement marchand réel.
- Aucune déclaration de licence, agrément ou conformité non démontrée.
- Aucun import ou invention de routes API : les contrats officiels restent à fournir.
- Aucun déploiement de production ni fusion automatique dans main.

## Approches considérées

1. Trois plateformes indépendantes : séparation simple au départ, mais duplication de l'identité et des contrôles, expérience incohérente.
2. Une application monolithique unique : partage facile, mais couplage fort entre les activités commerciales, financières et centrales.
3. Écosystème modulaire avec AXIA ID et services communs : identité et socle partagés, interfaces et domaines séparés. Approche retenue car elle soutient l'expansion sans mélanger les responsabilités.

## Architecture retenue

- AXIA ID : identité centrale, inscription, connexion, récupération de compte, MFA, sessions et consentements. Les autorisations sont vérifiées côté serveur.
- AXIA CENTRAL : portail, tableau de bord, catalogue des plateformes, notifications, profil et accès selon permissions.
- AXIA FINANCE : domaines isolés pour wallet, paiements, banque, marchés et investissements. Chaque module possède son statut d'activation et ses contrôles.
- AXIA MARKET : comptes vendeur/acheteur liés à AXIA ID, boutiques, catalogue, recherche, commandes, commissions, livraison, retours et litiges.
- AXIA CORE : API gateway ou façade de services, journal d'audit, notifications, configuration, observabilité et intégrations.
- Backend : services HTTP versionnés et contrats OpenAPI uniquement après import et validation des sources officielles. Les routes historiques annoncées (~7 000) ne doivent pas être reconstituées par supposition.
- Données : séparation logique stricte par domaine; aucun accès direct du navigateur aux bases de données ou secrets.
- Frontend : conserver le socle HTML/CSS/JavaScript natif actuel tant qu'un besoin démontré ne justifie pas une migration.

## Sécurité et réglementation

- Refus par défaut : toute capacité sensible est désactivée tant que ses contrôles et validations ne sont pas établis.
- Séparer authentification (qui est connecté) et autorisation (ce qu'il peut faire).
- MFA obligatoire pour rôles privilégiés et opérations à risque, après mise en place du backend.
- Tracer les événements de sécurité et les changements de droits.
- Aucune donnée réelle financière dans les environnements de démonstration.
- Les exigences réglementaires seront inscrites dans un registre versionné par pays, service, activité, source, date de vérification, responsable et état. Un changement de réglementation déclenche une revue avant activation.
- Les activités financières ne seront ouvertes qu'après validation juridique/réglementaire locale et contractualisation de prestataires autorisés.

## Ordre de réalisation proposé

1. AXIA ID et fondations AXIA CORE (identité, sessions, rôles, audit, configuration, tests).
2. AXIA CENTRAL (portail connecté à l'identité, profil, catalogue et tableau de bord).
3. AXIA MARKET (vendeurs, acheteurs, catalogues et commandes en mode préparation, puis intégrations après validation).
4. AXIA FINANCE (interfaces et sandbox d'abord; intégrations réelles uniquement après validations dédiées).

## Contraintes héritées du dépôt

- Travailler sur la branche axia/global-preparation-v1 et ouvrir des PR; ne pas modifier main.
- Respecter AGENTS.md, README.md, docs/INTEGRATION-API.md et docs/SECURITY-BASELINE.md.
- Ne pas modifier l'arborescence officielle V5 sans approbation.
- Aucun secret dans le frontend.
- Maintenir les fonctions financières et les paiements désactivés en l'absence de backend et de prestataires validés.
- Tests reproductibles et documentation de chaque changement.

## Questions à confirmer avant production

- Pays et entités juridiques de lancement pour chaque service.
- Source officielle des routes API et archives des simulations.
- Prestataires d'identité, paiement, banque, courtage, KYC/AML et logistique.
- Politique de conservation, résidence et partage des données.
- Règles de commission, remboursement, litiges et responsabilité marketplace.

## Critères d'acceptation de l'architecture

- Un identifiant AXIA peut être utilisé pour accéder aux trois plateformes sans créer trois comptes distincts.
- Chaque plateforme ne reçoit que les permissions nécessaires à son domaine.
- Les opérations sensibles sont refusées par défaut et journalisées.
- Les environnements de préparation ne prétendent pas effectuer de transactions réelles.
- Les interfaces sont adaptées au mobile et accessibles.
- Les contrats API sont traçables à une source officielle validée.
- Aucun déploiement ou activation financière réelle sans validation humaine explicite.
