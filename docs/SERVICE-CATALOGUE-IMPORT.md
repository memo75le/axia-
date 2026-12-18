# Import du catalogue de services AXIA

## Source utilisée

Fichier utilisateur : `Catalogue_Services_AXIA(1).xlsx`, onglets Synthèse, Légende, Catalogue, Micro-services et Sources.

## Import canonique

- 2 000 lignes au total dans l'onglet Catalogue.
- 385 services canoniques importés : 271 « Base – parcours client », 35 « Base – documentation », 79 « Proposé – diversification ».
- 1 615 lignes « Variante » exclues du registre de services distincts : la légende précise qu'il s'agit de déclinaisons générées par règles, non de services distincts.
- 35 noms de microservices référencés par l'onglet Micro-services ; la somme de leurs volumes d'utilisation est de 2 000 lignes.
- Les 385 services canoniques se répartissent en 15 « Réel pilote (janv. 2027) », 291 « Simulé (prêt à brancher) » et 79 « Plus tard (autorisation/partenaire) ».
- La synthèse de la feuille Excel, qui compte aussi les variantes, donne 40 « Réel pilote », 851 « Simulé », 398 « Plus tard (autorisation/partenaire) » et 711 « Plus tard (hors périmètre pilote) ».

Les lignes sources sont conservées sous forme compressée sans modifier les identifiants, noms, applications, domaines, statuts, priorités, exigences de partenaire ou affectations microservice. Le chargeur Node les expose via `src/services/catalogue.js`.

## Réserve de qualité importante

Le statut « Réel pilote » est repris tel qu'il apparaît dans le classeur. Il ne constitue pas, à lui seul, une preuve technique indépendante du branchement ou des autorisations. Le classeur signale aussi des exigences de partenaire ou d'agrément pour certains services ; ces exigences doivent être vérifiées avant toute activation ou mise en production.

## Limites

L'import du catalogue ne crée pas 385 endpoints ni 35 microservices déployés. Il fournit un registre vérifiable pour piloter leur implémentation par lots. Les variantes pays/opérateur/canal restent décrites par la source Excel et ne sont pas présentées comme des services distincts.
