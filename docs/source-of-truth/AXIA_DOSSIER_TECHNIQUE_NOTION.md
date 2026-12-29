# AXIA IMPERIUM KIMIA — Dossier technique (source Notion, 29/12/2026)

> **Source :** fichier fourni par le propriétaire `AXIA_Notion_Technique.txt` (228 723 caractères,
> 31 fichiers de code embarqués). **Statut :** document de constat — rien n'a été exécuté ni testé
> pour ce dossier. **À lire** : les constats de la section 5 « Sécurité » sont des corrections
> obligatoires avant tout usage réel.
> **Ce fichier reprend les sections 1 à 7.** Les 31 fichiers de code embarqués (main.py, KIMIA_VAULT,
> kimia_os, écrans React Native, Android, etc.) sont dans le fichier d'origine ; ils ne sont pas
> recopiés ici, et aucune donnée n'est inventée.

## 1. Sommaire

1 Sommaire / 2 Plateformes et état réel / 3 Applications et prototypes / 4 Architecture et stack / 5 Sécurité : à corriger / 6 Feuille de route technique / 7 Idées / 8 Code source

## 2. Plateformes et état réel

- Backend FastAPI (main.py) : routes écrites, réponses simulées, pas de base de données branchée.
- Écrans React Native : WalletScreen et MobileMoneyScreen fournis. Le README annonce d'autres écrans, absents de ces fichiers.
- Android natif : manifest, MainActivity, MainApplication, ressources. Plusieurs classes référencées ne sont pas fournies.
- iOS, desktop Electron, portail web : décrits dans la documentation, code non fourni.
- KIMIA LLM 70B : réponse de chat écrite en dur, aucun modèle branché.
- Mobile Money, cartes, IBAN, trading : simulés, aucune API opérateur intégrée.

## 3. Applications et prototypes

- KIMIA OS (kimia_os_complete.py) : noyau simulé, génération de code par gabarits, bac à sable, filtre réseau simulé.
- KimiaVault (KIMIA_VAULT_SUPREME.py) : prototype de chiffrement en couches.
- Simulateur de neurones KIMIA (React).
- Prototypes web NextGen Global (client, QG, vitrine) : chiffres affichés fictifs. Leur code HTML n'est pas recopié en section 8.
- Page de démonstration AXIA (index.html, app.js, style.css).
- Lanceur Google Colab (newfile.py), buildozer.spec.
- Arborescences : plateforme (55 blocs) et parcours client. Ce sont des plans, pas du code fonctionnel.

## 4. Architecture et stack

Application (React Native) -> HTTPS -> API FastAPI -> PostgreSQL + Redis. Déploiement prévu : Docker Compose ou Google Cloud Run.
Stack visée : TypeScript, Zustand, React Navigation, PyJWT, Pydantic, Nginx, Firebase.
Incohérences à trancher : port 8000 ou 8080 ; 40+ ou 56 routes annoncées ; JWT 8 h (code) ou 24 h (docs) ; Côte d'Ivoire (documents) ou Congo-Brazzaville (ancrage actuel).

## 5. Sécurité et exactitude : à corriger avant tout usage réel

- **CRITIQUE** : `/api/auth/login` accepte n'importe quel mot de passe et délivre un jeton `GOLDEN`.
- **CRITIQUE** : secrets par défaut dans le code (`AXIA_MASTER_KEY`, `AXIA_JWT_SECRET`).
- Le « Kyber » est du ChaCha20, le « XSalsa20 » est de l'AES-GCM, le « BLAKE3 » est du SHA3-256. Ne pas annoncer de post-quantique.
- Mots de passe : utiliser Argon2id en hachage, pas un chiffrement réversible.
- Les mentions « inviolable » et « pas de hacker possible » sont à retirer.
- Les affirmations sur KIMIA (2 400 milliards de tokens, supérieur aux autres IA) ne sont prouvées par aucun fichier.
- Services financiers réels : agrément obligatoire (en zone CEMAC : BEAC / COBAC). Faire valider par un juriste.

## 6. Feuille de route technique

1. Authentification réelle + base PostgreSQL + migrations.
2. Secrets obligatoires (l'application refuse de démarrer sans eux).
3. Tests automatiques et intégration continue.
4. Un seul opérateur Mobile Money en bac à sable (MTN MoMo).
5. Portefeuille en comptabilité à double entrée.
6. KYC, puis pilote limité sous agrément ou avec un partenaire agréé.

## 7. Idées

- MVP : solde, transfert, historique.
- Démo publique clairement marquée « données fictives ».

## 8. Fichiers de code embarqués (dans le fichier source, non recopiés ici)

31 fichiers : `main.py` (387 lignes), `KIMIA_VAULT_SUPREME.py` (513), `kimia_os_complete.py` (1 834),
`requirements.txt`, `docker-compose.yml`, `WalletScreen.tsx`, `MobileMoneyScreen.tsx`,
`MainActivity.java`, `MainApplication.java`, `AndroidManifest.xml`,
`network_security_config.xml`, `strings.xml`, `colors.xml`, `styles.xml`, `splash.xml`,
`background_main.xml`, `fade_in.xml`, `slide_in_right.xml`, `slide_out_left.xml`,
`KIMIA_Neural_System_jsx_txt.htlm`, `index.html`, `app.js`, `style.css`, `newfile.py`,
`buildozer.spec`, `API.md`, `README.md`, `DEPLOY.md`, `Arborescence_`, `Script_arborescence_`,
`Parcours_client_`.
