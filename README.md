# AXIA IMPERIUM KIMIA GLOBAL

**Entité de projet :** AXIA Imperium Kimia Global · **Marque :** AXIA  
**État :** fondation technique en développement — non-production.

Ce dépôt rassemble les applications, le socle backend, le registre des plateformes, l'architecture, les migrations de base de données et les documents de référence. La présence de code ou de documentation ne prouve pas qu'un service est déployé ou exploitable en production.

> Le dépôt ne prouve pas la mise en production des services financiers, de paiement, d'identité ou d'IA. Les licences, autorisations, validations du propriétaire et intégrations réelles restent à obtenir.

## Espaces distincts

- **AXIA Catalogue** : vitrine publique et découverte des plateformes.
- **AXIA Console** : espace client (services, clés, usage, coûts et facturation).
- **AXIA Console-Dev** : espace interne de développement et d'administration.
- **AXIA Lab** : composant transversal de recherche, essais et validation, non un quatrième espace principal.

## Premier lot et applications

- AXIA Groupe : site institutionnel.
- AXIA Hub : portail de navigation.
- AXIA Pilot : espace de pilotage de démonstration.
- **KimiaPay : application financière appartenant à la filiale AXIA Banques** ; elle regroupe les services Banque, Wallet, Paiements, Transferts, Trading, Investissement, Crypto, Crédit et Banque Pro. L'interface actuelle reste en préparation, sans opérations réelles.
- AFRI-K Shop : vitrine catalogue, sans paiement.
- AXIA Services : catalogue et domaines d'intégration.
- `apps/axia-catalogue/` : catalogue public progressif.
- `apps/axia-console/` : espace client (socle à connecter).
- `apps/axia-console-dev/` : espace développeur/admin (socle à connecter).
- `apps/axia-entities/` : portail des douze entités métier.
- `apps/axia-nolva/` : atelier SVG avec import d'images et export SVG/PNG.
- `apps/mobile/` : base documentaire et structure mobile.

Les écrans de démonstration et les prototypes ne doivent pas être présentés comme des services de production.

## Classement complet du dépôt

- [Audit de classement AXIA et plan de réconciliation](docs/inventory/AXIA-REPOSITORY-CLASSIFICATION.md).
- [Carte exhaustive des fichiers suivis (chemin, domaine, type, statut de revue, taille et SHA)](docs/inventory/REPOSITORY-FILE-MAP.csv).

## Architecture et registres

Le portefeuille comprend **20 plateformes publiques AXIA**, regroupées par **4 pôles internes** ; les **12 entités commerciales** restent un registre séparé. Les systèmes historiques 00–55 sont une troisième nomenclature distincte.

- `platforms/` : fiches canoniques MP01–MP20.
- `src/ecosystem.js` : registre technique des vingt plateformes.
- `src/business-entities.js` : registre des douze entités et identifiants `entity_id`.
- `src/payment-architecture.js` : architecture de paiement centralisée ; aucun prestataire réel n'est activé.
- `architecture/` : systèmes historiques 00 à 55, avec statuts et liens vers les composants présents.
- `backend/` : API FastAPI et noyau OS KIMIA.
- `database/` : schéma, migrations et données de référence.
- `services/`, `packages/`, `infra/`, `security/`, `observability/` : fondations et contrats techniques.
- `docs/` : architecture, état réel, parcours, sécurité et normes d'ingénierie.

