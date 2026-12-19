# Stratégie de déploiement multi-cloud

## Répartition de principe à valider
- GitHub : code, contrats, versions, revue et automatisation.
- Vercel : interfaces web et frontends compatibles.
- Orange Cloud : backend, services persistants et composants réseau selon l'offre retenue.
- Services de données : emplacement choisi selon sécurité, latence, conformité, sauvegardes et coût.

## Chaîne
1. Commit sur branche de travail.
2. Contrôles automatiques et revue.
3. Build reproductible et tests.
4. Publication d'un artefact versionné.
5. Déploiement en préproduction.
6. Tests d'intégration et validation humaine.
7. Promotion en production avec procédure de retour arrière.

## Règles
Aucun déploiement automatique en production tant que les secrets, domaines, budgets, exigences de sécurité et responsabilités ne sont pas validés. Ne pas lier tous les projets à un seul déploiement monolithique.
