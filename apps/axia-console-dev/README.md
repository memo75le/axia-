# AXIA Console-Dev

Espace interne réservé aux développeurs et administrateurs AXIA. Il sert à construire et administrer les plateformes, applications, sites, API, infrastructures, utilisateurs, déploiements, tests, journaux et contrôles de sécurité. AXIA Lab y est rattaché.

## Prototype d'interface

- `index.html` : structure des vues.
- `console-dev.css` : identité AXIA sombre, or, bleu et mise en page responsive.
- `console-dev.js` : navigation locale, filtre MP01–MP20, fiches de plateforme, export CSV et panneaux d'information.
- Aucune dépendance applicative ; la police distante est facultative.

## Lancer localement

Depuis la racine du dépôt : `python -m http.server 5173 --directory apps/axia-console-dev`, puis ouvrir `http://localhost:5173`.

## Statut et limites

**Prototype d'interface — démonstration locale, non production.**

- Les compteurs sont des données de référence statiques issues du suivi projet.
- MP01, MP14 et MP16 sont identifiées en développement ; les 17 autres sont planifiées.
- Les 54 agents sont référencés dans Notion ; leur exécution n'est pas connectée.
- Navigation, filtres, fiches et export CSV fonctionnent côté navigateur, sans écriture backend.
- Applications, sites, déploiements, journaux et infrastructure signalent les sources non connectées.
- Authentification réelle, rôles appliqués aux routes, connexion API, journaux réels, déploiements, secrets et ressources cloud restent à intégrer.
- Ne pas exposer publiquement cette interface sans authentification et contrôle d'accès serveur. Aucun paiement, transfert ou déploiement réel n'est déclenché ici.

## Vérification

`python scripts/check_console_dev.py` puis `node --check apps/axia-console-dev/console-dev.js`.
