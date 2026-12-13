# Secrets et environnements

## Environnements
- local : données fictives et secrets locaux non partagés.
- development : intégration technique.
- preview/staging : validation avant production.
- production : accès restreint, données réelles et audit.

## Secrets
- Ne jamais committer .env, clés privées, tokens, mots de passe ou certificats.
- Utiliser GitHub Actions Secrets pour les workflows et les coffres natifs des hébergeurs pour l'exécution.
- Séparer les secrets par application, environnement et fournisseur.
- Appliquer le moindre privilège, la rotation et la révocation.
- Prévoir une procédure d'incident en cas de fuite.

Les noms et valeurs des variables seront documentés sans jamais publier leurs valeurs.
