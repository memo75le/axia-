# AXIA Imperium Kimia Global — Présentation de l’entreprise

**Version :** 0.2 — 21 décembre 2026  
**Nom de projet :** AXIA Imperium Kimia Global  
**Marque :** AXIA  
**Statut :** projet entrepreneurial et fondation logicielle en développement — aucune exploitation commerciale complète en production n’est démontrée.

> Ce document présente le projet et son ambition. Il ne constitue ni un extrait d’immatriculation, ni une preuve d’agrément, de licence, de certification, de partenariat bancaire ou d’autorisation réglementaire.

## 1. Présentation générale

AXIA Imperium Kimia Global vise à concevoir un écosystème numérique modulaire réunissant des plateformes métiers, des applications, des API, des outils de développement et des intelligences artificielles spécialisées. L’objectif est de partager un noyau technique, des règles de sécurité et des services communs plutôt que de construire vingt systèmes indépendants.

AXIA est la marque publique de cet écosystème. KIMIA désigne le noyau logiciel et la couche d’intelligence et d’orchestration. SANDRA est le rôle de supervision et de gouvernance des agents.

Le projet est actuellement en phase de consolidation de son architecture, de son code source et de ses premières briques exécutables.

## 2. Vision

Rendre les services numériques et les capacités d’intelligence artificielle plus accessibles, interopérables et utiles aux particuliers, aux entreprises et aux organisations, avec une architecture qui peut évoluer par étapes et par domaines.

## 3. Mission

- Concevoir des produits numériques adaptés à des besoins métiers réels.
- Fournir des interfaces web, mobiles et des API cohérentes.
- Mutualiser identité, sécurité, journalisation, facturation, notifications et autres services transversaux.
- Développer un environnement d’IA et d’agents spécialisés avec des permissions contrôlées.
- Livrer progressivement des parcours de bout en bout, testés et documentés.
- Développer des partenariats techniques et commerciaux lorsque les prérequis sont réunis.

## 4. Principes

1. **Preuve avant promesse :** une fonctionnalité n’est annoncée comme opérationnelle qu’après vérification.
2. **Sécurité dès la conception :** moindre privilège, séparation des environnements, audit et protection des données.
3. **Interopérabilité :** contrats API explicites et formats ouverts.
4. **Progressivité :** priorité aux parcours utiles et testables plutôt qu’à la multiplication de modules vides.
5. **Traçabilité :** décisions, versions, sources, tests et limites documentés.
6. **Transparence :** distinguer vision, spécification, code présent, tests réussis, déploiement et exploitation réelle.
7. **Responsabilité humaine :** les décisions réglementées, financières et à fort impact restent soumises aux validations et autorisations compétentes.

## 5. Portefeuille de plateformes

Le registre de référence distingue vingt plateformes identifiées MP01 à MP20 :

| Code | Domaine |
|---|---|
| MP01 | Finance |
| MP02 | Assurance |
| MP03 | Santé |
| MP04 | Science |
| MP05 | Éducation |
| MP06 | Territoire |
| MP07 | Tech |
| MP08 | Intelligence |
| MP09 | Connect |
| MP10 | Industrie |
| MP11 | Énergie |
| MP12 | Défense |
| MP13 | Planète |
| MP14 | Mobilité |
| MP15 | Média |
| MP16 | Commerce |
| MP17 | État |
| MP18 | Social |
| MP19 | Loisirs |
| MP20 | Exploration |

Ces codes sont les identifiants du portefeuille de plateformes. Ils ne remplacent pas les systèmes historiques numérotés 00 à 55 : une table de correspondance explicite doit relier les deux nomenclatures.

### 5.1 Portefeuille des douze entités commerciales

Le registre public et commercial actuel nomme douze espaces d'entités. Ce portefeuille d'entités est distinct du registre interne MP01–MP20 :

| Identifiant de l'espace | Entité | Périmètre de référence |
|---|---|---|
| banques | AXIA Banques | Comptes, paiements, cartes, trésorerie et services financiers. |
| imna | IMNA Services | Immobilier, gestion de biens, locations, ventes et services associés. |
| solar | A-I Kimia Solar | Solutions solaires, installations, production et maintenance. |
| ia | AXIA IA | Assistants métiers, agents, modèles, recherche et gouvernance IA. |
| asj | Africa Services Juridiques | Dossiers juridiques, contrats et conformité. |
| invest | AXIA Investissements | Portefeuille de projets, due diligence, participations et reporting. |
| dev | Africa Développement AXIA | Éducation, formation, accompagnement et développement de projets. |
| adt | AXIA Dev Technologie (ADT) | Technologie, recherche, solutions numériques et domaines spécialisés à valider. |
| shop | AFRI-K Shop | Catalogue, vendeurs, commandes, stocks et commerce. |
| agri | AXIA Agri-Tech | Exploitations, cultures, intrants, prix et débouchés agricoles. |
| btp | AXIA Énergie et BTP | Projets BTP, chantiers, équipements, énergie et maintenance. |
| media | AXIA Média et Finance | Périmètre média/finance à préciser dans le registre métier. |

