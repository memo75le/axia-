# Première tranche fonctionnelle : suivi UTM

## Source AXIA

- Service : `SVC-0010` — « Utm tracker ».
- Application : Commun.
- Domaine : Acquisition & marketing.
- Microservice du catalogue : `growth-service`.
- Statut du classeur : « Simulé (prêt à brancher) ».
- Autorisation / partenaire : « Aucune spécifique ».

## Implémentation

Le module `src/growth/utm-tracker.js` :
- extrait les six paramètres UTM reconnus ;
- valide la taille et le contenu des valeurs ;
- construit une URL HTTP(S) avec paramètres UTM ;
- conserve les paramètres de requête non UTM existants ;
- refuse les protocoles non HTTP(S) et les clés non reconnues.

## Limites exactes

Cette tranche est une bibliothèque locale déterministe. Elle ne collecte aucune visite, ne persiste aucune donnée, ne dépose aucun cookie, ne transmet rien à Meta/Google et n'appelle aucune API externe. Le statut « Simulé » reste celui du classeur source. Le code local ne signifie pas que le microservice growth-service est déployé.
