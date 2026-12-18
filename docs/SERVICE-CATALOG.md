# Catalogue des services AXIA

## Source et décompte

Le dossier technique, section 2.3, nomme 10 services initiaux puis 12 services « à ajouter », soit **22 noms explicitement listés**. Le titre de la section d'organisation indique « 30_MICROSERVICES », mais le passage consulté n'en énumère que 22. Les huit noms manquants ne sont pas inventés dans ce registre.

## Services nommés dans la source

| Domaine | Services |
|---|---|
| Transverse | auth_service, user_service, notification_service, security_service, document_service, search_service |
| Finance | wallet_service, payment_service, ledger_service, trading_service, invest_service, credit_service, card_service, tontine_service |
| Intelligence | ai_service |
| Données | analytics_service |
| Conformité | kyc_service, aml_service |
| Commerce | market_service |
| Activités | insurance_service, rewards_service |
| Communication | chat_service |

## Contrats avant implémentation

Chaque service devra définir avant son premier endpoint :
- propriétaire métier et plateforme ;
- modèle de données et frontière de persistance ;
- authentification et autorisations ;
- schémas de requête/réponse versionnés ;
- erreurs normalisées et validation ;
- idempotence pour les commandes à effet de bord ;
- journal d'audit, corrélation et métriques ;
- tests unitaires et d'intégration.

Les chemins HTTP, ports, schémas SQL et événements ne sont pas inventés dans ce catalogue : ils seront ajoutés à partir des contrats approuvés. Le registre ne prouve pas qu'un service existe ou tourne.
