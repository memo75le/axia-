# Gouvernance des API AXIA

## Catégories de consommateurs
- Applications AXIA et plateformes.
- Agents logiciels et agents IA autorisés.
- Clients professionnels et partenaires intégrateurs.
- Particuliers via les applications et sites.

## Catalogue des chemins
Chaque chemin importé doit conserver au minimum : identifiant source, méthode HTTP, chemin, domaine, service propriétaire, version, description, consommateur autorisé, mode d'authentification, niveau de sensibilité, limites, dépendances, statut et tests associés.

## Normalisation
- Dédupliquer sans supprimer les références aux simulations sources.
- Regrouper par domaine métier et service propriétaire.
- Séparer routes publiques, partenaires et internes.
- Versionner les changements incompatibles.
- Définir pagination, erreurs, idempotence, corrélation et limites.
- Générer OpenAPI à partir des données validées.
- Maintenir une matrice consommateurs × permissions × API.

## Contrôle
Une route n'est publiable que si son propriétaire, son contrat, ses permissions, ses tests et sa politique de données sont définis. Le nombre de chemins annoncé (~7 000) est une donnée à vérifier, pas un objectif de remplissage.
