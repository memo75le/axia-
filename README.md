# AXIA IMPERIUM KIMIA GLOBAL

Socle de préparation technique multi-produits du groupe AXIA.

> Version de travail : présentation web et navigation multi-produits. Ce dépôt ne prouve pas la mise en production des services financiers, de paiement, d'identité ou d'IA.

## Premier lot
- AXIA Groupe : site institutionnel.
- AXIA Hub : portail de navigation.
- AXIA Pilot : espace de pilotage de démonstration.
- KimiaPay : parcours informatif, sans opération financière réelle.
- AFRI-K Shop : vitrine catalogue, sans paiement.
- AXIA Services : catalogue fonctionnel et domaines d'intégration.

## Démarrage
Aucune dépendance d'exécution n'est nécessaire. Ouvrir `index.html` dans un navigateur. Les contrôles se lancent avec `npm test` et `npm run check` (Node.js 20+).

## Règles de travail
- Ne pas inventer les chemins API : importer et vérifier les sources originales avant de générer les contrats.
- Ne jamais présenter une transaction simulée comme réelle.
- Ne jamais placer de secrets dans le frontend.
- L'arborescence officielle AXIA reste la référence ; ce socle est isolé jusqu'au rapprochement avec la V5.
- Aucun changement n'est fusionné dans `main` sans revue et validation humaine.

Le projet est compatible avec un hébergement statique. Un déploiement réel nécessite les accès et validations du propriétaire. Voir `docs/`.

## Architecture et entités AXIA
Le portefeuille comprend **20 plateformes publiques AXIA**, regroupées par **4 pôles internes** ; les **12 entités commerciales** restent un registre séparé. Voir `docs/PUBLIC-PLATFORM-REGISTER.md` et `src/platforms.js`.
- `src/business-entities.js` — registre des douze entités et identifiants `entity_id`.
- `apps/axia-entities/index.html` — portail des espaces métier.
- `apps/axia-console/index.html` — console AXIA avec sélecteur des douze entités.
- `src/ecosystem.js` — catalogue technique des vingt mégapôles, non utilisé comme nomenclature commerciale.
- `src/payment-architecture.js` — architecture de paiement centralisée ; aucun prestataire réel n'est activé.

### Outils créatifs et sécurité
- `apps/axia-nolva/index.html` — atelier SVG avec import d'images et export SVG/PNG.
- Bibliothèque AXIA — ressources conservées dans IndexedDB sur l'appareil courant, sans synchronisation distante.
- `src/security/crypto.js` — chiffrement serveur AES-256-GCM, clé injectée par secret manager.
- Voir `docs/AXIA-TOOLS-SECURITY.md` pour les limites et les exigences avant production.

### Identité visuelle 3D
- [Identité visuelle 3D des 20 mégapôles](docs/3D-VISUAL-IDENTITY.md) — style mixte et interactions animées.
- Le registre `src/visual-identity.js` définit un univers visuel spécifique pour chacun des 20 domaines. Les aperçus CSS proposent l'activation/désactivation de l'animation et le changement d'objet présenté, avec contrôles accessibles.
- Les pages de domaine affichent un aperçu CSS interactif ; les scènes WebGL/3D finales, les modèles et leurs intégrations métier restent à réaliser.

### Organisation des pages et ambiance visuelle
- Les pages métier privilégient le texte, les informations, les modules et les services.
- Les objets 3D sont regroupés dans une zone d'attraction facultative, après le contenu principal.
- Des arrière-plans vivants discrets (halos et particules) donnent une ambiance aux pages, avec adaptation mobile et respect de la réduction des animations.

## Arborescence officielle
L’arborescence complète est disponible dans [`AXIA_IMPERIUM_KIMIA_GLOBAL/`](AXIA_IMPERIUM_KIMIA_GLOBAL/). Elle couvre les systèmes `00_QG_DIGITAL` à `55_INNOVATION_LAB`.

Pour la reconstruire après un clonage ou une suppression locale :

```bash
python3 scripts/create_arborescence.py
```
