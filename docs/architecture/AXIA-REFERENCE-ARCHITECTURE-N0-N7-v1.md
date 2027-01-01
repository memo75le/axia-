# AXIA — Architecture de référence N0–N7

**Source du diagramme :** diagramme Mermaid transmis par le propriétaire du projet dans la conversation du 1er janvier 2027.  
**Statut :** référence de travail reçue, conservée sans réécriture ; rapprochement technique avec les références Notion existantes.  
**Dépôt :** `memo75le/axia-`.  
**Limite :** ce document décrit une architecture cible. Il ne prouve pas que les composants sont implémentés, connectés, déployés ou opérationnels.

Le diagramme source est conservé à l'identique dans [AXIA-N0-N7-USER-DIAGRAM.mmd](AXIA-N0-N7-USER-DIAGRAM.mmd).

## 1. Lecture des huit niveaux

| Niveau | Rôle architectural | Composants / références |
|---|---|---|
| N0 — Origine & souveraineté | Autorité humaine, finalité et contrôle ultime | Humain ↔ AXIA |
| N1 — Noyau global | Direction et pilotage de l'entreprise | Système 00 — QG digital : direction, KPI, reporting, stratégie |
| N2 — Orchestration & système de travail | Coordination des processus, des secteurs et du contrôle | 16 Workflows, 31 Events, 18 Queues, 32 Cache ; 02 Administration ; 51 Gouvernance, 43 Compliance, 53 Risques |
| N3 — Entités & filiales | Organisation commerciale et déploiement territorial | 12 entités commerciales ; filiales géographiques 1…N |
| N4 — Mini-noyau local | Environnement d'exploitation contrôlé d'une entité, filiale ou plateforme | Sous-noyau, services locaux, agents, sécurité/audit, files/cache, port connecteur API + Events/Sagas + SDK |
| N5 — Autorités & services transverses | Capacités partagées et plateformes métier | MP01 Finance, KIMIA/IA, 8 services transverses, MP02–MP20, services métier mutualisés |
| N6 — Exposition & canaux | Produits et interfaces vers les utilisateurs et partenaires | AXIA Catalogue, AXIA Console, AXIA Console-Dev ; AXIA Lab ; apps, web, mobile, desktop, sites ; B2C/B2B |
| N7 — Socle technique & U-ARCH | Infrastructure, déploiement, qualité et observabilité | U-ARCH platform-01…20 ; systèmes 08, 41, 42, 13 |

## 2. Invariants à conserver

1. **L'humain reste souverain.** AXIA peut assister, coordonner et automatiser des tâches autorisées, mais ne s'accorde pas de pouvoirs.
2. **Le QG pilote ; l'orchestrateur coordonne.** Le QG définit la direction et observe les résultats. L'orchestrateur distribue les tâches, applique les politiques et collecte les preuves.
3. **Les entités commerciales et les filiales géographiques sont deux dimensions distinctes.** Les 12 entités commerciales ne doivent pas être assimilées à 12 pays ou à 12 filiales. Une filiale peut exploiter plusieurs plateformes ; une plateforme peut être mutualisée entre plusieurs entités sous des politiques et périmètres séparés.
4. **Le mini-noyau local n'est pas une nouvelle banque ou un nouveau grand livre.** Il applique les politiques locales, expose les connecteurs et isole les opérations de son périmètre. Les services partagés restent sous leurs autorités centrales.
5. **MP01 AXIA Finance est l'autorité financière technique unique.** Le grand livre, le règlement et les paiements ne doivent pas être réimplémentés indépendamment dans chaque filiale ou plateforme.
6. **Les huit services transverses sont partagés.** Une plateforme ou un mini-noyau les consomme par interfaces contractuelles, sans recréer des autorités concurrentes.
7. **N7 est un socle transversal.** Infrastructure, DevOps, observabilité et QA soutiennent tous les niveaux ; le dessin d'une flèche N7 → N4 ne doit pas être compris comme une limitation du socle au seul mini-noyau local.
8. **Les canaux ne sont pas les autorités métier.** Une app B2C ou un connecteur B2B présente et transmet des demandes ; elle ne devient pas propriétaire de la comptabilité, de l'identité ou des politiques.
9. **Les flux de retour sont obligatoires.** KPI, audit, événements et reporting remontent vers l'orchestration et le QG avec identifiants de corrélation, horodatages et provenance.
10. **Les intégrations non connectées restent déclarées comme telles.** Pas de statut opérationnel sans implémentation, tests et preuves.

## 3. Rapprochement avec les références canoniques existantes

### 3.1 Plateformes MP01–MP20

Le registre technique Notion donne les 20 plateformes suivantes :

