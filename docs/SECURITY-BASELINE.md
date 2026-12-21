# Socle de sécurité AXIA

## Frontend
- Aucun secret, mot de passe, jeton privé ou clé de signature dans le navigateur.
- Échapper les données non fiables avant affichage HTML.
- HTTPS obligatoire en production.
- Définir une politique CSP adaptée aux ressources réellement utilisées.
- Ne pas stocker de données financières ou d'identifiants sensibles dans le stockage navigateur.
- Désactiver les actions sensibles tant que le backend n'est pas connecté.

## Backend à concevoir
Authentification centralisée, autorisation côté serveur, MFA pour rôles sensibles, rotation des secrets, limitation de débit, validation des entrées, journal d'audit protégé, sauvegardes chiffrées, tests de restauration et gestion des incidents.

## Produits financiers
KimiaPay reste une interface de préparation. Les opérations réelles nécessitent un backend, un prestataire autorisé, une conformité adaptée au pays de service, la réconciliation et des tests de bout en bout. Aucune fonction financière n'est activée ici.