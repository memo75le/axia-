# AXIA — matrice entités × plateformes × mini-cores (v1)

**Date :** 1er janvier 2027  
**Sources :** src/business-entities.js (main) ; AXIA — Registre technique global et traçabilité (Notion, v1.0 du 18 décembre 2026) ; registre AXIA Entities (Notion, état Prototype).  
**Statut :** proposition de rapprochement documentaire, non autorité juridique et non affectation de runtime.

## Pourquoi cette matrice existe

AXIA distingue :
- 12 entités commerciales (registre src/business-entities.js) ;
- 20 plateformes métier MP01–MP20 (src/ecosystem.js et registre technique) ;
- 56 systèmes historiques 00–55 ;
- les filiales géographiques/juridiques, qui ne sont pas identifiées de façon exhaustive dans les sources lues ;
- les mini-cores, qui sont des frontières d'exécution/isolation et non des entités commerciales.

Ces nomenclatures ne sont pas interchangeables. Une entité n'est pas automatiquement une société immatriculée, une filiale, une plateforme ou un mini-core.

## Matrice candidate

Le fichier CSV voisin contient exactement 12 lignes d'entités, avec des rapprochements candidats tirés du secteur et de la description de chaque entité. Tous les rapprochements sont explicitement marqués PROPOSED_FROM_DOMAIN et doivent être distingués d'une relation juridique ou d'un routage runtime déjà configuré.

| Entité | Plateforme candidate principale | Autres candidates | Application connue | Statut |
|---|---|---|---|---|
| AXIA Banques | MP01 AXIA Finance | — | KimiaPay | Relation métier documentée ; opérations réelles désactivées |
| IMNA Services | MP06 AXIA Territoire | — | Non spécifiée | Proposition par domaine |
| A-I Kimia Solar | MP11 AXIA Énergie | — | Non spécifiée | Proposition par domaine |
| AXIA IA | MP08 AXIA Intelligence | — | Non spécifiée | Proposition par domaine |
| Africa Services Juridiques | Non affectée | Service juridique transverse | Non spécifiée | Pas de plateforme juridique exclusive identifiée |
| AXIA Investissements | MP01 AXIA Finance | — | Non spécifiée | Proposition par domaine |
| Africa Développement AXIA | MP05 AXIA Éducation | — | Non spécifiée | Proposition par domaine |
| ADT | MP07 AXIA Tech | MP04 AXIA Science | Non spécifiée | Proposition par domaine |
| AFRI-K Shop | MP16 AXIA Commerce | — | AFRI-K Shop | Proposition par domaine |
| AXIA Agri-Tech | MP13 AXIA Planète | — | Non spécifiée | Proposition par domaine |
| AXIA Énergie et BTP | MP06 AXIA Territoire | MP10 AXIA Industrie ; MP11 AXIA Énergie | Non spécifiée | Proposition par domaine |
| AXIA Média et Finance | MP15 AXIA Média | MP01 AXIA Finance | Non spécifiée | Proposition par domaine |

## Règles de mini-core

1. Aucun mini-core n'est créé ni nommé dans cette matrice.
2. Ne pas générer automatiquement 12 × 20 mini-cores.
3. Une frontière mini-core doit correspondre à une unité de déploiement et de confiance justifiée (tenant, filiale, entité juridique, région, plateforme ou combinaison documentée).
4. Chaque mini-core devra porter au minimum tenant_id, entity_id, subsidiary_id, deployment_id, région de données, services autorisés, scopes d'identité, versions API/events/SDK, quotas, politiques de journalisation, sauvegarde/restauration et responsable humain.
5. Le mini-core local ne crée pas un ledger financier. MP01 AXIA Finance reste l'autorité unique du grand livre et des paiements partagés.
6. Les filiales et pays doivent être extraits des pièces d'entreprise et des contrats, pas déduits des noms de marque.

## Points de contrôle encore ouverts

- Liste des sociétés effectivement immatriculées, leurs juridictions, dirigeants, capital et liens de contrôle.
- Liste des filiales géographiques et leurs pays.
- Propriétaire métier, responsable technique et application cliente pour chaque entité.
- Confirmation des associations entité ↔ plateforme et des services partagés consommés.
- Politique de résidence, cloisonnement et accès aux données.
- Décision de topologie des mini-cores et tests d'isolation.
- Contrats d'événements, sagas, API et SDK entre mini-cores et services transverses.

## Conclusion

Cette livraison transforme les deux registres existants en une première matrice exploitable sans prétendre que les rattachements candidats, filiales, mini-cores ou statuts juridiques sont déjà configurés. Les champs inconnus restent explicitement inconnus.
