# AXIA — audit de réconciliation de l'architecture

**Date :** 31 décembre 2026  
**Statut :** AUDIT DOCUMENTAIRE INITIAL — sources manquantes et arbitrages signalés  
**Périmètre :** nomenclatures 00–55, plateformes MP01–MP20, entités commerciales, applications et services du dépôt.

## 1. Résultat principal

Les fichiers du dépôt décrivent plusieurs niveaux d'architecture complémentaires. Ils ne doivent pas être fusionnés en une seule liste ni utilisés comme synonymes.

| Niveau | Référentiel | Rôle | Source vérifiée |
|---|---|---|---|
| Groupe | AXIA Imperium Kimia Global | Maison mère / gouvernance générale | `README.md`, `docs/AXIA-ARBORESCENCE-DETAILLEE.md` |
| Entités | 12 entités commerciales | Unités métier du groupe ; qualification juridique individuelle encore requise | `src/business-entities.js`, `docs/inventory/AXIA-REPOSITORY-CLASSIFICATION.md` |
| Filiale bancaire | AXIA Banques (`banques`) | Entité du groupe responsable de l'offre bancaire KimiaPay, selon la décision propriétaire du 31-12-2026 | `docs/architecture/AXIA-BANQUES-KIMIAPAY-OWNERSHIP.md` |
| Plateformes | MP01–MP20 | Domaines numériques publics du groupe | `docs/PLATFORM-REGISTRY.md`, `platforms/MPxx/README.md` |
| Pôles | Pôle A–D | Regroupements internes des 20 plateformes | `src/ecosystem.js` |
| Systèmes historiques | 00–55 | Nomenclature fonctionnelle et technique historique | `architecture/README.md`, `docs/AXIA-ARBORESCENCE-DETAILLEE.md` |
| Applications | `apps/` et applications historiques | Interfaces et produits logiciels | `README.md`, dossiers applicatifs |
| Services transverses | `services/`, `packages/`, backend | Capacités partagées par plusieurs entités ou plateformes | `docs/inventory/AXIA-REPOSITORY-CLASSIFICATION.md` |

## 2. Invariants confirmés dans les sources présentes

1. Le portefeuille technique contient 20 identifiants de plateforme, MP01 à MP20.
2. Les plateformes sont regroupées dans quatre pôles internes ; les pôles ne remplacent pas les identifiants MP.
3. Le registre d'entités contient 12 identifiants commerciaux ; il ne prouve pas à lui seul que les douze sont des sociétés juridiquement constituées.
4. La nomenclature historique contient 56 systèmes, 00 à 55.
5. AXIA Catalogue, AXIA Console et AXIA Console-Dev sont les trois espaces principaux ; AXIA Lab est rattaché à Console-Dev.
6. MP01 AXIA Finance est le système financier technique de référence existant pour le Payment Core et le ledger.
7. AXIA Banques est une entité/filiale du groupe ; KimiaPay est son application financière. La propriété métier de KimiaPay et la responsabilité technique de MP01 sont deux relations différentes.
8. Les prototypes MP01 wallet, MP14 colis et MP16 marketplace sont sandbox ; aucun n'établit une activité financière de production.
9. Les outils du registre plateforme sont décrits comme prévus et non exécutables ; un contrat ou un README n'est pas une preuve d'opération.

## 3. Matrice de correspondance — ce qui est prouvé et ce qui ne l'est pas

| Objet | Entité propriétaire | Plateforme / système technique | Application / sortie | Confiance |
|---|---|---|---|---|
| KimiaPay | AXIA Banques | MP01 AXIA Finance pour Payment Core et ledger partagés | `apps/kimia-pay/` | Élevée pour propriété décidée ; intégrations non réalisées |
| Wallet sandbox MP01 | À rattacher métier à valider | MP01 AXIA Finance | API sandbox MP01 | Élevée pour le périmètre technique ; pas de compte réel |
| AXIA Console | Groupe AXIA | Services transverses / backend | `apps/axia-console/` | Élevée pour le rôle documenté ; intégration partielle |
| AXIA Console-Dev | Groupe AXIA | Services techniques et AXIA Lab | `apps/axia-console-dev/` | Élevée pour le rôle documenté ; intégration à compléter |
| AFRI-K Shop | AXIA / entité commerce à préciser dans le registre | MP16 AXIA Commerce et Payment Core partagé | App(s) commerce à réconcilier | Moyenne ; paiement réel désactivé |
| Suivi colis sandbox | Entité métier à préciser | MP14 AXIA Mobilité | API sandbox MP14 | Élevée pour le prototype, faible pour le produit complet |
| Autres services des entités | À vérifier un par un | MP01–MP20 selon contrats approuvés | Apps/sites à inventorier | Insuffisante pour conclure |