- MP01 AXIA Finance
- MP02 AXIA Assurance
- MP03 AXIA Santé
- MP04 AXIA Science
- MP05 AXIA Éducation
- MP06 AXIA Territoire
- MP07 AXIA Tech
- MP08 AXIA Intelligence
- MP09 AXIA Connect
- MP10 AXIA Industrie
- MP11 AXIA Énergie
- MP12 AXIA Défense
- MP13 AXIA Planète
- MP14 AXIA Mobilité
- MP15 AXIA Média
- MP16 AXIA Commerce
- MP17 AXIA État
- MP18 AXIA Social
- MP19 AXIA Loisirs
- MP20 AXIA Exploration

Le diagramme regroupe MP02–MP20 dans une boîte. Le registre complet doit néanmoins rester explicite et stable dans les inventaires machine.

### 3.2 Huit services transverses

| Service | Responsabilité d'autorité |
|---|---|
| AXIA ID | Identité, authentification, sessions, autorisations |
| AXIA Gateway | Entrée API, routage, contrôle d'accès, quotas |
| AXIA Data | Gouvernance et accès aux données |
| AXIA AI Studio | Modèles, agents, prompts, évaluations |
| AXIA Search | Indexation et recherche |
| AXIA Notify | Notifications et événements sortants |
| AXIA Documents | Stockage, génération, versionnement et accès documentaire |
| AXIA Audit & Security | Journaux d'audit, sécurité, alertes et preuves |

**Correction de lecture :** le diagramme affiche AXIA ID comme boîte séparée et l'inclut également dans la boîte « 8 services transverses ». Ce sont deux représentations du même service, pas deux services distincts. Le décompte reste huit.

### 3.3 KIMIA et MP08

Le diagramme distingue KIMIA IA & Agents et les services transverses, dont AXIA AI Studio. Pour éviter de créer deux autorités IA concurrentes :

- **MP08 AXIA Intelligence** est la plateforme métier IA dans le catalogue MP01–MP20.
- **KIMIA** désigne le système/couche IA et agents de l'écosystème, rattaché au système historique 06 et aux composants IA.
- **AXIA AI Studio** est le service transverse de gestion et d'intégration des modèles, agents, prompts et évaluations.
- **SANDRA** assure la supervision/orchestration selon les spécifications existantes ; elle ne remplace pas MP08 ni AI Studio.

Cette distinction est une clarification de responsabilités à valider dans l'architecture d'ensemble, pas une preuve de runtime déjà connecté.

### 3.4 Finance, AXIA Banques et KimiaPay

Conserver la séparation déjà établie :

- **AXIA Banques** : entité/filiale propriétaire des services bancaires.
- **KimiaPay** : application et expérience client qui expose les services de la banque.
- **MP01 AXIA Finance** : plateforme technique financière partagée et autorité unique pour le ledger et les paiements.
- **Mini-noyaux locaux** : connectent les canaux et services autorisés à MP01 ; ils ne tiennent pas un ledger concurrent.

Les services de banque, wallet, trading et investissement peuvent être proposés par AXIA Banques via KimiaPay selon les autorisations et partenariats requis. Le diagramme ne doit pas être interprété comme l'activation de services financiers réels.

### 3.5 Espaces et AXIA Lab

La référence existante identifie trois espaces principaux :
1. AXIA Catalogue — vitrine publique ;
2. AXIA Console — espace client ;
3. AXIA Console-Dev — espace interne développeurs/administrateurs.

AXIA Lab est un environnement de recherche, expérimentation et prototypage. Il est associé à l'exposition et aux canaux dans le diagramme, mais ne doit pas être compté comme un quatrième espace principal.

## 4. Matrice de dépendances et de flux

| Source | Destination | Contrat / flux | Contrôles requis |
|---|---|---|---|
| Humain | AXIA / QG | Décisions, objectifs, délégations | Authentification humaine, traçabilité |
| QG | Orchestrateur | Priorités, règles, budgets, objectifs | Version des politiques, approbation |
| Orchestrateur | Secteurs / entités | Tâches et workflows | RBAC/ABAC, périmètre entité |
| Entités | Filiales | Mandats, produits, rattachements | Gouvernance juridique et territoriale |
| Filiales | Mini-noyaux | Configuration locale et demandes | Isolation tenant, secrets séparés |
| Mini-noyau | MP01 Finance | API, événements, sagas de paiement | Idempotence, rapprochement, approbation, audit |
| Mini-noyau | KIMIA / AI Studio | API modèles/agents, contexte autorisé | Classification des données, quotas, évaluation |
| Mini-noyau | AXIA ID | Authentification et autorisation | Tokens/scopes, révocation, journalisation |
| Mini-noyau | Autres services transverses | API et événements | Contrats versionnés, limites et observabilité |
| Mini-noyau | MP02–MP20 | Services métier autorisés | Contrat par plateforme, séparation des données |
| Mini-noyau | Apps / espaces | API d'expérience | Sessions, consentement, contrôle d'accès |
| Apps | B2C | Interface et parcours particulier | Protection des données et accessibilité |
| Mini-noyau | B2B | API/SDK partenaires | Identité partenaire, scopes, quotas, SLA |
| B2C / B2B | Orchestrateur | KPI, événements, audit | Corrélation, provenance, minimisation |
| Orchestrateur | QG | Reporting et alertes | Agrégation, intégrité et accès restreint |
| Gouvernance | QG / tous niveaux | Audit, risques, conformité | Indépendance des contrôles, preuves |
| N7 | Tous les niveaux | Build, déploiement, réseau, stockage, observabilité, QA | Séparation dev/staging/prod, sauvegardes, sécurité |

