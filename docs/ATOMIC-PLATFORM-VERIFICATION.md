# Vérification atomique des plateformes AXIA

## Résultat vérifié

- 20 méga-pôles sont déclarés.
- 4 plateformes KIMIA les regroupent.
- Chaque méga-pôle appartient à exactement une plateforme.
- Les 138 sous-plateformes ne sont pas un inventaire nominatif vérifié.
- Le total source recalculé est 140 unités annoncées; l’écart avec 138 reste à arbitrer.
- Les paiements réels restent désactivés.
- Aucun fournisseur de paiement réel n’est vérifié comme actif.

## Matrice PS atomique

| Code | Responsabilité atomique | Plateforme | Indépendance strictement vérifiée |
|---|---|---|---|
| MP01 | Finance, banque, marchés, crédit, investissement | Pôle A | Non — AXIA Finance, ID, Gateway, Documents, Notify et Audit sont transverses |
| MP02 | Assurance et courtage | Pôle A | Non — services transverses |
| MP03 | Santé et dossiers patients | Pôle B | Non — ID, consentements, Documents, Search, AI et Notify |
| MP04 | Science et recherche | Pôle B | Non — données et services transverses |
| MP05 | Éducation | Pôle B | Non — services transverses |
| MP06 | Territoire et BTP | Pôle C | Non — Gateway, Data, IA, cartographie et sécurité |
| MP07 | Tech, réseau et cloud | Pôle C | Non — Gateway, Data, sécurité et observabilité |
| MP08 | Intelligence et IA | Pôle C | Non — AI Studio, Data, Gateway et sécurité |
| MP09 | Connect et télécommunications | Pôle D | Non — ID, messagerie, CMS, documents et audit |
| MP10 | Industrie et robotique | Pôle C | Non — IoT, edge, OT, Data et sécurité |
| MP11 | Énergie | Pôle C | Non — IoT, OT, cartographie, audit et data |
| MP12 | Défense et souveraineté | Pôle D | Non — infrastructure dédiée, ID renforcée et audit |
| MP13 | Planète, agriculture et climat | Pôle C | Non — IoT, cartographie, data et edge |
| MP14 | Mobilité et logistique | Pôle C | Non — cartographie, IoT, edge, Gateway et Finance |
| MP15 | Média et culture | Pôle D | Non — CMS, stockage, messagerie, Documents et audit |
| MP16 | Commerce et e-commerce | Pôle A | Non — AXIA Finance est le système central |
| MP17 | État et institutions | Pôle D | Non — ID renforcée, Documents, signature et infrastructure |
| MP18 | Social, famille et RH | Pôle B | Non — consentements, Documents, Search et ID |
| MP19 | Loisirs et tourisme | Pôle A | Non — Finance, Documents, Notify et réservations |
| MP20 | Exploration scientifique | Pôle B | Non — données, IA, sécurité et services transverses |

## Écart bloquant avec la spécification PS indépendante

La spécification PS stricte exige:

- zéro dépendance inter-plateformes;
- zéro contrat inter-plateformes;
- aucun DNS, CA, load balancer, état ou ressource partagée;
- aucune API publique en phase 1;
- aucune interface graphique en phase 1.

L’architecture AXIA vérifiable actuellement contredit cette règle:

- les quatre pôles utilisent AXIA ID, Gateway, Data, AI Studio, Search, Notify, Documents et Audit;
- les quatre pôles peuvent dépendre d’AXIA Finance;
- les interfaces web prototypes existent;
- les contrats d’intégration sont documentés et ne sont pas tous opérationnels.

## Décision correcte

AXIA doit être traité comme un système à domaines regroupés avec services transverses tant que ces dépendances ne sont pas éliminées.
La variante strictement indépendante peut être obtenue en clonant localement les services nécessaires dans chaque domaine, sans appels cross-plateforme ni état partagé. Cette migration exige une nouvelle architecture approuvée; elle ne doit pas être simulée par des noms de modules ou des liens locaux.

## Interface et API

Le frontend AXIA actuel est un prototype de navigation. Il ne doit pas être présenté comme une application indépendante opérationnelle.
Les routes et fournisseurs externes restent à importer depuis les sources officielles. Aucun endpoint, fournisseur, prix, licence ou paiement ne doit être inventé.