Aucune correspondance non documentée n'est complétée par supposition.

## 4. État des 56 systèmes

Le fichier `architecture/README.md` classe les 56 systèmes en quatre statuts documentaires : `Documentation`, `Partiel`, `Structure seulement` et `Non documenté` (aucun statut de production n'est déduit).

Les systèmes 00–55 ont des README et chemins relatifs. Cela prouve l'existence de la structure et de descriptions, pas l'existence d'un exécutable pour chaque système. Les systèmes 01, 06–08, 12–15, 20, 29–31, 34, 41–42, 55 et d'autres portent des statuts partiels dans l'index ; les systèmes explicitement marqués « Structure seulement » restent des coquilles documentaires ou des squelettes.

Le détail ligne par ligne reste dans `architecture/README.md` et `docs/AXIA-ARBORESCENCE-DETAILLEE.md` ; ce rapport ne remplace pas ces sources.

## 5. Divergences et arbitrages nécessaires

### 5.1 Entité vs plateforme

Les pages d'entités et les fiches MP ne représentent pas la même chose. AXIA Banques ne doit pas être renommée MP01 et KimiaPay ne doit pas être créée comme filiale séparée. MP01 est une plateforme technique financière mutualisée ; AXIA Banques porte la responsabilité métier de KimiaPay.

### 5.2 Source historique vs architecture de référence

`architecture/` et `AXIA_IMPERIUM_KIMIA_GLOBAL/` ont des rôles différents selon l'audit de classement. Il ne faut ni supprimer ni déplacer les sources historiques sans matrice de dépendances, imports, consommateurs et plan de retour arrière.

### 5.3 Arborescence V5 officielle

L'issue GitHub #3 indique que le setup V5 et l'archive `AXIA_SITES_NORME_5.zip` sont à fournir s'ils ne sont pas dans le dépôt. Sans ces pièces, la conformité complète à la V5 ne peut pas être déclarée.

### 5.4 API originales

`docs/INTEGRATION-API.md` indique que l'export original des routes API et simulations manque. Les routes présentes dans le backend peuvent être inventoriées depuis le code, mais elles ne doivent pas être présentées comme un import fidèle des API historiques.

### 5.5 Statut juridique des entités

Le registre des 12 entités est un registre métier. Il faut les pièces juridiques du fondateur pour confirmer lesquelles sont des filiales légalement constituées, des marques ou des unités internes. La décision explicite sur AXIA Banques est enregistrée dans le dossier KimiaPay, sans extrapolation automatique aux onze autres.

## 6. Sources à fournir pour lever les blocages

- [À FOURNIR] archive complète AXIA V5 / setup V5 et `AXIA_SITES_NORME_5.zip`.
- [À FOURNIR] export original API et simulations avec provenance et date.
- [À FOURNIR] dossier juridique et organigramme approuvé des entités et filiales.
- [À FOURNIR] correspondance officielle systèmes 00–55 ↔ plateformes MP01–MP20 ↔ entités ↔ applications.
- [À FOURNIR] décisions de propriété et de responsabilité pour les applications hors KimiaPay.
- [À FOURNIR] contrats et statuts des prestataires financiers, Mobile Money, cartes, marchés et crypto.

## 7. Prochaines étapes recommandées

1. Geler les identifiants existants : 12 entités, 20 plateformes, 4 pôles et 56 systèmes.
2. Importer les sources V5 et API manquantes sans écraser les originaux.
3. Construire la matrice complète de correspondance avec une colonne source, date, statut, preuve et responsable.
4. Réconcilier les applications une par une avec leur entité propriétaire et leurs dépendances de plateforme.
5. Ne déplacer aucun fichier tant que les imports et consommateurs ne sont pas prouvés.
6. Ajouter des tests de cohérence aux registres, puis ouvrir des PR distinctes par domaine.

## 8. Limites de cet audit

Audit documentaire des sources accessibles dans le dépôt au 31 décembre 2026. Il n'inclut pas les fichiers privés non présents, les pièces papier, les archives absentes, les services externes ni une validation juridique. Aucun composant n'est déclaré opérationnel sur la seule base de ce rapport.
