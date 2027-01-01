# Documentation des plateformes AXIA

## Décision technique pour ce lot

- Hébergement cible proposé : GitHub Pages, gratuit, sans serveur applicatif.
- Structure : un sous-site par plateforme, 20 URL sous le domaine du dépôt, de MP01 à MP20.
- Générateur : script Node.js natif, sans dépendance externe ni compte payant.
- Langue initiale : français ; anglais à préparer séparément.
- Sources : README et PLATFORM_COMPLETION.yaml de chaque plateforme.
- Build : sortie dans dist/platform-doc-sites/.
- Publication : non effectuée. Aucun déploiement GitHub Pages, domaine ou DNS n'est lancé.

## Pages générées pour chaque plateforme

1. Présentation et état réel.
2. Premiers pas — BLOCKED tant que les parcours utilisateur et rôles ne sont pas renseignés.
3. Guides — contenu extrait des README api, web, domain et tests.
4. API — BLOCKED tant que les contrats canoniques issus de l'archive retrouvée ne sont pas réconciliés, revus et approuvés.
5. Versions — BLOCKED tant qu'aucune release plateforme n'est prouvée.
6. Assistance — lien vers les issues GitHub filtrées par identifiant de plateforme.

## Statuts

- SCAFFOLD_ONLY → BLOCKED.
- CONTRACT_ONLY → SPECIFIED.
- SANDBOX_PROTOTYPE → IMPLEMENTED — SANDBOX.
- IMPLEMENTED → IMPLEMENTED.
- TESTED → TESTED.
- BLOCKED → BLOCKED.

Le statut de livraison n'active pas les opérations réelles. La production reste bloquée tant que les critères d'acceptation, de sécurité, d'intégration, de contrats et de conformité ne sont pas satisfaits.

## Commande

Exécuter depuis la racine du dépôt : npm run build:platform-doc-sites.
