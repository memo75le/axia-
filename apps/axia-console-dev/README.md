# AXIA Console-Dev

Espace privé interne pour construire et administrer les plateformes, applications, API et infrastructures AXIA.

## Vue de contrôle livrée
- Vue générale des registres AXIA.
- Navigation en lecture seule pour les 56 systèmes 00–55, 20 plateformes MP01–MP20, 12 entités, 8 services transverses, 54 profils d'agents et les trois espaces principaux.
- Lecture directe des registres canoniques existants, sans dupliquer les listes dans l'interface.
- Recherche locale dans la vue active et présentation responsive.
- AXIA Lab reste un composant interne rattaché à Console-Dev.

## Limites de sécurité
- Interface de diagnostic en lecture seule : aucune écriture, aucun paiement, aucun changement de permission et aucun appel fournisseur.
- Les statuts affichés proviennent du snapshot de référence ; ils ne remplacent pas les manifestes, résultats CI ou preuves d'exploitation.
- Le registre des 54 agents reste non connecté ; aucun outil ni accès aux données n'est accordé par défaut.
- Ne pas exposer cette page sur Internet comme console d'administration. Elle ne contient pas encore de contrôle d'accès serveur AXIA ID/RBAC. Garder l'usage en environnement local ou privé jusqu'à l'intégration de l'authentification, de l'autorisation et de l'audit.

## Démarrage
Servir la racine du dépôt en HTTP, puis ouvrir /apps/axia-console-dev/. Le chargement direct en file:// peut bloquer les requêtes vers les registres JSON.

## État
IMPLEMENTED — READ_ONLY_PROTOTYPE. Interface de pilotage locale construite ; backend d'administration, identité, autorisations, journaux et exploitation restent à intégrer.
