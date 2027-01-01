# Publication d'AXIA Catalogue avec Render

## Portée

Cette configuration publie uniquement la vitrine statique située dans `apps/axia-catalogue`. Elle ne déploie ni l'API FastAPI, ni AXIA Console, ni Console-Dev, ni les plateformes métier.

Le registre statique présente les 20 plateformes et leurs statuts déclarés. Une fiche publique ne signifie pas qu'un service est opérationnel. Aucun compte client, paiement, transfert ou accès administratif n'est exposé.

## Configuration versionnée

Le fichier `render.yaml` définit un Static Site Render :
- racine du dépôt : monorepo AXIA ;
- répertoire publié : `apps/axia-catalogue` ;
- aucun service backend, base de données, variable secrète ou ressource payante créée ;
- aperçus de pull request activés ;
- déploiements déclenchés uniquement par les changements du catalogue ou de `render.yaml` ;
- en-têtes de sécurité de base configurés.

## Mise en service — action du propriétaire

1. Connecter le compte Render au dépôt GitHub `memo75le/axia-`.
2. Dans Render, choisir **New → Blueprint** et sélectionner ce dépôt.
3. Choisir la branche de production après revue et fusion autorisée de la PR catalogue ; ne pas publier directement une branche de travail.
4. Vérifier que le Blueprint ne propose qu'un Static Site nommé `axia-catalogue`, sans API, base de données ni service compute.
5. Déployer le Blueprint depuis le tableau de bord Render.
6. Vérifier l'URL `.onrender.com` sur téléphone et ordinateur : accueil, 20 cartes, 20 fiches, logos, liens, statuts, navigation et absence d'erreurs.
7. Ajouter un domaine personnalisé uniquement si AXIA en contrôle le DNS et après validation du propriétaire.

## Limites et coûts

Render indique que les Static Sites sont gratuits à déployer, servis sur CDN, avec déploiements automatiques depuis Git. Le trafic sortant et les minutes de pipeline restent soumis aux allocations mensuelles du workspace ; vérifier le tableau d'utilisation et les limites avant publication à grande échelle.

Cette configuration ne crée pas de ressource payante. Ne pas ajouter d'API, de base de données, de stockage ou de service compute à ce Blueprint sans validation distincte.

## Critères de publication

- [ ] La PR catalogue est revue et fusionnée explicitement dans `main`.
- [ ] Le compte Render est connecté au dépôt.
- [ ] Le Blueprint ne contient qu'un site statique.
- [ ] Le déploiement atteint l'état Ready.
- [ ] Les 20 fiches et leurs logos sont accessibles.
- [ ] Le rendu mobile et desktop est vérifié.
- [ ] Aucun statut bêta/opérationnel n'est affiché sans preuve.
- [ ] L'URL publique est vérifiée depuis une session non connectée.

## Références

- Render Static Sites : https://render.com/docs/static-sites
- Render Blueprint YAML : https://render.com/docs/blueprint-spec
- Render Pricing : https://render.com/pricing
