# Hermès pour AXIA

## Objectif

Relier **Hermes Agent (Nous Research)** au gateway **AXIA KIMIA LLM**, qui expose une API compatible OpenAI et transmet les requêtes au fournisseur Ollama configuré. Ce dépôt ne contient pas les poids du modèle et ne prouve pas qu'un modèle est installé ou qu'Hermès est connecté.

## Prérequis

- Une machine Linux dédiée et suffisamment dimensionnée pour le modèle choisi.
- Hermes Agent installé depuis sa documentation officielle.
- La pile KIMIA LLM démarrée et déclarée prête sur `http://127.0.0.1:8000/health/ready`.
- Une clé `KIMIA_API_KEY` définie dans l'environnement, identique à celle du gateway.
- Le modèle attendu visible dans `GET /v1/models`.

Le profil historique `qwen3.8:27b` demande environ 18–19 Go pour les poids quantifiés selon la fiche du projet, plus la mémoire nécessaire à l'inférence et au contexte. Ne le téléchargez pas sur une machine de 2 Go de RAM. Vérifiez la fiche du modèle et sa licence exacte avant toute redistribution ou usage commercial.

## Vérification et configuration

Depuis la racine du dépôt :

```bash
export KIMIA_API_KEY='votre-clé-locale'
export KIMIA_MODEL='qwen3.8:27b'
bash scripts/hermes/install-hermes-local.sh
```

Le script :
1. vérifie que Hermes est déjà installé ;
2. vérifie que le gateway KIMIA répond et que le modèle est prêt ;
3. vérifie l'authentification et la présence du modèle dans `/v1/models` ;
4. ouvre `hermes model` pour configurer le fournisseur « Custom endpoint ».

Valeurs à saisir dans Hermes :
- Base URL : `http://127.0.0.1:8000/v1`
- Model : valeur de `KIMIA_MODEL`
- API key : valeur de `KIMIA_API_KEY`

Si Hermes et le gateway tournent sur deux machines, `127.0.0.1` ne convient pas : utiliser un réseau privé, TLS et un pare-feu. Ne pas exposer Ollama directement sur Internet.

## Sécurité et limites

- Le script ne télécharge pas de poids, n'installe pas de serveur, n'écrase pas `~/.hermes/config.yaml` et n'active jamais `--yolo`.
- Ne jamais placer de secrets dans Git, les exemples de configuration ou le frontend.
- Ne pas activer des outils d'écriture/destructifs sans bac à sable, permissions minimales et sauvegarde.
- Une vérification HTTP du gateway n'est pas une preuve d'appel d'outil réussi depuis Hermes.

## Critères pour déclarer l'intégration TESTED

1. `/health/ready` répond `ready`.
2. `/v1/models` retourne le modèle attendu avec une clé valide et refuse une clé invalide.
3. Hermes réalise une conversation via le gateway.
4. Hermes réalise un appel d'outil autorisé et retourne le résultat.
5. Les journaux et tests ne révèlent aucun secret ni prompt privé.
6. Le contexte, la mémoire, les temps de réponse et les redémarrages sont vérifiés sur la machine cible.

État actuel : **IMPLEMENTED / non runtime-verified** tant que ces tests sur la machine cible ne sont pas documentés.
