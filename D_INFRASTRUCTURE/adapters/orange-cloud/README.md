# Adaptateur Orange Cloud — préparation

## Objectif
Préparer une cible d'hébergement backend et infrastructure, en gardant les applications portables et les dépendances documentées.

## Informations à confirmer avant configuration
- Offre Orange Cloud exacte, pays et région.
- Modèle de calcul disponible : VM, conteneurs, Kubernetes ou plateforme managée.
- Réseau privé, IP publiques, pare-feu, VPN et règles d'entrée/sortie.
- Services de base de données, stockage objet, sauvegardes et clés de chiffrement.
- DNS, certificats, gestion des identités et secrets.
- SLA, support, quotas, limites, coûts et procédure de reprise.

## Préparation technique
- Fournir des images OCI/Docker reproductibles lorsque le service le permet.
- Externaliser configuration et secrets.
- Décrire les ports, dépendances, volumes, health checks et ressources.
- Automatiser build, tests, publication et déploiement après validation de l'offre.
- Prévoir sauvegarde indépendante et test de restauration.

## État
Aucun endpoint, identifiant, région, service ou tarif Orange Cloud n'est présumé. Les fichiers d'infrastructure concrets seront ajoutés après confirmation de l'offre et de sa documentation.
