# Adaptateur Vercel — préparation

## Usage prévu
Hébergement des interfaces web compatibles, sites institutionnels, frontends et fonctions serverless adaptées aux limites de la plateforme.

## Préparation
1. Connecter le dépôt GitHub au compte Vercel.
2. Créer un projet par application ou frontend selon les frontières de déploiement.
3. Définir le Root Directory, la commande de build et le dossier de sortie à partir du projet réel.
4. Configurer les domaines et DNS.
5. Déclarer les variables d'environnement dans le tableau de bord Vercel, jamais dans Git.
6. Séparer Preview et Production ; protéger les previews contenant des données non publiques.
7. Définir les règles de promotion et de retour arrière.

## Limites d'architecture
Vercel n'est pas présumé héberger tous les services persistants, bases de données, traitements longs ou composants réseau privés. Les API métiers et charges persistantes peuvent être hébergées séparément et appelées de façon sécurisée.

## État
Guide préparatoire. Aucun projet Vercel, domaine, secret ou déploiement n'a été créé depuis ce dépôt.
