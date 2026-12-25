# Index de classement du travail AXIA sur GitHub

**Dépôt :** `memo75le/axia-`  
**Branche de classement :** `docs/axia-repository-organization-v1`  
**Référence de départ :** `main` au commit `6a253de8e95f37af8091a28a6af91f5c4f0ca777`  
**Objet :** rendre le dépôt lisible sans supprimer, déplacer ou écraser les sources historiques.

## 1. Carte du dépôt

| Zone | Chemins | Contenu à y classer |
|---|---|---|
| Entrée du projet | `README.md`, `index.html`, `AGENTS.md` | Présentation, point d'entrée et règles de contribution |
| Applications et interfaces | `apps/`, `C_FRONTEND/` | Catalogue, Console client, Console-Dev, portails, interfaces web et mobile |
| Backend et logique métier | `backend/`, `B_BACKEND/`, `services/` | API, noyau KIMIA, traitements métier, services partagés |
| Plateformes métier | `platforms/`, `src/ecosystem.js` | Référentiel canonique MP01–MP20 et spécifications |
| Architecture historique | `architecture/`, `AXIA_IMPERIUM_KIMIA_GLOBAL/` | Systèmes 00–55 et arborescence historique. Référence de conception, pas preuve d'implémentation |
| Bibliothèques communes | `packages/`, `src/` | Composants et fonctions réutilisables, registres et logique transverse |
| Données | `database/` | Schémas, migrations, seeds et contrats de données |
| Infrastructure | `infra/`, `D_INFRASTRUCTURE/`, `toolchains/`, `docker-compose.yml`, `.devcontainer/` | Environnements locaux, conteneurs, chaînes de construction et déploiement |
| Sécurité | `security/`, `src/security/`, `.env.example` | Contrôles, politiques, configuration d'exemple. Aucun secret réel dans Git |
| Observabilité | `observability/` | Logs, métriques, traces et supervision |
| Automatisation | `automation/`, `scripts/`, `.github/workflows/` | Scripts, contrôles, CI et tâches automatisées |
| Qualité | `tests/`, scripts `check:*`, workflows CI | Tests et vérifications reproductibles |
| Documentation | `docs/` | Architecture, décisions, spécifications, guides, statut et procédures |
| Imports et archives de travail | `A_IMPORTS/` | Sources importées à examiner, tracer et rattacher à une destination canonique |
| Configuration de développement | `.vscode/`, `config/` | Réglages d'outils et configuration non secrète |
| Mission Hermès | `HERMES_AUTONOMOUS_MISSION.md`, `docs/hermes/` | Périmètre, consignes, intégration et limites de l'agent Hermès |

## 2. Référentiels à ne pas confondre

1. **20 plateformes AXIA :** MP01–MP20, registre métier canonique dans `platforms/` et `src/ecosystem.js`.
2. **4 pôles :** regroupements internes des plateformes, pas des applications indépendantes.
3. **12 entités commerciales :** registre séparé dans `src/business-entities.js`.
4. **Systèmes 00–55 :** nomenclature d'architecture historique conservée dans `architecture/` et `AXIA_IMPERIUM_KIMIA_GLOBAL/`.
5. **Applications :** produits et interfaces dans `apps/`; ne pas les compter comme plateformes métier.
6. **Agents et services :** composants transversaux, pas des plateformes supplémentaires.

## 3. Règles de classement pour les prochains commits

- Tout nouveau fichier doit avoir une destination canonique dans l'une des zones ci-dessus.
- Les documents de décision, spécifications et guides vont dans `docs/` (avec sous-dossiers par thème).
- Les codes exécutables vont dans `apps/`, `backend/`, `services/`, `packages/`, `platforms/` ou `src/` selon leur responsabilité.
- Les tests vont dans `tests/` ou près du composant lorsque la convention du sous-projet l'exige.
- Les scripts d'entretien et de validation vont dans `scripts/`; les workflows GitHub dans `.github/workflows/`.
- Les fichiers importés restent traçables dans `A_IMPORTS/` jusqu'à validation, puis sont rattachés à leur emplacement canonique. Ne pas conserver deux copies actives sans raison documentée.
- Ne pas déplacer un fichier historique uniquement pour rendre l'arbre esthétique : vérifier d'abord ses imports, chemins, scripts, liens et références CI.
- Ne pas renommer ni fusionner automatiquement les dossiers historiques `A_IMPORTS/` à `D_INFRASTRUCTURE/` avec les dossiers canoniques modernes. Ils peuvent contenir des sources, des prototypes ou des structures de générations différentes.
- Ne pas committer de secrets, jetons, clés privées, bases de données vivantes, sauvegardes ou données personnelles.
- Un fichier présent dans Git n'est pas une preuve que sa fonctionnalité est testée, déployée ou opérationnelle.

## 4. Statut de maturité obligatoire

Utiliser une étiquette explicite dans les fiches de composants et les rapports :

- **SOURCE** — idée, archive ou code importé non vérifié.
- **DOCUMENTÉ** — périmètre et contrats décrits.
- **SCAFFOLD** — structure ou squelette généré.
- **PROTOTYPE** — parcours de démonstration ou implémentation partielle.
- **TESTÉ** — contrôles identifiés exécutés avec résultat enregistré.
- **INTÉGRÉ** — raccordé au socle cible et vérifié.
- **PRODUCTION** — déployé, supervisé, sécurisé et autorisé ; ne jamais attribuer ce statut par simple présence de code.

## 5. Plan de rangement progressif

| Priorité | Travail | Condition avant clôture |
|---|---|---|
| P0 | Garder `README.md` comme porte d'entrée et relier cet index | Lien visible et chemins vérifiés |
| P0 | Conserver les registres canoniques MP01–MP20 et entités distincts | Pas de doublon concurrent non expliqué |
| P1 | Auditer `A_IMPORTS/` et les répertoires historiques | Chaque source a une provenance et une destination |
| P1 | Comparer `backend/`, `B_BACKEND/`, `services/` et `src/` | Responsabilités et dépendances établies avant tout déplacement |
| P1 | Auditer les applications et prototypes | Chaque application a son README, ses commandes et son statut |
| P2 | Réduire les doublons documentaires | Références redirigées, aucun historique utile perdu |
| P2 | Ajouter un propriétaire, des tests et un statut par composant | Fiches de composants vérifiables |

## 6. Périmètre de ce classement

Ce document est un **index de navigation et une règle de classement**, pas une réorganisation physique complète. Aucun fichier existant n'est supprimé ou déplacé par ce changement. La consolidation des dossiers ne doit se faire qu'après audit des dépendances et revue des tests.

Le statut de production reste distinct de l'état du dépôt. Les licences, autorisations, contrats et validations externes sont à fournir par le propriétaire du projet avant toute activation réglementée.