## 5. Mini-noyau local — contrat minimal

Chaque instance de mini-noyau doit déclarer :

- `tenant_id`, `entity_id`, `subsidiary_id` et `deployment_id` ;
- les plateformes et services auxquels elle est autorisée à se connecter ;
- la région de traitement et les règles de résidence applicables ;
- les versions de ses API, événements, sagas et SDK ;
- les identités de service et scopes accordés ;
- les politiques de données, de rétention et de journalisation ;
- les limites de débit, quotas, budgets et circuit breakers ;
- les clés de corrélation pour les workflows distribués ;
- les procédures de reprise, sauvegarde et révocation ;
- les responsables humains et mécanismes d'approbation.

**Règle de déploiement :** « un mini-noyau par filiale/plateforme » est un objectif de topologie à préciser. Il ne faut pas générer automatiquement une instance pour chaque combinaison filiale × plateforme sans vérifier le besoin, l'isolation, le coût et le propriétaire. Le modèle de référence doit permettre un mini-noyau par frontière de confiance ou unité de déploiement, avec séparation logique stricte lorsque l'instance est mutualisée.

## 6. Points à résoudre avant de déclarer l'architecture réconciliée

1. Confirmer si les 12 entités commerciales sont des sociétés juridiques, des unités commerciales ou des marques/filiales.
2. Produire la liste des filiales géographiques et leur rattachement juridique à chaque entité.
3. Construire la matrice entité × filiale × MP01–MP20, avec propriétaire, pays, statut et services autorisés.
4. Confirmer le placement de KIMIA : plateforme MP08, système 06, service AI Studio, ou articulation des trois comme décrit ici.
5. Définir le nombre et les frontières de déploiement des mini-noyaux locaux.
6. Définir les contrats d'événements, les sagas et les politiques de reprise.
7. Définir la séparation des tenants, les régions de données et les exigences locales de conformité.
8. Relier les systèmes historiques 00–55 aux composants concrets du dépôt, sans déduire l'implémentation de la seule présence d'un nom.
9. Réconcilier les références U-ARCH platform-01…20 avec les 20 plateformes métier MP01…MP20 : les deux nomenclatures ne doivent pas être confondues.
10. Ajouter des preuves CI, tests d'intégration et contrôles de sécurité avant toute activation.

## 7. État de réalisation

| Élément | État de cette livraison |
|---|---|
| Diagramme N0–N7 transmis | Conservé à l'identique |
| Lecture des niveaux | Documentée |
| Rapprochement avec MP01–MP20 | Documenté à partir du registre Notion |
| Rapprochement des 8 services | Documenté ; doublon visuel AXIA ID signalé |
| Règle Finance / AXIA Banques / KimiaPay | Rappelée |
| Contrat minimal mini-noyau | Spécifié, non implémenté |
| Matrice des 12 entités et filiales | À compléter avec les sources détaillées |
| Runtime des mini-noyaux | Non connecté / non démontré |
| Tests de bout en bout | Non exécutés par cette livraison |
| Déploiement | Aucun |

## 8. Sources

- Notion — [AXIA Registre technique global et traçabilité](https://app.notion.com/p/43a02a5d634b81d0a6d7efd49d81fad0) (version de travail 1.0, 18 décembre 2026).
- Notion — [AXIA Arborescence détaillée, systèmes 00–55](https://app.notion.com/p/43902a5d634b81ce836ec189d536e5b7) (référence historique).
- Notion — [AXIA Méga fichier code & plateformes](https://app.notion.com/p/43a02a5d634b81a697b4f079dadc85c7) (archive et prototypes historiques ; non équivalents à des services opérationnels).
- Notion — [AXIA Entities](https://app.notion.com/p/43d02a5d634b8164b506c754c7264bc9) (portail des 12 entités commerciales, statut Prototype).
- Notion — [00 — QG digital](https://app.notion.com/p/43d02a5d634b81a5a9e5cc4de7fc22fd) (système historique de référence).
- Diagramme N0–N7 fourni par le propriétaire du projet dans la conversation du 1er janvier 2027.

