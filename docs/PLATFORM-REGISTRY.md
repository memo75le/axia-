# Registre canonique des plateformes AXIA

Les 20 plateformes retenues. Ces identifiants sont des repères de cadrage, pas une preuve de réalisation.
Chaque fiche décrit le périmètre métier proposé, l'état réel et les chemins mutualisés déjà présents.
Les fonctions spécifiques aux plateformes ne sont pas encore implémentées. L'API expose le registre canonique
via `/api/v1/platforms` et `/api/v1/platforms/{code}`, et les capacités prévues (sans exécution) via
`/api/v1/platforms/{code}/tools`.
Les profils d'agents IA par plateforme sont listés via `/api/v1/platforms/{code}/agents`.
Les [références publiques](PLATFORM-REFERENCE-RESEARCH.md) aident à cadrer les domaines encore imprécis ; elles ne sont pas des décisions produit.

## Découverte des outils

`GET /api/v1/platforms/{code}/tools` exige la permission `platform:read`. La réponse contient la fiche
canonique de la plateforme et les outils connus pour son périmètre. Chaque outil est actuellement marqué
`planned`, `implemented: false` et `execution_enabled: false` ; cette route ne déclenche aucune action.
Les opérations financières, médicales et autres fonctions métier doivent être conçues, validées et testées
avant de recevoir une implémentation ou d'être activées.

`GET /api/v1/platforms/{code}/agents` exige `agent:read` et génère 300 profils déterministes pour le code
de plateforme : 210 rôles de construction, 45 de coordination, 30 d'ingénierie plateforme/SRE et 15 spécialistes.
Le catalogue lui-même n'appelle pas Gemini. Les profils n'ont aucun outil accordé et ne peuvent pas modifier
le dépôt directement.

Un profil peut générer un brouillon de code à la demande via
`POST /api/v1/platforms/{code}/agents/{agent_id}/code` (`agent:run`, Gemini configuré requis). La réponse
est une proposition JSON limitée aux dossiers `api/`, `web/`, `domain/` et `tests/` de la plateforme.
L'API ne modifie aucun fichier et n'exécute aucune commande : la proposition doit encore être revue et appliquée.

| Code | Plateforme | État réel | Fiche |
|---|---|---|---|
| MP01 | AXIA Finance | Registre générique seulement | [README](../platforms/MP01/README.md) |
| MP02 | AXIA Assurance | Registre générique seulement | [README](../platforms/MP02/README.md) |
| MP03 | AXIA Santé | Registre générique seulement | [README](../platforms/MP03/README.md) |
| MP04 | AXIA Science | Registre générique seulement | [README](../platforms/MP04/README.md) |
| MP05 | AXIA Éducation | Registre générique seulement | [README](../platforms/MP05/README.md) |
| MP06 | AXIA Territoire | Registre générique seulement | [README](../platforms/MP06/README.md) |
| MP07 | AXIA Tech | Registre générique seulement | [README](../platforms/MP07/README.md) |
| MP08 | AXIA Intelligence | Registre générique seulement | [README](../platforms/MP08/README.md) |
| MP09 | AXIA Connect | Registre générique seulement | [README](../platforms/MP09/README.md) |
| MP10 | AXIA Industrie | Registre générique seulement | [README](../platforms/MP10/README.md) |
| MP11 | AXIA Énergie | Registre générique seulement | [README](../platforms/MP11/README.md) |
| MP12 | AXIA Défense | Registre générique seulement | [README](../platforms/MP12/README.md) |
| MP13 | AXIA Planète | Registre générique seulement | [README](../platforms/MP13/README.md) |
| MP14 | AXIA Mobilité | Registre générique seulement | [README](../platforms/MP14/README.md) |
| MP15 | AXIA Média | Registre générique seulement | [README](../platforms/MP15/README.md) |
| MP16 | AXIA Commerce | Registre générique seulement | [README](../platforms/MP16/README.md) |
| MP17 | AXIA État | Registre générique seulement | [README](../platforms/MP17/README.md) |
| MP18 | AXIA Social | Registre générique seulement | [README](../platforms/MP18/README.md) |
| MP19 | AXIA Loisirs | Registre générique seulement | [README](../platforms/MP19/README.md) |
| MP20 | AXIA Exploration | Registre générique seulement | [README](../platforms/MP20/README.md) |

Toute modification de cet inventaire doit être documentée et validée.
