# AXIA — instructions pour agents de développement

Ce dépôt prépare les produits numériques d'AXIA IMPERIUM KIMIA GLOBAL. Toute intervention doit préserver les sources officielles et ne jamais présenter une maquette comme un service en production.

## Règles non négociables
1. Lire README.md, docs/DELIVERY-ROADMAP.md, docs/INTEGRATION-API.md et docs/SECURITY-BASELINE.md avant toute tâche.
2. Ne pas modifier `main`, l'arborescence officielle ou les décisions d'architecture sans revue et validation du propriétaire.
3. Ne pas inventer les routes API, les données d'entreprise, les prestataires, les prix, les licences ou les approbations réglementaires.
4. Aucun secret, jeton privé ou donnée réelle de client dans le frontend ou les commits.
5. Les paiements, transferts, soldes et opérations sensibles restent désactivés tant que backend et prestataires approuvés ne sont pas intégrés.
6. Une tâche = une branche dédiée = une Pull Request documentée.
7. Ajouter des tests et mettre à jour la documentation avec chaque changement.
8. Signaler les hypothèses sous `[HYPOTHÈSE]`, les éléments manquants sous `[À FOURNIR]` et les risques sous `[ALERTE]`.

## Définition de terminé
- Critères d'acceptation respectés.
- Tests automatisés exécutés et résultats vérifiables.
- Accessibilité et responsive vérifiés pour les interfaces.
- Aucune régression sur les parcours existants.
- PR avec résumé, captures si interface, risques, tests et procédure de retour arrière.
- Aucun déploiement ou merge en production sans validation humaine.

## Comment collaborer
Consulter les tickets GitHub ouverts, choisir une mission non prise, annoncer les fichiers concernés, éviter les modifications concurrentes sur les mêmes chemins et ouvrir une PR vers la branche de préparation. Ne jamais fusionner seul.