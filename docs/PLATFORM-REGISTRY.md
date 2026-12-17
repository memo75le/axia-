# Registre canonique des plateformes AXIA

Les 20 plateformes retenues. Ces identifiants sont des repères de cadrage, pas une preuve de réalisation.
Chaque fiche décrit le périmètre métier proposé, l'état réel et les chemins mutualisés déjà présents.
Chaque plateforme dispose d'un contrat Pydantic dédié. L'endpoint authentifié
`POST /api/v1/platforms/{code}/domain/preview` valide et normalise un payload sans le sauvegarder ;
il s'agit d'une prévisualisation, pas d'un workflow métier. L'API expose aussi le registre canonique
via `/api/v1/platforms` et `/api/v1/platforms/{code}`, et les capacités prévues (sans exécution) via
`/api/v1/platforms/{code}/tools`.
Les [références publiques](PLATFORM-REFERENCE-RESEARCH.md) aident à cadrer les domaines encore imprécis ; elles ne sont pas des décisions produit.

## Découverte des outils

`GET /api/v1/platforms/{code}/tools` exige la permission `platform:read`. La réponse contient la fiche
canonique de la plateforme et les outils connus pour son périmètre. Chaque outil est actuellement marqué
`planned`, `implemented: false` et `execution_enabled: false` ; cette route ne déclenche aucune action.
Les opérations financières, médicales et autres fonctions métier doivent être conçues, validées et testées
avant de recevoir une implémentation ou d'être activées.

La prévisualisation des contrats exige `platform:read`. Les erreurs de validation retournent les chemins
et types de champs invalides, sans renvoyer les valeurs soumises. Cette route ne crée, ne modifie et ne
persiste aucune donnée.

Chaque plateforme dispose aussi d'un inventaire d'implémentation vérifiable :
`GET /api/v1/platforms/{code}/implementation` et `GET /api/v1/platforms/implementations`.
Les réponses indiquent le composant typé, les opérations sandbox disponibles et
`real_world_operations_enabled: false`. Cet inventaire ne transforme pas les contrats en intégrations réelles.

Chaque plateforme dispose d'une navigation canonique et de paramètres sandbox :
`GET /api/v1/platforms/{code}/navigation`, `GET/PUT /api/v1/platforms/{code}/settings`.
La navigation est publique dans le catalogue. Les paramètres exigent `platform:read` en lecture
et `system:operate` en écriture car ils sont globaux. Ils restent volatiles jusqu'à l'ajout d'une persistance PostgreSQL.

Les menus globaux authentifiés et filtrés par rôle sont exposés via `GET /api/v1/navigation`;
`GET /api/v1/platforms/{code}/navigation/menu` filtre les entrées de plateforme et précise
`can_manage`. Voir [Navigation et paramètres](NAVIGATION-SETTINGS.md).

Les plateformes MP01–MP20 disposent aussi d'un registre sandbox commun :
`POST/GET/DELETE /api/v1/platforms/{code}/sandbox/items`. Il valide le payload avec le contrat dédié,
stocke les données seulement en mémoire dans le processus, exige le rôle admin/owner pour écrire et
reste désactivé hors de `AXIA_ENV=development` avec `AXIA_PLATFORM_SANDBOX=true`.

Chaque plateforme expose également `GET /api/v1/platforms/{code}/engineering`, protégé par
`platform:read`. Il décrit un socle commun de langage, architecture, livraison, qualité et exploitation.
Ce profil est une convention d’ingénierie, pas un niveau opérationnel ni une preuve de déploiement.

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
| MP02 | AXIA Assurance | Contrat validable ; workflows non implémentés | [README](../platforms/MP02/README.md) |
| MP03 | AXIA Santé | Contrat validable ; workflows non implémentés | [README](../platforms/MP03/README.md) |
| MP04 | AXIA Science | Contrat validable ; workflows non implémentés | [README](../platforms/MP04/README.md) |
| MP05 | AXIA Éducation | Contrat validable ; workflows non implémentés | [README](../platforms/MP05/README.md) |
| MP06 | AXIA Territoire | Contrat validable ; workflows non implémentés | [README](../platforms/MP06/README.md) |
| MP07 | AXIA Tech | Contrat validable ; workflows non implémentés | [README](../platforms/MP07/README.md) |
| MP08 | AXIA Intelligence | Contrat validable ; workflows non implémentés | [README](../platforms/MP08/README.md) |
| MP09 | AXIA Connect | Contrat validable ; workflows non implémentés | [README](../platforms/MP09/README.md) |
| MP10 | AXIA Industrie | Contrat validable ; workflows non implémentés | [README](../platforms/MP10/README.md) |
| MP11 | AXIA Énergie | Contrat validable ; workflows non implémentés | [README](../platforms/MP11/README.md) |
| MP12 | AXIA Défense | Contrat validable ; workflows non implémentés | [README](../platforms/MP12/README.md) |
| MP13 | AXIA Planète | Contrat validable ; workflows non implémentés | [README](../platforms/MP13/README.md) |
| MP14 | AXIA Mobilité | Prototype suivi colis sandbox en mémoire ; non opérationnel | [README](../platforms/MP14/README.md) |
| MP15 | AXIA Média | Contrat validable ; workflows non implémentés | [README](../platforms/MP15/README.md) |
| MP16 | AXIA Commerce | Prototype marketplace sandbox en mémoire ; non opérationnel | [README](../platforms/MP16/README.md) |
| MP17 | AXIA État | Contrat validable ; workflows non implémentés | [README](../platforms/MP17/README.md) |
| MP18 | AXIA Social | Contrat validable ; workflows non implémentés | [README](../platforms/MP18/README.md) |
| MP19 | AXIA Loisirs | Contrat validable ; workflows non implémentés | [README](../platforms/MP19/README.md) |
| MP20 | AXIA Exploration | Contrat validable ; workflows non implémentés | [README](../platforms/MP20/README.md) |

Toute modification de cet inventaire doit être documentée et validée.
