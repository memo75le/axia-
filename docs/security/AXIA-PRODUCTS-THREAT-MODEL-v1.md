# AXIA — modèle de menace des surfaces produit et du backend

**Version :** 1.0 · **Date d'analyse :** 1 janvier 2027  
**Statut :** SPECIFIED — analyse documentaire et correction d'un contrôle d'accès dans une PR dédiée.  
**Périmètre :** site public et Hub, AXIA Console, KimiaPay, AFRI-K Shop, AXIA Pilot, AXIA Assistant, Console-Dev et backend FastAPI.

> Cette analyse est fondée sur le code visible dans le dépôt. Elle n'est ni un audit indépendant, ni un test d'intrusion, ni une certification ou une preuve de conformité réglementaire.

## 1. Résumé exécutif

Les interfaces actuellement présentes sont principalement des prototypes statiques ou locaux. Les parcours commerciaux et financiers ne sont pas reliés à des prestataires réels. Le backend FastAPI contient une authentification JWT RS256 et des contrôles de permissions par rôle, ainsi que des sandboxes de développement explicitement désactivées par défaut.

La route GET /api/v1/platforms/{code}/navigation est consommée sans jeton par le catalogue public. Elle reste donc publique, mais son payload est désormais limité aux champs de présentation et n'expose plus les permissions internes et marque les niveaux de réglage comme non configurables depuis le catalogue public. La route privée /api/v1/platforms/{code}/navigation/menu exige platform:read et filtre les éléments selon les permissions du principal.

## 2. Inventaire des surfaces et état constaté

| Surface | État observé dans le dépôt | Données et capacités |
|---|---|---|
| Site public et Hub | SPA statique, contenu local | Pas de formulaire de contact connecté ; pages d'information publiques |
| AXIA Console | Prototype navigateur | Brouillons de demandes et membres conservés en localStorage ; aucun backend d'organisation démontré |
| KimiaPay | Interface de préparation | Aucun compte, solde, prestataire ou transfert réel ; voir KIMIAPAY-THREAT-MODEL.md |
| AFRI-K Shop | Prototype catalogue vide | Tableau demoItems vide ; aucun produit, prix, stock, vendeur ou paiement réel |
| AXIA Pilot | Prototype local | Tâches conservées uniquement dans la mémoire de la page ; aucune donnée RH ou financière réelle |
| AXIA Assistant | Interface désactivée | Champ et bouton désactivés ; aucun modèle, outil ou fournisseur connecté |
| AXIA Console-Dev | Prototype de registre en lecture seule | Registres publics du dépôt ; pas d'authentification serveur ; ne pas exposer comme console privée |
| Backend AXIA Core | FastAPI de développement | JWT RS256, appartenance organisationnelle, permissions par rôle et sandboxes conditionnelles |

### Site public et Hub

Le site principal charge des modules JavaScript et des données de contenu versionnées. Les pages Confidentialité, Sécurité et Contact indiquent que les formulaires ne collectent ni n'envoient de données dans cette version. Les routes et cartes visibles sont des informations de présentation, pas une promesse de service.

Risques : injection de contenu dans les rendus HTML, dépendance compromise, liens externes trompeurs, confusion entre statut planifié et service disponible. Les contenus dynamiques doivent être échappés, les scripts et dépendances contrôlés et les statuts conservés dans les données source.

### AXIA Console

L'interface stocke des brouillons de demandes et d'invitations dans localStorage. Ces éléments ne sont pas des invitations ou des clés API émises par un serveur. Toute personne ayant accès au même profil de navigateur peut potentiellement consulter ces données ; une vulnérabilité XSS de même origine pourrait également les lire.

Avant usage client : authentification serveur, séparation tenant_id/organization_id, autorisation par ressource, stockage serveur des clés avec affichage unique, rotation/révocation, journal d'audit et tests d'isolation. Ne jamais considérer localStorage comme un coffre de secrets.

### KimiaPay

KimiaPay appartient à AXIA Banques ; MP01 AXIA Finance reste le système technique partagé de référence pour le Payment Core et le ledger. L'interface est non transactionnelle. Le modèle dédié KIMIAPAY-THREAT-MODEL.md couvre les risques de paiement, wallet, trading, investissement, crypto, crédit, KYC et prestataires. Les contrôles proposés dans ce document ne sont pas réputés implémentés.

### AFRI-K Shop

Le catalogue de démonstration est vide. Aucun vendeur, prix, stock, commande, paiement ou remboursement réel n'est disponible. Le futur service devra prévenir les annonces frauduleuses, les vendeurs usurpés, la falsification de prix/stock, les commandes non autorisées, les paiements rejoués et les litiges. Les états « payé », « expédié » ou « remboursé » devront venir du backend et des confirmations de prestataires, jamais d'une simple modification du navigateur.

### AXIA Pilot

La liste des tâches est conservée en mémoire JavaScript et disparaît au rechargement. L'interface indique qu'aucune donnée RH ou financière réelle n'est chargée. Avant de connecter des dossiers : contrôle d'accès par organisation et rôle, classification, journalisation, validation des actions sensibles, minimisation et conservation définie.

### AXIA Assistant

Le champ et le bouton d'envoi sont désactivés et le code ne fait qu'empêcher la soumission du formulaire. Aucun modèle ou connecteur n'est connecté. À l'intégration : défense contre prompt injection, cloisonnement des sources, filtrage des données sensibles, autorisations d'outils côté serveur, validation des sorties, budgets/quotas, journalisation expurgée et escalade humaine. Les réponses de modèle ne doivent jamais autoriser seules une action externe.

### AXIA Console-Dev

Le prototype lit des registres JSON en lecture seule. Il n'a pas de contrôle d'accès serveur AXIA ID/RBAC. Il doit rester local ou privé ; ne pas le publier comme console d'administration. La visibilité du code public ne remplace pas la protection d'un environnement interne.

