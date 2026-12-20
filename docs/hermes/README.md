# Hermès pour AXIA

## Objectif
Ce dossier documente une installation locale de **Hermes Agent (Nous Research)** avec **Ollama** comme moteur de modèle local. Il ne s'agit pas d'un déploiement cloud et il ne donne pas automatiquement accès à GitHub, Notion ou aux comptes externes.

## Architecture

```text
Utilisateur
   |
Hermes Agent
   |
API OpenAI-compatible
   |
Ollama (localhost:11434)
   |
Modèle local configuré
```

## Prérequis
- Linux x86_64 ou environnement Linux compatible.
- Python 3 et curl.
- Connexion Internet pour les installations et le téléchargement initial du modèle.
- Mémoire vive et espace disque suffisants. Un modèle 14B quantifié peut demander plusieurs dizaines de Go d'espace disque selon le format et un volume de RAM important ; la fenêtre de contexte augmente les besoins.
- Ne pas exécuter le modèle sur un appareil mobile Android ordinaire.

## Installation
Depuis la racine du dépôt :

```bash
bash scripts/hermes/install-hermes-local.sh
```

Le script vérifie les dépendances, installe Ollama et Hermes Agent depuis leurs sources officielles, télécharge le modèle indiqué et prépare un fichier de configuration. Vérifier les scripts amont et les versions avant exécution.

## Configuration et sécurité
- Le modèle et la fenêtre de contexte sont configurables par variables d'environnement.
- Le script ne stocke aucun jeton GitHub ou Notion.
- Ne jamais activer un mode YOLO sur un compte ou dépôt contenant des données sensibles sans bac à sable, permissions minimales et sauvegarde.
- Les accès GitHub/Notion doivent être configurés séparément et limités aux opérations nécessaires.
- Ne jamais committer de clés API, mots de passe, fichiers .env réels, cookies ou jetons.

## Limites vérifiées
L'installation locale seule ne crée pas de machine virtuelle, ne déploie aucun service, ne connecte pas les outils AXIA et ne construit pas automatiquement l'entreprise. Chaque intégration et chaque mission doit être configurée, testée et auditée.

## Validation
Après installation :
1. Vérifier `ollama list`.
2. Vérifier `hermes --help`.
3. Effectuer un test conversationnel non destructif.
4. Tester les outils dans un dépôt de démonstration avant tout accès au dépôt principal.
5. Consigner les versions, résultats et limites dans le rapport de mission.
