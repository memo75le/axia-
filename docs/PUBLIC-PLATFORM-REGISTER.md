# Registre officiel des plateformes publiques AXIA

## Règle de nomenclature

AXIA comporte **20 plateformes publiques**, identifiées MP01 à MP20. Les **4 pôles A à D** sont des regroupements internes de gouvernance et d'organisation. Ils ne remplacent pas les plateformes publiques et ne constituent pas des marques autonomes.

## Plateformes publiques

| Code | Plateforme | Pôle interne |
|---|---|---|
| MP01 | AXIA Finance | Pôle A |
| MP02 | AXIA Assurance | Pôle A |
| MP03 | AXIA Santé | Pôle B |
| MP04 | AXIA Science | Pôle B |
| MP05 | AXIA Éducation | Pôle B |
| MP06 | AXIA Territoire | Pôle C |
| MP07 | AXIA Tech | Pôle C |
| MP08 | AXIA Intelligence | Pôle C |
| MP09 | AXIA Connect | Pôle D |
| MP10 | AXIA Industrie | Pôle C |
| MP11 | AXIA Énergie | Pôle C |
| MP12 | AXIA Défense | Pôle D |
| MP13 | AXIA Planète | Pôle C |
| MP14 | AXIA Mobilité | Pôle C |
| MP15 | AXIA Média | Pôle D |
| MP16 | AXIA Commerce | Pôle A |
| MP17 | AXIA État | Pôle D |
| MP18 | AXIA Social | Pôle B |
| MP19 | AXIA Loisirs | Pôle A |
| MP20 | AXIA Exploration | Pôle B |

## Répartition interne

- **Pôle A :** MP01, MP02, MP16, MP19.
- **Pôle B :** MP03, MP04, MP05, MP18, MP20.
- **Pôle C :** MP06, MP07, MP08, MP10, MP11, MP13, MP14.
- **Pôle D :** MP09, MP12, MP15, MP17.

## Implémentation

- Source de vérité du registre : `src/platforms.js`.
- Chaque plateforme publique possède un identifiant stable, un code, un nom, un pôle interne et une route.
- Les regroupements historiques `platformSuites` de `src/ecosystem.js` restent utilisés comme vues internes de navigation pendant la transition ; ils ne doivent pas être présentés comme les 20 plateformes publiques.
- Les 12 entités commerciales demeurent un registre séparé dans `src/business-entities.js`.
- Les sous-plateformes détaillées ne sont ajoutées que lorsque leur nom est confirmé par les documents AXIA. Le total annoncé de 138 reste soumis à l'écart documenté de 140 dans les volumes par pôle ; aucune entrée ne doit être inventée pour masquer cet écart.

## État

Ce registre et sa validation automatisée sont implémentés dans cette branche de travail. Il ne signifie pas que les 20 plateformes disposent déjà de backends, d'API, de bases de données ou de déploiements indépendants.
