# Registre canonique des plateformes AXIA

Les 20 plateformes retenues. Ces identifiants sont des repères de cadrage, pas une preuve de réalisation.
Chaque fiche décrit le périmètre métier proposé, l'état réel et les chemins mutualisés déjà présents.
Les fonctions spécifiques aux plateformes ne sont pas encore implémentées. L'API expose le registre canonique
via `/api/v1/platforms` et `/api/v1/platforms/{code}`, et les capacités prévues (sans exécution) via
`/api/v1/platforms/{code}/tools`.
Les [références publiques](PLATFORM-REFERENCE-RESEARCH.md) aident à cadrer les domaines encore imprécis ; elles ne sont pas des décisions produit.

## Découverte des outils

`GET /api/v1/platforms/{code}/tools` exige la permission `platform:read`. La réponse contient la fiche
canonique de la plateforme et les outils connus pour son périmètre. Chaque outil est actuellement marqué
`planned`, `implemented: false` et `execution_enabled: false` ; cette route ne déclenche aucune action.
Les opérations financières, médicales et autres fonctions métier doivent être conçues, validées et testées
avant de recevoir une implémentation ou d'être activées.

MP01 dispose d'un prototype wallet en mémoire exposé par
`POST /api/v1/platforms/MP01/wallet/sandbox/accounts`,
`GET /api/v1/platforms/MP01/wallet/sandbox/accounts/{account_id}` et
`POST /api/v1/platforms/MP01/wallet/sandbox/transfers`. Ces routes exigent `system:operate` et le rôle
owner, `AXIA_ENV=development` et `AXIA_MP01_WALLET_SANDBOX=true`. Elles sont désactivées par défaut ;
les comptes sont fictifs, les données volatiles et aucun paiement réel n'est connecté.

MP16 dispose également d'un prototype sandbox de petites annonces temporaires et de négociation
(`GET/POST /api/v1/platforms/MP16/market/sandbox/listings`, offres et décision d'offre). Il est
activable uniquement en développement avec `AXIA_MP16_MARKET_SANDBOX=true`. Il ne prend aucun paiement
et ne déclenche aucune livraison.

MP14 dispose d'un suivi sandbox de colis par transitions d'état via
`POST /api/v1/platforms/MP14/mobility/sandbox/deliveries` et les routes `.../{delivery_id}`.
Il requiert `AXIA_MP14_MOBILITY_SANDBOX=true` en développement ; aucun GPS, dispatch ou drone n'est connecté.

| Code | Plateforme | État réel | Fiche |
|---|---|---|---|
| MP01 | AXIA Finance | Prototype wallet en mémoire ; non opérationnel | [README](../platforms/MP01/README.md) |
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
| MP14 | AXIA Mobilité | Prototype suivi colis sandbox en mémoire ; non opérationnel | [README](../platforms/MP14/README.md) |
| MP15 | AXIA Média | Registre générique seulement | [README](../platforms/MP15/README.md) |
| MP16 | AXIA Commerce | Prototype marketplace sandbox en mémoire ; non opérationnel | [README](../platforms/MP16/README.md) |
| MP17 | AXIA État | Registre générique seulement | [README](../platforms/MP17/README.md) |
| MP18 | AXIA Social | Registre générique seulement | [README](../platforms/MP18/README.md) |
| MP19 | AXIA Loisirs | Registre générique seulement | [README](../platforms/MP19/README.md) |
| MP20 | AXIA Exploration | Registre générique seulement | [README](../platforms/MP20/README.md) |

Toute modification de cet inventaire doit être documentée et validée.
