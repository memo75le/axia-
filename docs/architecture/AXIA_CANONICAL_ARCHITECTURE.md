# AXIA — Architecture canonique de référence
Version 0.2 — 21 décembre 2026

Ce document consolide les décisions du registre technique Notion. Il sert de référence à Hermès et aux contributeurs. Il ne transforme pas les plateformes ou systèmes planifiés en services opérationnels. Les systèmes historiques 00–55 et les plateformes MP01–MP20 conservent des identifiants distincts.

## 1. Les trois espaces principaux

- **AXIA Catalogue** : vitrine et catalogue public de l'écosystème.
- **AXIA Console** : espace client, gestion des services, API et usage.
- **AXIA Console-Dev** : espace interne de développement et d'administration.

### AXIA Lab — composant transversal

AXIA Lab est le composant interne de recherche, d'expérimentation et de prototypage. Il se rattache à Console-Dev et aux services techniques ; ce n'est pas un quatrième espace principal.

## 2. Les 20 plateformes canoniques

| ID | Plateforme | État de référence |
|---|---|---|
| MP01 | AXIA Finance | Développement |
| MP02 | AXIA Assurance | Planifiée |
| MP03 | AXIA Santé | Planifiée |
| MP04 | AXIA Science | Planifiée |
| MP05 | AXIA Éducation | Planifiée |
| MP06 | AXIA Territoire | Planifiée |
| MP07 | AXIA Tech | Planifiée |
| MP08 | AXIA Intelligence | Planifiée |
| MP09 | AXIA Connect | Planifiée |
| MP10 | AXIA Industrie | Planifiée |
| MP11 | AXIA Énergie | Planifiée |
| MP12 | AXIA Défense | Planifiée |
| MP13 | AXIA Planète | Planifiée |
| MP14 | AXIA Mobilité | Développement |
| MP15 | AXIA Média | Planifiée |
| MP16 | AXIA Commerce | Développement |
| MP17 | AXIA État | Planifiée |
| MP18 | AXIA Social | Planifiée |
| MP19 | AXIA Loisirs | Planifiée |
| MP20 | AXIA Exploration | Planifiée |

Le statut « développement » ne prouve pas qu'un parcours métier complet est disponible. Le registre de référence ne déclare actuellement aucune plateforme opérationnelle ou en bêta.

## 3. Les douze entités commerciales

Le registre `docs/KIMIA-PLATFORM-WORKSPACES.md` et le portail `apps/axia-entities/index.html` identifient douze espaces d'entités : AXIA Banques, IMNA Services, A-I Kimia Solar, AXIA IA, Africa Services Juridiques, AXIA Investissements, Africa Développement AXIA, AXIA Dev Technologie (ADT), AFRI-K Shop, AXIA Agri-Tech, AXIA Énergie et BTP, AXIA Média et Finance.

Ces douze entités commerciales ne sont pas douze plateformes MP et ne prouvent pas douze sociétés juridiquement constituées. Le portail d'entités est une interface statique de préparation ; les services métier, l'authentification et les bases de données doivent être vérifiés séparément.

Chaque entité conserve un `entity_id` stable. La matrice de rattachement `entity_id → MPxx → service transverse → API → propriétaire de données` reste à compléter et à valider.

## 4. Les quatre pôles fonctionnels

- **Pôle A — Finance et services économiques** : MP01 Finance, MP02 Assurance, MP16 Commerce, MP19 Loisirs.
- **Pôle B — Humain, savoir et société** : MP03 Santé, MP04 Science, MP05 Éducation, MP18 Social, MP20 Exploration.
- **Pôle C — Territoires, technologies et industrie** : MP06 Territoire, MP07 Tech, MP08 Intelligence, MP10 Industrie, MP11 Énergie, MP13 Planète, MP14 Mobilité.
- **Pôle D — Réseaux, souveraineté et communication** : MP09 Connect, MP12 Défense, MP15 Média, MP17 État.

## 5. Les huit services transverses