## 3. Backend — contrôles observés et points d'attention

### Contrôles présents

- Les jetons sont vérifiés avec RS256, issuer et audience configurés, et les claims exp/iat/sub/iss/aud requis.
- L'organisation est extraite du claim org_id ; le rôle provient d'une appartenance active en base.
- Les permissions inconnues et rôles inconnus sont refusés par défaut.
- Les routes plateforme, audit, outils et opérations de sandbox utilisent des dépendances de permission.
- Les sandboxes MP01, MP14, MP16 et plateforme exigent AXIA_ENV=development et un indicateur explicite désactivé par défaut.
- Les sandboxes sont locales au processus et ne constituent pas un service transactionnel persistant.

### Correction livrée dans cette branche

La route GET /api/v1/platforms/{code}/navigation reste publique pour le catalogue, mais renvoie uniquement les champs key, icon, label et status pour chaque entrée ; les permissions internes et write_permission sont retirées. La route GET /api/v1/platforms/{code}/navigation/menu est privée, exige platform:read, filtre les éléments selon le rôle et calcule can_manage côté serveur.

### Points à traiter avant production

1. Protéger ou réduire les informations de /health/ready : la réponse actuelle révèle l'état de la base et du noyau.
2. Décider si la documentation OpenAPI et les routes /docs et /openapi.json doivent être désactivées ou authentifiées hors développement.
3. Définir CORS, CSP, HSTS, cookies, protection CSRF si des sessions cookie sont introduites, rate limiting et limites de taille.
4. Démontrer l'isolation organisationnelle sur chaque lecture et écriture ; le contrôle de rôle seul ne prouve pas l'isolation tenant.
5. Gérer les clés JWT et secrets de prestataires hors dépôt, avec rotation, révocation et surveillance.
6. Ajouter des journaux d'audit résistants à l'altération, sauvegardes, restauration testée et réponse aux incidents.
7. Exécuter SAST, scan de dépendances, tests d'intégration, tests d'autorisation et test d'intrusion indépendant.

## 4. Menaces prioritaires

| ID | Surface | Risque | Priorité | Contrôle attendu |
|---|---|---|---|---|
| AX-SEC-01 | Console / Console-Dev | Accès non autorisé à un espace interne | Critique avant production | AXIA ID, RBAC/ABAC serveur, MFA et isolation tenant |
| AX-SEC-02 | Backend navigation | Divulgation de métadonnées d'autorisation via le catalogue public | Élevée | Payload public limité aux champs de présentation ; menu privé authentifié et filtré |
| AX-SEC-03 | Console | Exposition de brouillons localStorage sur appareil partagé ou via XSS | Élevée | Ne pas y stocker de secrets ; backend autoritaire et protection XSS |
| AX-SEC-04 | KimiaPay | Falsification/rejeu d'un paiement ou webhook | Critique avant toute transaction | Signature, anti-rejeu, idempotence, rapprochement MP01 |
| AX-SEC-05 | AFRI-K Shop | Vendeur, annonce, stock ou commande frauduleux | Élevée avant ouverture | Vérification vendeur, règles serveur, modération et journal |
| AX-SEC-06 | Assistant IA | Prompt injection, fuite de données, outil non autorisé | Élevée avant connexion | Permissions serveur, sources cloisonnées, validation et escalade |
| AX-SEC-07 | Pilot | Accès excessif aux données RH/finance si connecté | Élevée avant données réelles | RBAC/ABAC, minimisation, audit et consentement applicable |
| AX-SEC-08 | API / readiness | Divulgation de l'état interne de la base et du noyau | Moyenne | Réponse publique minimale ou endpoint interne protégé |
| AX-SEC-09 | Site public | XSS, dépendance ou contenu malveillant | Élevée | Échappement, CSP, revue dépendances et tests |
| AX-SEC-10 | Toutes surfaces | Confusion entre prototype et production | Élevée | Statuts explicites, aucun faux indicateur, preuves de bout en bout |

## 5. Tests et preuves

Tests ajoutés dans ce lot :
- Le catalogue public reçoit les sept éléments de navigation sans métadonnées permission, write_permission ou can_manage.
- GET /api/v1/platforms/{code}/navigation/menu renvoie 401 sans identité.
- Un viewer authentifié ne reçoit que les éléments autorisés par platform:read ; les éléments audit et réglages système sont filtrés.

Ces tests vérifient le contrôle de route ciblé. Ils ne constituent pas un audit complet des applications, du backend, des dépendances ou de l'infrastructure.

## 6. Éléments à fournir

- [À FOURNIR] fournisseur OIDC/IdP, rotation de clés, MFA et politique de session ;
- [À FOURNIR] domaines, hébergement, proxy, CORS/CSP et environnements ;
- [À FOURNIR] matrice organisation × rôle × ressource × action ;
- [À FOURNIR] classification des données, finalités et durées de conservation ;
- [À FOURNIR] prestataires, contrats, licences et pays d'activité ;
- [À FOURNIR] responsables sécurité, astreinte et canal de signalement ;
- [À FOURNIR] résultats SAST/DAST, pentest, sauvegarde/restauration et revue indépendante.

## 7. Critères de sortie sécurité

Aucune surface ne passe en production sur la seule base de ce document. Chaque parcours doit avoir une identité serveur, des permissions testées, des données classifiées, des logs et alertes, une procédure de reprise, des tests négatifs et une revue indépendante adaptée au risque. Les services financiers, de santé, juridiques et réglementés restent désactivés jusqu'aux validations applicables.

**Conclusion :** le prototype est cartographié et une incohérence d'accès backend est corrigée dans une branche isolée. Les intégrations et validations de production restent à réaliser.
