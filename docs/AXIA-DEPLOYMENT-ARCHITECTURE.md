# AXIA — Architecture de déploiement et prochaine étape

## Identité officielle

- **Dénomination juridique du groupe :** AXIA Imperium Kimia Global.
- **Marque principale et identité publique :** AXIA.
- **Plateformes publiques :** AXIA Finance, AXIA Assurance, AXIA Santé, AXIA Science, AXIA Éducation, AXIA Territoire, AXIA Tech, AXIA Intelligence, AXIA Connect, AXIA Industrie, AXIA Énergie, AXIA Défense, AXIA Planète, AXIA Mobilité, AXIA Média, AXIA Commerce, AXIA État, AXIA Social, AXIA Loisirs et AXIA Exploration.
- **Règle de marque :** KIMIA fait partie de la dénomination juridique complète ; ce n'est pas une marque concurrente, une plateforme ni un pôle public autonome. Les interfaces, produits et communications utilisent AXIA.
- **Structure juridique et produits :** les 12 entités commerciales restent distinctes des 20 plateformes AXIA. Une plateforme n'est pas automatiquement une société, et une société ne doit pas être présentée comme une plateforme.
- **Organisation interne :** les quatre regroupements de plateformes sont des pôles internes neutres (Pôle A à Pôle D), pas des marques destinées au public.

## Décision de départ

Le projet Railway `AXIA-IMPERIUM-KIMIA` est créé dans l'espace personnel, avec un environnement `development` privé. Aucun service, domaine public, base de données, secret ou déploiement n'a été créé.

Le dépôt de référence reste `memo75le/axia-`, branche `axia/global-preparation-v1`. La PR #2 est encore ouverte en brouillon. Ne pas relier le dépôt à un service Railway de production avant revue et validation de la PR.

## Cible fonctionnelle

- **AXIA Groupe** : site institutionnel public.
- **AXIA Hub** : portail public de découverte et d'orientation.
- **Applications privées** : console AXIA, espaces des entités et outils internes, accessibles après authentification et contrôle des rôles.
- **API AXIA** : contrats documentés, validation des entrées, journalisation et limites d'accès.
- **Agents AXIA** : services backend isolés, outils explicitement autorisés, journaux d'exécution et validation humaine pour les actions sensibles.
- **AXIA Finance** : registre financier central de référence. Les autres modules soumettent des demandes de paiement ; ils ne tiennent pas de registres concurrents.

## Topologie technique proposée

1. **Web public** — service statique indépendant, sans secret ni accès direct à la base.
2. **Applications privées** — interfaces web séparées logiquement du site public ; toutes les données sensibles passent par l'API.
3. **API / backend** — service serveur central pour l'identité, les autorisations, les entités, les documents et les opérations métier.
4. **Base de données** — PostgreSQL avec migrations versionnées, sauvegardes et politiques d'accès minimales.
5. **Agents IA** — workers isolés par capacités, sans accès général à la base ni aux secrets de paiement.
6. **Fichiers** — stockage objet privé, liens temporaires et contrôle des types/taille des fichiers.

Cette topologie est une cible. Elle n'affirme pas que ces services existent ou sont actifs.

## Environnements

- **development** : développement et essais, données fictives uniquement.
- **staging** : validation proche de la production, après mise en place des contrôles.
- **production** : uniquement après revue, tests, sauvegardes, sécurité et autorisation explicite.

Aucun déploiement automatique de PR n'est activé pour l'instant.

## Sécurité minimale avant toute ouverture

- Authentification serveur et contrôle d'accès par rôle et par entité.
- Secrets conservés uniquement dans le gestionnaire de secrets de l'hébergeur.
- Aucune clé privée, clé API ou chaîne de connexion dans le frontend ou le dépôt.
- HTTPS, validation des entrées, limitation de débit et journalisation sans données sensibles.
- Sauvegardes et procédure de restauration testée.
- Agents IA limités à des outils déclarés ; approbation humaine pour actions financières, administratives ou irréversibles.
- Tests d'autorisation inter-entités afin qu'un utilisateur ne lise jamais les données d'une autre entité sans permission.

## Paiements — préparation uniquement

Aucun prestataire, compte marchand, webhook, clé ou transaction réelle n'est activé. Avant intégration, définir les pays desservis, devises, frais, conformité, rapprochement et procédures de remboursement. AXIA Finance restera le registre central. Les tests utiliseront exclusivement un mode sandbox lorsque le prestataire aura été choisi et validé.

## Ordre d'exécution proposé

1. Stabiliser et faire relire la PR #2 ; exécuter `npm run check` et `npm test` dans CI.
2. Confirmer le fournisseur de base de données et d'identité. Option de départ : PostgreSQL sur Railway avec un backend d'authentification éprouvé ; Supabase reste une alternative si le compte est connecté et validé.
3. Définir les contrats API, le modèle d'identité, les rôles et les frontières entre les douze entités.
4. Construire le premier backend et ses tests, sans paiement réel.
5. Déployer un environnement de développement non public, puis staging.
6. Déployer le site institutionnel public séparément, après validation.
7. Ajouter les agents IA avec permissions minimales, observabilité et approbations.
8. Préparer les paiements en sandbox uniquement, après décision explicite.

## État actuel

- Projet Railway : créé sous le nom technique `AXIA-IMPERIUM-KIMIA`, cohérent avec la dénomination juridique complète.
- Environnement Railway : `development`, privé et vide.
- Services et bases de données : aucun.
- Domaines publics : aucun.
- Paiements : désactivés.
- Agents IA connectés à des outils réels : aucun.
- Production : non déployée.