1. **AXIA ID** — identité, authentification, sessions et autorisations.
2. **AXIA Gateway** — point d'entrée API, routage, contrôle d'accès et quotas.
3. **AXIA Data** — accès aux données, gouvernance, politiques et traçabilité.
4. **AXIA AI Studio** — intégration des modèles, agents, prompts et évaluations.
5. **AXIA Search** — indexation et recherche.
6. **AXIA Notify** — notifications et événements sortants.
7. **AXIA Documents** — stockage, génération, versionnement et accès documentaire.
8. **AXIA Audit & Security** — journaux d'audit, sécurité, alertes et preuves.

## 6. Invariant financier obligatoire

MP01 AXIA Finance est l'autorité unique pour le grand livre, les paiements, transferts, remboursements et règlements. Les autres plateformes ne doivent pas créer de portefeuille, de passerelle de paiement ou de grand livre concurrent. Elles consomment les services financiers communs au travers d'API et de contrats contrôlés.

Les intégrations bancaires et de paiement restent conditionnées aux fournisseurs autorisés, contrats, contrôles KYC/AML, exigences légales et validations de conformité applicables.

## 7. Correspondance avec les systèmes historiques 00–55

Les systèmes 00–55 constituent une architecture de référence distincte de la nomenclature MP01–MP20. Ils doivent être préservés, audités et reliés aux plateformes et services transverses au moyen d'une matrice de correspondance.

| Systèmes | Domaine de référence |
|---|---|
| 00 | QG digital |
| 01 | OS KIMIA |
| 02 | Administration |
| 03 | Business et revenus |
| 04 | Applications |
| 05 | Sites Internet |
| 06 | Systèmes IA |
| 07 | Sécurité globale |
| 08 | Infrastructure |
| 09 | Data Analytics |
| 10 | Partenaires B2B |
| 11 | Legal & conformité |
| 12 | Documentation |
| 13 | Tests & QA |
| 14 | Scripts |
| 15 | Configuration |
| 16 | Workflows |
| 17 | Notifications |
| 18 | Queues |
| 19 | Storage |
| 20 | Logs |
| 21 | Templates |
| 22 | Search |
| 23 | Billing |
| 24 | Support |
| 25 | Education |
| 26 | Projets |
| 27 | Analytics avancée |
| 28 | Partenaires externes |
| 29 | API Gateway |
| 30 | Microservices |
| 31 | Events |
| 32 | Cache |
| 33 | Reporting |
| 34 | Integrations |
| 35 | SDK |
| 36 | CLI |
| 37 | Plugins |
| 38 | Marketplace |
| 39 | Localisation |
| 40 | Accessibilité |
| 41 | DevOps avancé |
| 42 | Observabilité |
| 43 | Conformité avancée |
| 44 | Recherche & développement |
| 45 | Incubateur |
| 46 | Academy |
| 47 | Fondation |
| 48 | Presse & médias |
| 49 | Investisseurs |
| 50 | Bourse & IPO |
| 51 | Gouvernance |
| 52 | RSE & impact |
| 53 | Risques |
| 54 | Finance avancée |
| 55 | Innovation Lab |

### Règles de consolidation
- Ne pas remplacer les IDs MP01–MP20 par les IDs 00–55, ni l'inverse.
- Construire une matrice « système historique → service transverse → plateforme → dépôt/code → test → statut ».
- Préserver les fichiers, algorithmes, scripts et références hérités avant de fusionner ou supprimer des doublons.
- Les décomptes historiques (dossiers, fichiers, unités atomiques, API) doivent être vérifiés par inventaire automatisé.
- Tout conflit de nommage ou de périmètre doit être inscrit dans un journal de décisions.

## 8. Sources de référence et statut

Source de consolidation : page Notion « AXIA — Registre technique global et traçabilité », consultée le 21 décembre 2026. Les détails des systèmes 00–55, des 20 plateformes, des quatre pôles, des huit services transverses et de l'invariant financier doivent être rapprochés des documents et branches sources avant toute modification structurelle.

Statut : document de référence consolidé ; matrice de correspondance détaillée et validation des propriétaires de domaine encore à produire.
