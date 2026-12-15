# Import du catalogue de services AXIA

## Source utilisée

Fichier utilisateur : `Catalogue_Services_AXIA(1).xlsx`, onglets Synthèse, Légende, Catalogue, Micro-services et Sources.

## Import canonique

- 2 000 lignes dans l'onglet Catalogue.
- 385 services canoniques importés : 271 « Base – parcours client », 35 « Base – documentation », 79 « Proposé – diversification ».
- 1 615 lignes « Variante » exclues du registre de services distincts : la légende de la source précise qu'il s'agit de déclinaisons générées par règles et non de services distincts.
- 35 noms de microservices référencés par le catalogue complet.
- 15 services canoniques classés « Réel pilote (janv. 2027) », 291 « Simulé (prêt à brancher) », 79 « Plus tard (autorisation/partenaire) ».

Les lignes sources sont conservées sous forme compressée sans modifier les identifiants, noms, applications, domaines, statuts, priorités, exigences de partenaire ou affectations microservice. Le chargeur Node les expose via `src/services/catalogue.js`.

## Réserve de qualité importante

Le fichier classe certains services P1 comme « Réel pilote » tout en indiquant un partenaire ou agrément requis (ex. KYC, wallet, dépôt Mobile Money, transfert et paiement marchand). Le statut du tableur est importé fidèlement, mais ne prouve pas qu'une intégration réelle existe ni qu'une autorisation est obtenue. Avant toute mise en production, ces lignes doivent passer une vérification documentaire, contractuelle, technique et réglementaire.

## Limites

L'import du catalogue ne crée pas 385 endpoints ni 35 microservices déployés. Il fournit un registre vérifiable pour piloter leur implémentation par lots. Les variantes pays/opérateur/canal restent décrites par la source Excel et ne sont pas présentées comme des services distincts.
