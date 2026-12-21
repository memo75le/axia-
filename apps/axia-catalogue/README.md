# AXIA Catalogue

Vitrine publique de présentation d'AXIA, des 20 plateformes, actualités et contacts.

## Responsabilités
- Pages publiques, fiches MP01–MP20, recherche et navigation.
- Aucun accès privilégié ni secret côté navigateur.
- Afficher les statuts réels : opérationnel, bêta ou bientôt opérationnel.

## État
Page HTML/CSS/JavaScript disponible à `/catalogue/`. Elle charge le registre PostgreSQL par
`GET /api/v1/catalogue/platforms` sans authentification et n'affiche que les champs publics.
Le backend sert les fichiers statiques ; Docker les inclut dans l'image API.

Le statut réel affiché vient du registre. La page ne déclare pas les fonctions métier opérationnelles.
