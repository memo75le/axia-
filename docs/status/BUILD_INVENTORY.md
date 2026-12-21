# AXIA — Inventaire de construction et état réel

**Date de contrôle :** 21 décembre 2026  
**Dépôt :** `memo75le/axia-`  
**Référence principale :** commit `899bef47d5f4f371a8f58c23c45e11e9f945aed7` sur `main`  
**Statut global :** fondations et prototypes présents ; entreprise logicielle non terminée ; aucune mise en production complète vérifiée.

## 1. Règles de lecture

Les statuts sont séparés :
- **SPECIFICATION** : besoin ou architecture décrits.
- **IMPLEMENTED** : code présent dans une branche identifiée.
- **TESTED** : tests exécutés avec résultat vérifiable sur un commit précis.
- **DEPLOYED** : déployé dans un environnement nommé et accessible.
- **OPERATIONAL** : parcours réel vérifié de bout en bout.
- **BLOCKED** : dépendance ou validation manquante.

Un fichier, un prototype, un test simulé ou une fiche Notion ne suffit pas à déclarer un service opérationnel.

## 2. État du dépôt et branches

| Référence | État vérifié | Risque / décision |
|---|---|---|
| `main` — `899bef47d5f4f371a8f58c23c45e11e9f945aed7` | Contient le gateway KIMIA LLM, l’archive technique, les registres et les documents de mission. | Base de référence ; aucun déploiement public confirmé. |
| PR #43 — `axia/codespaces-connectors-v1` | Ouverte ; 68 commits en avance et 169 en retard sur `main` au contrôle ; 935 fichiers modifiés, 14 891 ajouts et 2 suppressions ; GitHub indiquait non fusionnable. | Gros lot divergent ; ne pas fusionner sans comparaison, résolution des conflits et CI complète. |
| `codespace-super-duper-space-trout-6vw4q5jgv56pf4q5w` | Branche Codespaces historique : 8 commits en avance et 52 en retard sur `main` au contrôle ; différences comprenant registre backend, spécifications et tests. | Préserver comme source de travail ; comparer fichier par fichier avant intégration. |
| PR #44 — `axia/yolo-kimia-gateway-hardening` | Brouillon, 5 commits, 4 fichiers modifiés ; non fusionnée ; GitHub indique mergeable. CI KIMIA LLM Gateway et AXIA quality checks réussis sur le commit `b01038b56f91edf6170b4f8289e1ee88fffae099`. | Lot ciblé pour sécuriser le parcours de configuration Hermès ; pas de connexion runtime au modèle prouvée. |
| PR #45 — `axia/yolo-company-docs-v1` | Brouillon, 22 commits, 9 fichiers modifiés au snapshot ; non fusionnée ; GitHub indique mergeable. AXIA quality checks réussis sur le head `08c315637e9b0a71a87c804a142c55363002e1b4` (run `50807807304`). | Branche documentaire isolée ; garder en revue avant fusion. Le nombre de commits peut évoluer avec les mises à jour documentaires. |

