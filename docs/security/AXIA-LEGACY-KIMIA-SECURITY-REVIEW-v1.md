# AXIA — réconciliation de l'API historique et audit de sécurité KIMIA v1

**Date d'analyse :** 1er janvier 2027  
**Source primaire :** `AXIA_MEGA_CODE_NOTION.txt`, compilé le 18 décembre 2026, archivé dans GitHub sur `main` sous `AXIA_IMPERIUM_KIMIA_GLOBAL/12_DOCUMENTATION/legacy/source/AXIA_MEGA_CODE_NOTION.txt` (import PR #30 fusionnée) et disponible dans Notion en trois pièces jointes contiguës.  
**Périmètre :** `main.py`, `API.md`, `KIMIA_VAULT_SUPREME.py`, `kimia_os_complete.py`.  
**Nature :** analyse statique documentaire du code fourni ; pas un audit de sécurité indépendant ni un test de production.

## 1. Provenance vérifiée

L'archive historique complète est bien conservée dans GitHub main :
- Import : [PR #30 — import du méga-code et rangement des prototypes](https://github.com/memo75le/axia-/pull/30), fusionnée le 18 décembre 2026.
- Fichier source : `AXIA_IMPERIUM_KIMIA_GLOBAL/12_DOCUMENTATION/legacy/source/AXIA_MEGA_CODE_NOTION.txt`.
- Manifest : `AXIA_IMPERIUM_KIMIA_GLOBAL/12_DOCUMENTATION/legacy/manifest.json`.
- Le manifest indique 6 830 lignes, 34 marqueurs de fichiers extraits, alors que la page Notion déclare 35 fichiers ; l'écart est conservé comme point de réconciliation, sans fabriquer un 35e extrait.

Les anciennes notes indiquant que l'archive était absente de GitHub sont donc corrigées. Le code importé est classé prototype hérité non audité ; l'import n'a exécuté aucun script et n'a déployé aucun service.

## 2. Inventaire des routes

Extraction directe des décorateurs FastAPI de `main.py` (lignes 151–416 de la section source) :
- **31 routes déclarées dans main.py**.
- **27 routes documentées dans API.md**.
- **25 couples méthode + chemin concordants** après normalisation du nom des paramètres de chemin.
- **6 routes de main.py absentes de API.md**.
- **2 routes de API.md sans handler correspondant dans main.py**.

### Routes déclarées dans main.py mais absentes de API.md

| Méthode | Chemin |
|---|---|
| GET | `/api/user/total-balance` |
| GET | `/api/kyc/status` |
| POST | `/api/kyc/submit` |
| GET | `/api/banking/iban` |
| GET | `/api/user/profile` |
| GET | `/health` |

### Routes documentées mais absentes de main.py

| Méthode | Chemin |
|---|---|
| GET | `/api/trading/orderbook/{asset}` |
| POST | `/api/defi/claim/{stake_id}` |

### Contrats divergents à résoudre

- `/api/mobilemoney/status/{ref}` dans le code contre `{reference}` dans API.md : même forme paramétrique, nom de paramètre différent.
- `/api/auth/register` : les champs et la réponse documentés ne correspondent pas au modèle/handler source.
- `/api/transfer/send` : le document décrit `recipient/network`, le code utilise `to/note`.
- `/api/trading/buy` : le document décrit `amount_fcfa/order_type`, le code utilise `amount/type/price`.
- `/api/card/create` : le document décrit `card_type`, le code utilise `type`.
- Le document décrit des bases URL `/v2`, alors que les handlers du fichier `main.py` utilisent des chemins `/api/...` sans préfixe `/v2`.

Le registre exact des routes est à conserver comme inventaire historique, pas comme contrat API de production. Les schémas Pydantic, permissions, statuts, exemples et versions doivent être réconciliés avant toute migration.

## 3. Défauts critiques du backend historique

Analyse de la source `main.py` :
- Valeurs de secours pour les secrets maître et JWT codées dans le source : l'application doit échouer en mode production si ces valeurs ne sont pas configurées.
- Authentification de démonstration : le login renvoie un utilisateur fixe et un tier constant.
- Inscription : le hash du mot de passe est calculé mais non persisté ; le TODO PostgreSQL est explicite.
- Refresh : retourne une valeur de démonstration fixe, sans validation de refresh token.
- Logout : ne révoque pas le token.
- Wallet : renvoie des soldes fixes de démonstration.
- Trading : buy/sell renvoient `FILLED` sans exécution de marché.
- Mobile Money, transferts, investissement, DeFi, KYC et cartes renvoient des références ou statuts simulés, sans partenaire ni grand livre réel.
- Conseils IA et analyse de portefeuille : réponses fixes, non reliées à un modèle ni à des données de portefeuille réelles.

**Conséquence :** ne pas réutiliser ces handlers comme services financiers réels. Ils doivent être migrés vers des adaptateurs sandbox explicites, avec des routes de production désactivées jusqu'à implémentation, persistance, contrôles et autorisations.

## 4. Kimia Vault Supreme — risques cryptographiques

Le nom « Vault Supreme » et les commentaires du code ne prouvent pas les garanties annoncées. L'analyse du source révèle :
- XSalsa20 est simulé par AES-GCM ; ce n'est pas XSalsa20.
- Kyber est simulé par ChaCha20-Poly1305 ; ce n'est ni Kyber ni ML-KEM et ne fournit pas de chiffrement post-quantique.
- BLAKE3 est simulé par SHA3-256 ; ce n'est pas BLAKE3.
- Le fallback Argon2 absent utilise SHA3-256, ce qui change silencieusement le profil de dérivation.
- Le commentaire « zeroing mémoire » fait seulement `del` sur les références Python ; il ne prouve pas l'effacement sécurisé de la mémoire.
- Le mécanisme anti-rejeu est en mémoire de processus et ne constitue pas une protection distribuée/persistante entre plusieurs réplicas.
- Scrypt `N=2^18` avec `r=8` a un coût mémoire important ; il doit être benchmarké et plafonné pour éviter le déni de service.
- Les affirmations d'inviolabilité et de durée de cassage ne sont pas justifiées par une preuve cryptographique.

**Décision technique :** ne pas utiliser cette implémentation comme coffre de production. Préserver le fichier historique, puis construire un module versionné fondé sur primitives standard auditées, KMS/HSM ou gestion de clés appropriée, formats de données explicites, rotation, tests de vecteurs et revue cryptographique indépendante. Ne jamais prétendre que le code historique est post-quantique.

## 5. KIMIA OS et sandbox — limites d'isolation

Le code décrit un kernel et un sandbox, mais l'exécution Python utilise `subprocess.run` sur le même hôte. L'environnement réduit les variables, mais ne crée pas à lui seul une frontière OS.
- Le scan de code est une liste de motifs/AST et ne peut pas prouver qu'un programme est sûr.
- Le lancement `subprocess.run` ne montre ni namespace, ni seccomp, ni cgroups, ni conteneur durci, ni utilisateur non privilégié, ni filesystem monté en lecture seule.
- Le commentaire « pas d'accès réseau ni filesystem réel » n'est donc pas démontré par le code fourni.
- `compile_project` joint des noms de fichiers fournis directement à `project_dir` sans rejet explicite des chemins absolus ou `..` : risque de traversal hors du dossier sandbox.
- Le générateur IA est explicitement basé sur des templates offline ; le statut mentionne « templates offline », pas un fournisseur LLM raccordé.
- Le Chaos Shield modifie automatiquement le préfixe d'API, sans preuve de synchronisation avec les routes ou les clients ; ce mécanisme peut interrompre les services légitimes.
- Le statut du modèle d'anomalies doit rester non entraîné jusqu'à preuve d'un entraînement valide.

**Décision technique :** le moteur doit rester désactivé par défaut hors tests. Toute exécution de code doit passer par une sandbox dédiée, avec séparation OS réelle, quotas, limites de fichiers, réseau fermé par défaut, timeouts, audit et tests adversariaux. Les changements dynamiques de routes ne doivent pas être activés sans protocole de compatibilité.

## 6. Plan de remédiation ordonné

1. Marquer tous les handlers financiers historiques comme legacy/demo ; ajouter des tests empêchant leur exposition en production.
2. Établir le contrat API canonique depuis les 31 handlers et les 27 routes documentées, en enregistrant les divergences ci-dessus.
3. Réconcilier les routes dans le backend actuel sans exposer les réponses simulées comme réelles.
4. Remplacer les secrets de secours par une configuration fail-closed et un gestionnaire de secrets.
5. Construire le coffre cryptographique de production à partir de primitives standard et de vecteurs de test ; garder le Vault historique en archive.
6. Remplacer le sandbox Python par une isolation OS dédiée et tester les traversées de chemins.
7. Connecter KIMIA à un fournisseur modèle seulement avec un adaptateur explicitement configuré ; sinon afficher « modèle non connecté ».
8. Réaliser des tests API, sécurité, intégration et charge ; joindre les rapports aux commits.

## 7. Statut honnête

- Archive historique : **PRESENT_IN_GITHUB_MAIN**.
- Inventaire historique des routes : **EXTRACTED**.
- Réconciliation de la documentation et du code : **PARTIAL — écarts listés**.
- Handlers financiers historiques : **DEMO / NOT PRODUCTION**.
- Vault historique : **NOT APPROVED FOR PRODUCTION**.
- Sandbox historique : **NOT A PROVEN OS ISOLATION**.
- Fournisseur IA du code historique : **OFFLINE TEMPLATES / NOT CONNECTED**.
- Audit indépendant : **NOT RUN**.
- Production : **NOT APPROVED**.

Sources : archive AXIA_MEGA_CODE_NOTION.txt, sections main.py et API.md ; KIMIA_VAULT_SUPREME.py ; kimia_os_complete.py.