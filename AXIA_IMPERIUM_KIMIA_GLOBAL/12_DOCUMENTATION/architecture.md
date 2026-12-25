# Architecture AXIA — référence

## Couches
- Portefeuille métier : 20 plateformes publiques MP01–MP20.
- Systèmes historiques : architecture détaillée 00–55, conservée comme nomenclature distincte.
- OS KIMIA : noyau, services, mémoire, agents et interfaces système à implémenter progressivement.
- SANDRA : supervision, coordination, arbitrage et audit ; runtime actif uniquement après preuve de connexion.
- Services transversaux : identité, gateway, documents, données, notifications et audit/sécurité.
- Espaces : AXIA Catalogue (vitrine), AXIA Console (clients), AXIA Console-Dev (interne), AXIA Lab (recherche et validation).

## Invariants
AXIA Finance reste l'autorité unique des paiements, remboursements et règlements. Les identifiants 00–55 ne remplacent jamais MP01–MP20. Les données sensibles sont cloisonnées par organisation, rôle, finalité et consentement.

## Statut
Architecture de référence ; ne constitue pas une preuve de déploiement ou de disponibilité en production.