Liens :
- [Dépôt GitHub](https://github.com/memo75le/axia-)
- [PR #43 — lot Codespaces/connecteurs](https://github.com/memo75le/axia-/pull/43)
- [PR #44 — configuration Hermès/KIMIA](https://github.com/memo75le/axia-/pull/44)
- [PR #45 — présentation entreprise et inventaire](https://github.com/memo75le/axia-/pull/45)
- [Architecture canonique](https://github.com/memo75le/axia-/blob/axia/yolo-company-docs-v1/docs/architecture/AXIA_CANONICAL_ARCHITECTURE.md)
- [Carte des systèmes 00–55](https://github.com/memo75le/axia-/blob/axia/yolo-company-docs-v1/docs/architecture/AXIA_SYSTEM_MAP_00_55.md)
- [Registre des 12 entités commerciales](https://github.com/memo75le/axia-/blob/main/docs/KIMIA-PLATFORM-WORKSPACES.md)
- [Archive originale de l’arborescence](https://github.com/memo75le/axia-/blob/axia/yolo-company-docs-v1/A_IMPORTS/Arborescence%20AXIA_IMPERIUM_KIMIA_GLOBAL(1).txt)
- [Dossier technique original](https://github.com/memo75le/axia-/blob/axia/yolo-company-docs-v1/A_IMPORTS/AXIA_DOSSIER_TECHNIQUE_DEV.txt)
- [Prototype console original](https://github.com/memo75le/axia-/blob/axia/yolo-company-docs-v1/A_IMPORTS/AXIA%20Console%20%E2%80%94%20Projet%20Complet%20(1).txt)
- [Manifeste des sources](https://github.com/memo75le/axia-/blob/axia/yolo-company-docs-v1/A_IMPORTS/SOURCE_MANIFEST.md)
- [Commit de réconciliation README](https://github.com/memo75le/axia-/commit/d6400bf6f12f79a1b879152ab776d64739aa72f4)

**Constat :** le travail n’est pas encore réuni dans une seule branche cohérente. Les branches divergentes contiennent des éléments utiles mais leur contenu ne doit pas être considéré comme déjà intégré à `main`.

## 3. Inventaire technique par domaine

### 3.1 Architecture et registres

- **SPECIFICATION :** portefeuille de 20 plateformes MP01–MP20, quatre pôles internes et huit services transversaux.
- **SPECIFICATION :** portefeuille commercial de 12 entités/espaces dans `docs/KIMIA-PLATFORM-WORKSPACES.md`, distinct des 20 plateformes ; cela ne prouve pas douze sociétés juridiquement immatriculées.
- **SPECIFICATION :** architecture historique de 56 systèmes 00–55 dans Notion.
- **IMPLEMENTED :** plusieurs structures de répertoire, fiches plateformes, générateurs et un portail statique `apps/axia-entities/index.html` existent dans des branches ; authentification et services backend métier restent à connecter.
- **BLOCKED :** cartographie complète et vérifiée entre les systèmes 00–55, les plateformes MP01–MP20, les entités commerciales et les API historiques.
- **IMPORTED / INTEGRITY VERIFIED :** `Arborescence AXIA_IMPERIUM_KIMIA_GLOBAL(1).txt` est copié sans modification dans `A_IMPORTS/` : 63 954 octets, 1 318 lignes, SHA-256 `2fbcdfcae6ceb5154e83d6d498567e0b20c6d6c6a31fb2728c4a4c4e80bc0874`, Git blob SHA `c1cc4823ad339facc3525f054065d8ffe7851d5e`.
- **IMPORTED / INTEGRITY VERIFIED :** `AXIA_DOSSIER_TECHNIQUE_DEV.txt` est copié sans modification dans `A_IMPORTS/` : 55 716 octets, 955 lignes, SHA-256 `463adcdf7f6d9f23777d26ae5a76dd3d927ba603889c5d506c2c7f7eb6e080ca`, Git blob SHA `42ba57d3773f018212d1942e9010ad17b12945b3`. La copie `(1).txt` en bibliothèque est un doublon byte-identique ; une seule copie canonique est conservée.
- **IMPORTED / INTEGRITY VERIFIED :** `AXIA Console — Projet Complet (1).txt` est conservé comme prototype historique dans `A_IMPORTS/` : 48 785 octets, 884 lignes, SHA-256 `fa99c26034c15ac293d569a87afeaaa9ede71a233259385fc2f06516d9d6df4f`, Git blob SHA `e510151c8e718346589cfe904c601c38a579cef4`. Il évoque 22 plateformes et 74 applications ; il ne remplace pas la référence actuelle de 20 plateformes.
- **ALREADY ON MAIN / INTEGRITY VERIFIED :** `AXIA_MEGA_CODE_NOTION.txt` existe dans `AXIA_IMPERIUM_KIMIA_GLOBAL/12_DOCUMENTATION/legacy/source/` sur `main` : 282 776 octets, 6 830 lignes, SHA-256 `bba9d49e9e3a84c4211afe889b2a8cb09c713ef78743185e18f76556dad6c35d`, Git blob SHA `cdc509c6eafd72765b0d177a792191d93d932a91`.
- **À FOURNIR / VALIDER :** les exports des quelque 300 simulations, l’inventaire brut des quelque 7 000 chemins API, les archives `setup_part_01` à `setup_part_12` V5 et `AXIA_SITES_NORME_5.zip` restent à importer et à vérifier.

### 3.2 Backend OS KIMIA et services communs

Sur `axia/codespaces-connectors-v1`, le document `docs/STATUS-REAL.md` décrit :
- API FastAPI avec liveness/readiness et endpoints système ;
- PostgreSQL, migrations et seed des 20 plateformes ;
- noyau KIMIA à cycle de vie déterministe et registre explicite d’agents ;
- bus d’événements en mémoire et mémoire de travail volatile ;
- RBAC avec rôles owner/admin/operator/viewer et vérification JWT RS256 ;
- journal d’audit limité à l’organisation ;
- registre de composants AXIA Lab persistant en base ;
- catalogues de plateformes, outils et profils d’ingénierie.

**Preuve CI rapportée dans ce document de branche :** succès sur les commits `bdfd969`, `eea0f7e` et `81dd924` pour des tests de structure, tests backend, PostgreSQL 16, migrations, seed, API, RBAC et authentification.

**Réserve :** le même document indique que les changements plus récents d’audit, de détail plateforme et d’AXIA Lab n’avaient pas encore de résultat CI observé sur le commit `77be3b5`. Cette preuve CI ne s’étend pas automatiquement aux commits suivants ni aux autres branches.

### 3.3 KIMIA LLM et Hermès

Sur `main` :
- **IMPLEMENTED :** gateway FastAPI compatible `/v1/chat/completions`, endpoint `/v1/models`, vérification d’une clé Bearer, modèle configuré et vérification de disponibilité Ollama.
- **IMPLEMENTED :** relais de réponse standard et streaming.
- **IMPLEMENTED :** profil Docker Compose avec Ollama et API gateway, tous deux liés à localhost sur l’hôte.
- **SPECIFICATION :** modèle candidat `qwen3.8:27b`, avec téléchargement séparé.
- **NOT VERIFIED :** poids du modèle réellement téléchargés, inférence réellement exécutée, connexion Hermès, appel d’outil aller-retour, stabilité du contexte, latence et mesure mémoire.

**Défaut corrigé dans PR #44 :** l’ancien script `scripts/hermes/install-hermes-local.sh` téléchargeait automatiquement un autre modèle, se connectait directement à Ollama au lieu du gateway KIMIA, et remplaçait la configuration Hermes existante. Le nouveau script vérifie le gateway, la clé et le modèle, puis ouvre le sélecteur Hermes sans installer de serveur, télécharger de poids ni écraser la configuration.

**Tests observés pour PR #44 :**
- `bash -n scripts/hermes/install-hermes-local.sh` : succès local.
- Parcours nominal avec des exécutables factices `curl` et `hermes` : succès local.
- Trois tests d’authentification HTTP ajoutés au contrat du gateway.
- GitHub Actions `KIMIA LLM Gateway CI` : succès, run `50806277804`, job `contract-tests` ; tests de contrat (authentification, modèle, relais upstream, erreurs, streaming) et syntaxe shell terminés avec succès.
- GitHub Actions `AXIA quality checks` : succès, run `50806277910`, jobs `validate` et `checks` ; structure, compilation des outils d’import, API gateway, `npm run check` et `npm test` terminés avec succès.
- Ces résultats CI ne prouvent pas une connexion réelle au modèle ni un appel d’outil Hermès réussi.

La documentation officielle Hermes décrit la configuration d’un endpoint personnalisé via `hermes model` ; un fournisseur doit être configuré avant utilisation. Référence : [Hermes — AI Providers](https://github.com/NousResearch/hermes-agent/blob/main/website/docs/integrations/providers.md).

### 3.4 Agents et SANDRA

- **SPECIFICATION :** 54 agents identifiés AG-001 à AG-054 dans Notion.
- **IMPLEMENTED PARTIEL :** registre et route d’exécution textuelle Gemini présents dans le backend de développement.
- **NOT OPERATIONAL :** les 54 agents ne sont pas tous connectés à leurs outils métier ; SANDRA reste une coquille de supervision sans orchestration autonome vérifiée.
- **BLOCKED :** fournisseur, quotas, coûts, stockage mémoire, exécution d’outils, traçabilité complète, permissions granulaires et approbations humaines à consolider.

### 3.5 Plateformes métier

| Domaine | État observé |
|---|---|
| MP01 Finance | Prototype wallet en mémoire dans une sandbox de développement ; pas de persistance durable ni de prestataire de paiement. |
| MP14 Mobilité | Suivi sandbox de transitions ; pas de GPS, dispatch ou livraison réelle. |
| MP16 Commerce | Catalogue/annonces sandbox en mémoire ; pas de paiement, livraison ou persistance. |
| MP02–MP13, MP15, MP17–MP20 | Fiches et contrats de référence ; parcours métier complet non démontré. |

**Invariant :** MP01 AXIA Finance doit être la source unique de vérité pour le grand livre et les opérations financières. Aucun transfert, encaissement ou mouvement réel n’est activé.

### 3.6 Interfaces et applications

- **IMPLEMENTED PARTIEL :** vitrine/catalogue web, prototypes d’applications et shells de navigation présents dans différentes branches.
- **NOT VERIFIED :** AXIA Console reliée à des données client réelles ; Console-Dev reliée à des outils et environnements réels ; AXIA Lab complet ; applications mobiles publiées et connectées au backend.
- **Règle :** afficher « opérationnel », « bêta » ou « bientôt opérationnel » selon la preuve réelle, pas selon la présence d’un écran.

### 3.7 Infrastructure, sécurité et exploitation

- **IMPLEMENTED PARTIEL :** Docker Compose local, migrations PostgreSQL, workflows GitHub Actions, RBAC et contrôles JWT sur la branche backend.
- **NOT IMPLEMENTED / NOT VERIFIED :** fournisseur OIDC réel, rotation des clés et sessions, RLS multi-organisation, bus distribué, mémoire persistante/vectorielle, observabilité complète, tests de charge, restauration de sauvegarde vérifiée, déploiement public.
- **BLOCKED :** accès, secrets, domaine, infrastructure, audit et validation de mise en production.

### 3.8 Résultats CI des PR documentaires et Hermès

- PR #44, commit `b01038b56f91edf6170b4f8289e1ee88fffae099` : KIMIA LLM Gateway CI et AXIA quality checks réussis ; les tests de contrat, la syntaxe shell et les deux jobs qualité ont terminé en succès.
- PR #45, head `08c315637e9b0a71a87c804a142c55363002e1b4` : AXIA quality checks réussis, run `50807807304`, jobs `validate` et `checks`, incluant structure, compilation Python, test API gateway, `npm run check` et `npm test`.
- Les commits suivants de PR #45 importent les archives sources, mettent à jour les manifestes et n’ajoutent pas de code d’exécution. Le dernier head observé au contrôle est `17a04e0e1eb03c2f501b60743261bc4f91b57619`.
- Les PR #44 et #45 sont toujours des brouillons non fusionnés. Leur état `mergeable` est positif au dernier contrôle ; aucune fusion n’a été effectuée.

## 4. Priorités de construction

### P0 — Sécuriser et réunifier le code
1. Geler toute fusion directe dans `main`.
2. Comparer PR #43, la branche Codespaces historique, `foundation/axia-core-v1` et `main` fichier par fichier.
3. Préserver les versions utiles et produire une branche d’intégration sans écraser les sources.
4. Résoudre les conflits, exécuter tous les workflows et obtenir un inventaire de fichiers vérifié.
5. Vérifier que l’arborescence source originale, les algorithmes, les simulations et les chemins API historiques sont bien archivés.

### P1 — Livrer un premier parcours technique fiable
1. Terminer les tests du gateway KIMIA LLM et l’authentification.
2. Tester une vraie conversation Hermès via KIMIA, puis un appel d’outil autorisé.
3. Stabiliser l’identité, les organisations, les rôles, les clés API et l’audit.
4. Ajouter les limites d’usage, timeouts, contrôle de coût et traces sans enregistrer les prompts sensibles.
5. Tester l’isolation multi-organisation et la persistance.

### P2 — Consolider les espaces AXIA
1. AXIA Catalogue avec statuts exacts.
2. AXIA Console client connectée à l’identité, aux clés et aux données d’usage.
3. AXIA Console-Dev connectée aux registres, tests, journaux et environnements.
4. AXIA Lab avec sandbox isolée et gestion des artefacts.
5. Documentation d’installation, d’exploitation, de sauvegarde et de reprise.

### P3 — Développer les plateformes par parcours complets
Commencer par les domaines les moins dépendants d’autorisations externes. Pour chaque plateforme : besoin, règles métier, données, API, interface, tests, sécurité, documentation et démonstration de bout en bout. Les activités réglementées restent en mode test jusqu’aux autorisations et contrats nécessaires.

## 5. Dépendances du propriétaire

À fournir ou valider par le propriétaire au moment approprié :
- licences, agréments et autorisations applicables ;
- documents de constitution et identité juridique de l’entité ;
- domaines, comptes fournisseurs et accès contractuels ;
- clés API et identifiants secrets via des gestionnaires sécurisés, jamais dans Git ou Notion ;
- choix du matériel autorisé pour l’inférence locale ou d’un fournisseur de modèle ;
- validation des coûts, budgets et déploiements.

Aucun achat, abonnement, serveur payant, dépassement de crédit, paiement réel ou changement irréversible ne doit être effectué sans approbation explicite.

## 6. Définition de livraison

Un lot est considéré livré uniquement lorsque :
1. le code est dans une branche dédiée ;
2. les tests sont exécutés et rattachés à un commit ;
3. les workflows CI sont réussis ;
4. la documentation correspond au code ;
5. les limites et risques sont indiqués ;
6. une PR est disponible pour revue.

Une entreprise est déclarée opérationnelle uniquement lorsque les parcours clients réels, l’exploitation, la sécurité, les obligations légales et les partenaires nécessaires sont validés. La clôture de ce sprint ne vaut pas mise en production.

## 7. Prochain checkpoint

Snapshot de cette fiche : état GitHub vérifié sur PR #44 head `b01038b56f91edf6170b4f8289e1ee88fffae099` et PR #45 head `08c315637e9b0a71a87c804a142c55363002e1b4`. Les mises à jour ultérieures de cette fiche peuvent créer un nouveau commit documentaire ; la page PR reste la référence pour le head le plus récent.

- Maintenir les résultats CI réussis des PR #44 et #45 et faire relire les deux PR avant toute fusion.
- Compléter le test réel Hermès/KIMIA sur une machine appropriée, sans télécharger de modèle lourd sur une machine sous-dimensionnée.
- Cartographier la divergence entre PR #43, Codespaces historique et `main`.
- Compléter les documents canoniques d’architecture et le mapping 00–55 ↔ MP01–MP20 à partir des sources originales.
- Produire un rapport de test et une liste de livrables par priorité.