Références :
- [Architecture technique](docs/ARCHITECTURE.md)
- [État réel du socle](docs/STATUS-REAL.md)
- [Propriété AXIA Banques / KimiaPay](docs/architecture/AXIA-BANQUES-KIMIAPAY-OWNERSHIP.md)
- [Plateformes MP01–MP20 et trois espaces](docs/AXIA-PLATEFORMES-MP01-MP20.md)
- [Arborescence détaillée des systèmes 00 à 55](docs/AXIA-ARBORESCENCE-DETAILLEE.md)
- [Parcours client](docs/AXIA-PARCOURS-CLIENT.md)
- [Code existant](docs/AXIA-CODE-EXISTANT.md)
- [Documents juridiques et business](docs/AXIA-JURIDIQUE-BUSINESS.md)
- [Standards d'ingénierie](docs/ENGINEERING-STANDARDS.md)
- [Matrice des langages](docs/POLYGLOT-LANGUAGES.md)
- [Navigation et paramètres](docs/NAVIGATION-SETTINGS.md)
- [Index de classement du travail GitHub](docs/INDEX-TRAVAIL-GITHUB.md)

## Démarrage local

### Catalogue statique
Aucune dépendance d'exécution n'est nécessaire pour le premier prototype. Ouvrir `index.html` dans un navigateur. Les contrôles racine se lancent avec Node.js 20+ :

```bash
npm test
npm run check
npm run check:backend
npm run check:platforms
```

Les deux dernières commandes valident le registre canonique des 20 plateformes et leurs spécifications métier ; elles ne valident pas un déploiement ni des APIs de production.

### Backend et services locaux
Prérequis selon les composants : Docker, Docker Compose, Python 3.12 et Node.js 20+.

1. Copier `.env.example` vers `.env`.
2. Remplacer les valeurs locales de démonstration ; ne jamais utiliser de secrets de production dans cet environnement.
3. Lancer `docker compose up --build`.
4. Consulter l'API sur `http://localhost:8000` et sa documentation OpenAPI sur `/docs`.

Pour le backend, suivre les commandes et dépendances de `backend/README.md`. Ne pas lancer les services financiers réels sur la base de cette configuration locale.

## Génération de l'architecture

Selon le générateur ciblé :

```bash
python3 scripts/build_architecture.py
python3 scripts/create_arborescence.py
python3 scripts/build_platform_docs.py
```

Vérifier le résultat dans un arbre de travail propre avant de committer une génération.

L'arborescence officielle complète est conservée dans `architecture/` et dans `AXIA_IMPERIUM_KIMIA_GLOBAL/`, des systèmes `00_QG_DIGITAL` à `55_INNOVATION_LAB`. Les identifiants 00–55 ne remplacent pas le registre MP01–MP20.

## Identité visuelle, bibliothèque et sécurité

- [Identité visuelle 3D des 20 mégapôles](docs/3D-VISUAL-IDENTITY.md).
- `src/visual-identity.js` définit un univers visuel par domaine.
- Les aperçus CSS interactifs ne constituent pas les scènes WebGL/3D finales.
- Les objets 3D restent des zones d'attraction facultatives, après le contenu métier.
- Les animations doivent respecter les préférences de réduction du mouvement et l'usage mobile.
- La bibliothèque AXIA de certains prototypes conserve les ressources dans IndexedDB sur l'appareil courant, sans synchronisation distante.
- `src/security/crypto.js` décrit le chiffrement serveur AES-256-GCM, avec clé injectée par secret manager.
- Voir `docs/AXIA-TOOLS-SECURITY.md` pour les limites et exigences avant production.

## Pilotage de la finalisation de l'entreprise

- [Gates de finalisation AXIA : gouvernance, offre, produit, sécurité et exploitation](docs/status/AXIA-COMPANY-COMPLETION-GATES.md).

## Sécurité et règles de livraison

- Ne pas inventer de chemins API : importer et vérifier les sources originales avant de générer les contrats.
- Ne jamais présenter une transaction simulée comme réelle.
- Ne jamais placer de secrets dans le frontend, Git ou la documentation.
- Les sauvegardes chiffrées et données vivantes restent hors du dépôt.
- Les paiements, transferts et mouvements financiers réels restent désactivés tant que les prestataires, contrôles, tests, conformité et validations ne sont pas achevés.
- Authentification, autorisations, isolation multi-organisation, supervision et conformité doivent être auditées avant exposition publique.
- Un fichier versionné n'est pas une preuve d'exécution. Déclarer un composant opérationnel uniquement après tests observés et intégration vérifiée.
- Aucun changement n'est fusionné dans `main` sans revue et validation humaine.

Le projet peut héberger des interfaces statiques, mais un déploiement réel nécessite les accès, la configuration, les validations et l'approbation du propriétaire.
