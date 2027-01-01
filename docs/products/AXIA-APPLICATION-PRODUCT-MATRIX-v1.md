# AXIA — matrice applications, produits et parcours v1

**Date :** 1er janvier 2027  
**Sources :** README.md, apps/README.md, apps/*/README.md et inventaire des fichiers suivis.  
**Statut :** cartographie documentaire ; les rattachements plateforme sont candidats, pas une preuve d'intégration fonctionnelle.

## Principes
- Une application est un canal ou une interface ; une plateforme MP01–MP20 porte un domaine métier ; une entité commerciale possède un périmètre métier. Ces notions ne sont pas interchangeables.
- Un fichier HTML présent ne prouve pas qu'un parcours est connecté au backend.
- Les prototypes restent distincts des services opérationnels.
- Les associations ci-dessous sont candidates et doivent être confirmées par les fiches produit canoniques.

## Applications recensées

| Application | Chemin présent | Rôle | Plateforme candidate | État observable |
|---|---|---|---|---|
| AXIA Catalogue | `apps/axia-catalogue/` | Vitrine publique, catalogue, pages plateformes | MP01–MP20 | Prototype web ; backend/production non démontrés |
| AXIA Console | `apps/axia-console/` | Portail client : clés API, usage, coûts, limites, facturation, docs, support | Transverse | HTML présent ; intégration backend à valider |
| AXIA Console-Dev | `apps/axia-console-dev/` | Espace privé développeurs/admin | Transverse | README présent ; interface/RBAC à implémenter et valider |
| KimiaPay | `apps/kimia-pay/` | Application financière de AXIA Banques | MP01 AXIA Finance | Prototype HTML/JS ; transactions réelles désactivées |
| AFRI-K Shop | `apps/afrik-shop/` | Vitrine commerce | MP16 AXIA Commerce | Prototype HTML/JS ; paiement réel non démontré |
| AXIA Entities | `apps/axia-entities/` | Portail des douze entités métier | Transverse | HTML présent ; rôles et données à valider |
| AXIA Pilot | `apps/axia-pilot/` | Espace de pilotage de démonstration | Transverse / QG | Prototype HTML/JS ; KPI temps réel non démontrés |
| AXIA Assistant | `apps/axia-assistant/` | Interface assistant | MP08 AXIA Intelligence (candidat) | Prototype HTML/JS ; modèle/outils non connectés par preuve |
| AXIA NOLVA | `apps/axia-nolva/` | Atelier SVG, import d'images, export SVG/PNG | MP07 AXIA Tech (candidat) | Interface présente ; tests et sécurité fichiers à vérifier |
| Applications mobiles | `apps/mobile/` | Base documentaire React Native | Transverse | README présent ; application publiée non démontrée |
| Design System Showcase | `apps/design-system-showcase/` | Présentation des composants UI | Transverse | README présent ; couverture et conformité à auditer |
| AXIA Groupe | À LOCALISER | Site institutionnel cité dans README | Transverse | Chemin/artefact à confirmer |
| AXIA Hub | À LOCALISER | Portail de navigation cité dans README | Transverse | Chemin/artefact à confirmer |
| AXIA Services | À LOCALISER | Catalogue de services/intégrations cité dans README | Transverse | Chemin/artefact à confirmer |

## Parcours minimum à construire

### Catalogue
Découverte → consultation du périmètre et du statut → documentation → demande d'accès/support. Pas d'achat ni d'activation sans offre et contrat validés.

### Console client
Authentification → organisation/projet → création, rotation et révocation des clés → usage/quotas → coûts/factures → documentation/support. Autorisation côté serveur, audit et affichage sécurisé des secrets obligatoires.

### Console-Dev
MFA → RBAC → projet/environnement → opérations administratives contrôlées → observabilité → audit → approbation humaine. Aucun déploiement de production ou changement de permissions dans cette livraison.

### KimiaPay
Inscription/KYC → compte → consultation → opération → historique → support. Ne pas activer tant que licences, partenaires, ledger, rapprochement, KYC/AML, anti-fraude et tests E2E ne sont pas établis. Les handlers historiques sont des démonstrations.

### AFRI-K Shop
Catalogue → fiche produit → panier → commande → livraison/retour → support. Paiement désactivé jusqu'à validation des intégrations.

## Contrat de fiche produit à compléter
- Identifiant stable, nom, propriétaire métier, responsable technique, version.
- Utilisateurs, rôles et matrice RBAC.
- Parcours, erreurs et critères d'acceptation.
- Données, finalités, conservation et suppression.
- APIs/services propriétaires, contrats, événements, idempotence.
- Sécurité, accessibilité, quotas et observabilité.
- Tests unitaires, intégration, E2E, charge et restauration.
- Statut par fonctionnalité : SPECIFIED / IMPLEMENTED / TESTED / BLOCKED.
- Responsable humain, date de validation et sources.

## Blocages
1. Relier les fiches produit canoniques et le backlog 300 tâches à chaque application.
2. Connecter les consoles à une identité et un backend réels.
3. Séparer les contrats API de production de l'inventaire historique.
4. Faire valider juridiquement et réglementairement les opérations financières ; aucune opération réelle n'est activée.
5. Localiser les artefacts AXIA Groupe, AXIA Hub et AXIA Services.
6. Confirmer les statuts par tests automatisés et manuels.

## Conclusion
Le dépôt contient plusieurs interfaces et prototypes, mais ne démontre pas encore une suite de produits complète et connectée. Cette matrice évite de confondre présence de fichiers et produits terminés.