Ces noms constituent un portefeuille de marques et d'espaces commerciaux de référence. Ils ne prouvent pas que douze sociétés distinctes sont immatriculées. La structure juridique, les liens de détention, les dirigeants, les sièges et les autorisations doivent être confirmés par le propriétaire à partir de pièces officielles.

Chaque espace doit conserver un identifiant stable `entity_id`. Le modèle de données cible doit rattacher les comptes, projets, contrats, documents et journaux à l'entité concernée, avec isolation des accès et des données.

Le portail `apps/axia-entities/index.html` est une interface statique de préparation. L'authentification, les bases métier, les paiements, les API, les agents IA et le partage de fichiers nécessitent leurs services backend et validations ; aucun statut de production n'est supposé.

### 5.2 Relation entre entités et plateformes

Les douze entités commerciales ne remplacent pas les vingt plateformes MP01–MP20. Une entité peut consommer plusieurs plateformes, et une plateforme peut servir plusieurs entités. La relation doit être définie par une matrice `entity_id → MPxx → service transverse → API → responsable de données`.

Le portefeuille est organisé autour de quatre pôles fonctionnels et de huit services transversaux partagés.

### 5.3 Les quatre pôles fonctionnels

- **Pôle A — Finance et services économiques :** MP01 Finance, MP02 Assurance, MP16 Commerce, MP19 Loisirs.
- **Pôle B — Humain, savoir et société :** MP03 Santé, MP04 Science, MP05 Éducation, MP18 Social, MP20 Exploration.
- **Pôle C — Territoires, technologies et industrie :** MP06 Territoire, MP07 Tech, MP08 Intelligence, MP10 Industrie, MP11 Énergie, MP13 Planète, MP14 Mobilité.
- **Pôle D — Réseaux, souveraineté et communication :** MP09 Connect, MP12 Défense, MP15 Média, MP17 État.

### 5.4 Les huit services transversaux

1. **AXIA ID :** identité, authentification, sessions et autorisations.
2. **AXIA Gateway :** point d’entrée API, routage, contrôle d’accès et quotas.
3. **AXIA Data :** accès aux données, gouvernance, politiques et traçabilité.
4. **AXIA AI Studio :** intégration des modèles, agents, prompts et évaluations.
5. **AXIA Search :** indexation et recherche.
6. **AXIA Notify :** notifications et événements sortants.
7. **AXIA Documents :** stockage, génération, versionnement et accès documentaire.
8. **AXIA Audit & Security :** journaux d’audit, sécurité, alertes et preuves.

**Invariant financier :** MP01 AXIA Finance est l’autorité unique pour le grand livre, les paiements, transferts, remboursements et règlements. Les autres plateformes consomment les services financiers communs et ne créent pas de portefeuille, passerelle de paiement ou grand livre concurrent.

La définition détaillée des frontières, responsabilités et dépendances doit rester alignée sur le registre technique et les décisions validées.

## 6. Trois espaces numériques distincts

- **AXIA Catalogue :** vitrine publique, présentation de l’écosystème, des plateformes et de leurs statuts.
- **AXIA Console :** portail client pour les services, clés API, consommation, coûts, limites, facturation, documentation et support.
- **AXIA Console-Dev :** espace interne de développement et d’administration pour les projets, plateformes, tests, journaux, déploiements et sécurité.

AXIA Lab est un composant de recherche, d’expérimentation et de prototypage rattaché à Console-Dev ; il ne constitue pas un quatrième espace principal. Ces espaces ne doivent pas être confondus. Une interface de démonstration ne prouve pas que le service métier correspondant est connecté.

## 7. Architecture technologique cible

Le socle cible comprend :
- un noyau modulaire KIMIA ;
- des services backend et des API versionnées ;
- une base de données relationnelle et des mécanismes de persistance ;
- une gestion des identités, organisations, rôles et permissions ;
- un registre des agents et des outils autorisés ;
- KIMIA LLM comme passerelle vers les fournisseurs de modèles ;
- SANDRA comme supervision et contrôle des tâches ;
- des interfaces web, mobiles et des SDK ;
- des mécanismes d’audit, de sauvegarde, de supervision et de continuité.

L’architecture documentée n’est pas automatiquement déployée. Les systèmes 00–55 et les plateformes MP01–MP20 doivent conserver leurs identifiants et être reliés par une cartographie versionnée.

## 8. Intelligence artificielle et agents

Le registre fonctionnel prévoit 54 agents spécialisés, chacun avec un identifiant stable, une mission, des entrées et sorties, des outils autorisés, des limites, des critères de réussite et des tests.

Le registre dans Notion constitue la référence fonctionnelle ; les manifests, prompts versionnés, politiques, tests et implémentations résident dans GitHub. La présence d’une fiche ou d’un prompt ne signifie pas que l’agent est exécutable.

