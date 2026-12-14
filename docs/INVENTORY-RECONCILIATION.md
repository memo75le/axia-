# Audit de l’inventaire des sous-plateformes AXIA

- Date : 2026-12-13
- Statut : audit de source ; inventaire détaillé incomplet
- Périmètre technique : quatre regroupements internes (Pôles A à D)
- Règle : ne pas transformer des fonctions, dossiers techniques ou microservices en sous-plateformes sans validation.

## 1. Résultat de la vérification

Le document « AXIA GROUP — Projet Total » annonce 138 sous-plateformes et donne un nombre par méga-pôle. L’addition des 20 nombres publiés donne **140**, et non 138.

| Méga-pôle | Plateforme KIMIA | Nombre annoncé dans la source |
|---|---|---:|
| MP01 Finance | Pôle A | 8 |
| MP02 Assurance | Pôle A | 4 |
| MP03 Santé | Pôle B | 10 |
| MP04 Science | Pôle B | 7 |
| MP05 Éducation | Pôle B | 6 |
| MP06 Territoire | Pôle C | 7 |
| MP07 Tech | Pôle C | 7 |
| MP08 Intelligence | Pôle C | 6 |
| MP09 Connect | Pôle D | 4 |
| MP10 Industrie | Pôle C | 7 |
| MP11 Énergie | Pôle C | 7 |
| MP12 Défense | Pôle D | 4 |
| MP13 Planète | Pôle C | 9 |
| MP14 Mobilité | Pôle C | 7 |
| MP15 Média | Pôle D | 11 |
| MP16 Commerce | Pôle A | 8 |
| MP17 État | Pôle D | 6 |
| MP18 Social | Pôle B | 11 |
| MP19 Loisirs | Pôle A | 5 |
| MP20 Exploration | Pôle B | 6 |
| **Total recalculé** | | **140** |

### Totaux par plateforme

| Plateforme | Méga-pôles regroupés | Total des nombres annoncés |
|---|---|---:|
| Pôle A | MP01, MP02, MP16, MP19 | 25 |
| Pôle B | MP03, MP04, MP05, MP18, MP20 | 40 |
| Pôle C | MP06, MP07, MP08, MP10, MP11, MP13, MP14 | 50 |
| Pôle D | MP09, MP12, MP15, MP17 | 25 |
| **Total** | **20 méga-pôles** | **140** |

## 2. Niveau de détail réellement disponible

- **MP01 Finance :** la source donne les huit noms suivants : Banque, Marchés, Crédit, Investissement, Crypto, Fintech, Comptabilité et Économie.
- **MP02 à MP20 :** la source consultée donne les volumes annoncés et les grandes capacités sectorielles, mais pas une liste nominative exhaustive des sous-plateformes pour chacun de ces pôles.
- **Arborescence AXIA_IMPERIUM_KIMIA_GLOBAL :** elle décrit des systèmes, dossiers applicatifs et composants techniques numérotés. Ce référentiel est utile pour l’architecture et les raccordements, mais il ne constitue pas une liste validée des 138 sous-plateformes métier.

## 3. Décisions de gestion de l’écart

1. Conserver les 20 méga-pôles et leur rattachement aux quatre plateformes KIMIA.
2. Ne pas renommer arbitrairement les 140 unités annoncées en 138.
3. Garder les huit sous-plateformes Finance comme inventaire nominatif vérifié.
4. Marquer les autres volumes comme « annoncés — détail à importer » jusqu’à réception d’un catalogue nominatif.
5. Faire valider l’écart de deux unités par le propriétaire du référentiel avant de figer le nombre officiel.
6. Distinguer dans le dépôt les sous-plateformes métier, les plateformes transverses, les systèmes techniques, les applications, les agents et les microservices.

## 4. Prochaine étape d’import

Pour chaque sous-plateforme validée, le registre devra contenir au minimum :
- identifiant stable et nom officiel ;
- méga-pôle source et plateforme KIMIA ;
- mission et périmètre fonctionnel ;
- modules et dépendances ;
- propriétaire métier et équipe technique ;
- données traitées et niveau de sensibilité ;
- canaux concernés (site, application, agent, API) ;
- contrats API et événements, lorsqu’ils existent ;
- statut : source, documenté, prototype, test ou production.

## 5. Garde-fou paiement

Tous les parcours payants sont raccordés au système central AXIA Finance. Les autres sous-plateformes peuvent initier une demande métier, mais ne créent pas leur propre ledger, portefeuille ou moteur de règlement. Aucun fournisseur ni paiement réel n’est déclaré actif sans contrat, secrets côté serveur, webhooks vérifiés, rapprochement, tests et autorisations.

---