Hermès est étudié comme agent d’exécution assistée. Son intégration à KIMIA doit être vérifiée par un échange réel, un appel d’outil contrôlé, des journaux et des tests. Les outils d’écriture, opérations destructives et actions à impact externe doivent rester soumis aux permissions, aux sauvegardes et aux validations humaines.

## 9. Clients et proposition de valeur

Les segments à étudier sont :
- particuliers recherchant des services numériques accessibles ;
- petites et moyennes entreprises ayant besoin d’outils de gestion, de commerce et d’automatisation ;
- développeurs et intégrateurs utilisant des API ;
- organisations et partenaires ayant des besoins d’intégration numérique.

Les besoins, marchés prioritaires, prix, volumes et prévisions financières restent à valider par une étude de marché et des données réelles.

## 10. Modèle économique — hypothèses

Les sources de revenus possibles à étudier comprennent :
- abonnements par niveau de service ;
- consommation des API et des modèles à l’usage ;
- offres professionnelles et intégrations ;
- support et accompagnement technique ;
- commissions via des partenaires autorisés lorsque le cadre juridique le permet.

Aucun tarif, chiffre d’affaires, volume client ou rendement n’est présenté comme acquis. Les coûts d’infrastructure, d’inférence, de support, de conformité et d’acquisition doivent être mesurés avant de fixer les prix.

## 11. Sécurité, conformité et activités réglementées

Les domaines finance, paiement, banque, assurance, santé, investissement, trading, identité et défense peuvent relever d’exigences réglementaires ou contractuelles spécifiques.

Avant toute activité réelle, il faudra notamment :
- confirmer l’entité juridique, le siège, les statuts et l’immatriculation ;
- identifier les autorités compétentes selon le pays et le service ;
- obtenir les licences, agréments ou autorisations requis ;
- conclure les accords avec les prestataires agréés ;
- réaliser les analyses de conformité, de protection des données et de sécurité ;
- effectuer les tests, audits et validations nécessaires.

Les paiements, transferts et mouvements financiers réels restent désactivés tant que les intégrations, contrôles, tests et autorisations ne sont pas validés.

## 12. Gouvernance et responsabilités

La direction du projet fixe la vision, les priorités, le budget et les décisions de lancement. La construction logicielle est conduite par lots techniques vérifiables, avec branches de travail, commits, tests et pull requests.

Les agents et assistants peuvent préparer, coder, tester et documenter dans le périmètre autorisé. Ils ne remplacent pas les responsables légaux, les autorités de contrôle, les partenaires agréés ni les décisions du propriétaire.

## 13. État technique au 21 décembre 2026

- Le dépôt GitHub contient plusieurs générations de code, de documentation, d’architecture et de prototypes.
- Le `main` comprend une passerelle KIMIA LLM compatible OpenAI et un profil Docker Compose/Ollama ; l’exécution d’un modèle et le raccordement réel d’Hermès ne sont pas vérifiés.
- Une branche de travail distincte contient un socle FastAPI/PostgreSQL, des contrôles RBAC, des registres et des interfaces en cours ; elle diverge de `main` et n’est pas fusionnée.
- Une PR dédiée améliore le script de configuration Hermès, les contrôles d’authentification et le CI ; elle est en brouillon et n’est pas fusionnée.
- Selon le registre technique Notion, aucune plateforme MP01–MP20 n’est actuellement déclarée opérationnelle ou en bêta ; MP01, MP14 et MP16 sont en développement, les autres sont planifiées.
- Les consoles, les plateformes métiers et les agents ne sont pas tous reliés à des services réels.
- Aucun déploiement public ni exploitation commerciale complète n’est établi par les éléments vérifiés dans ce document.

Le statut détaillé et les preuves par commit sont suivis dans [BUILD_INVENTORY.md](../status/BUILD_INVENTORY.md).

## 14. Informations à compléter par le propriétaire

Les champs ci-dessous doivent être renseignés à partir de pièces et décisions vérifiées, jamais inventés :
- dénomination sociale officielle ;
- forme juridique ;
- pays et adresse du siège ;
- numéro d’immatriculation et identifiants fiscaux ;
- dirigeants et représentants légaux ;
- capital et actionnariat ;
- licences, agréments et autorisations par activité ;
- coordonnées officielles ;
- partenaires contractuels ;
- conditions générales, politique de confidentialité et politique de sécurité ;
- marchés et offres prioritaires.

## 15. Références de gouvernance

- Registre technique global et traçabilité dans Notion.
- Registre des 54 agents dans Notion.
- Arborescence de référence des systèmes 00 à 55 dans Notion.
- Dépôt de code : [memo75le/axia-](https://github.com/memo75le/axia-).
- Mission de construction : [HERMES_AUTONOMOUS_MISSION.md](../../HERMES_AUTONOMOUS_MISSION.md).

**Règle de publication :** toute version externe de cette présentation doit être relue par le propriétaire et ne doit contenir aucune affirmation juridique, financière, commerciale ou technique non étayée.
