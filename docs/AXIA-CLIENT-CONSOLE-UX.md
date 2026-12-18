# AXIA — UX blueprint des consoles clients

**Statut :** fondation UX / spécification, pas une interface livrée ni un service actif.  
**Branche :** `axia/client-console-ux-foundation-v1`

## 1. Décision de produit

La console actuelle `apps/axia-console` est principalement un espace de préparation par entité. Elle ne doit pas devenir un écran unique qui mélange les besoins des clients particuliers, des développeurs API et des équipes d'entreprise.

AXIA doit présenter trois espaces clients distincts, avec une identité et une couche d'accès communes :

1. **AXIA Particulier** — gérer son compte, ses services, ses opérations et sa sécurité.
2. **AXIA Développeur** — créer des applications, intégrer les API, tester, observer et gérer les accès techniques.
3. **AXIA Entreprise & Partenaires** — gérer une organisation, ses membres, rôles, intégrations, opérations et documents.

**AXIA Pilotage** reste un espace interne séparé, réservé aux collaborateurs autorisés. Il ne doit pas être présenté comme le portail client.

## 2. Références observées et enseignements

Les références ci-dessous servent à identifier des conventions UX, pas à copier leur marque ou à prétendre qu'AXIA possède leurs capacités.

- **Twilio Console** : navigation organisée par produits, espace de travail transversal, outils rapides, configuration, insights et journaux regroupés. Les journaux doivent aider à diagnostiquer un incident sans chercher dans plusieurs menus.  
  Références : https://www.twilio.com/docs/usage/new-twilio-console et https://www.twilio.com/docs/usage/workbench
- **PayPal Developer** : séparation Sandbox / Live, applications, identifiants, comptes de test, événements webhook et checklist de mise en service. Les identifiants Sandbox ne doivent pas être confondus avec ceux de production.  
  Références : https://developer.paypal.com/platforms/create-account et https://developer.paypal.com/api/rest/production/
- **Revolut** : accueil centré sur les comptes et les actions fréquentes, analyses de dépenses et revenus avec périodes configurables.  
  Références : https://help.revolut.com/en-FR/help/accounts/budget-and-analytics/how-can-i-see-my-spending-and-income-analytics/ et https://help.revolut.com/en-LU/help/accounts/budget-and-analytics/what-is-the-analytics-dashboard/
- **Wise** : historique filtrable, relevés et exports utiles pour le contrôle personnel.  
  Référence : https://wise.com/help/articles/2489458/how-do-i-download-my-transaction-history
- **Monzo** : écran d'accueil donnant accès aux comptes, à l'activité récente, aux actions de carte et aux espaces d'épargne.  
  Référence : https://monzo.com/ie/help/using-monzo/help-home-screen

## 3. Navigation proposée

### 3.1 AXIA Particulier

Navigation principale :
- Accueil
- Comptes et portefeuilles
- Activité / Historique
- Envoyer et recevoir
- Cartes
- Épargne et objectifs
- Budget et analyses
- Documents et relevés
- Notifications
- Profil, appareils et sécurité
- Aide et réclamations

Accueil :
- résumé des comptes et devises réellement disponibles ;
- dernières opérations et leur statut ;
- raccourcis vers les actions autorisées ;
- dépenses / revenus sur une période choisie ;
- alertes de sécurité et demandes à traiter.

Principes :
- ne jamais afficher un solde fictif comme réel ;
- distinguer clairement opération en attente, confirmée, rejetée et annulée ;
- demander une confirmation explicite avant une opération irréversible ;
- masquer les données sensibles par défaut et exiger une réauthentification pour les révéler ;
- ne montrer que les produits effectivement ouverts et autorisés pour le compte.

### 3.2 AXIA Développeur

Navigation principale :
- Vue d'ensemble
- Projets / Applications
- API et documentation
- Identifiants et permissions
- Explorateur de requêtes
- Journaux et erreurs
- Webhooks
- Usage et quotas
- Facturation
- Membres et rôles
- Paramètres et assistance

Accueil :
- environnement sélectionné, avec badge visuel distinct Sandbox ou Production ;
- applications et état des intégrations ;
- volume de requêtes, taux d'erreur et latence, uniquement depuis des métriques serveur ;
- dernières erreurs et événements webhook ;
- liens vers documentation et guides de démarrage.

Parcours d'intégration :
1. créer un projet ;
2. choisir les API et permissions demandées ;
3. obtenir des identifiants de test ;
4. tester les requêtes avec des données fictives ;
5. consulter les journaux et corriger les erreurs ;
6. demander l'accès Production, soumis à revue et autorisation ;
7. activer Production côté serveur après validation.

Sécurité :
- secrets privés générés et conservés côté serveur ;
- secret affiché une seule fois à la création si le modèle d'identifiants le permet ;
- clés limitées par portée, projet et environnement ;
- rotation et révocation traçables ;
- aucun secret dans le navigateur, le stockage local, les journaux ou les captures ;
- quotas et limitation de débit appliqués côté serveur ;
- événements webhook signés et vérifiés côté serveur.

### 3.3 AXIA Entreprise & Partenaires

Navigation principale :
- Vue d'ensemble
- Organisation
- Membres et rôles
- Services souscrits
- Applications et intégrations
- Activité et rapports
- Factures et documents
- Conformité et vérifications
- Sécurité
- Assistance

L'administrateur d'organisation gère les membres dans les limites de ses droits. Les rôles doivent être attribués côté serveur et limités à l'organisation, au projet et à la ressource nécessaires.

## 4. Système visuel

- Identité AXIA : bleu nuit / noir profond, or réservé aux accents et actions importantes, surfaces lisibles et contrastes élevés.
- Interface de travail dense mais respirante, navigation latérale sur ordinateur, navigation compacte sur mobile.
- Cartes KPI sobres ; graphiques uniquement quand les données sont réellement disponibles.
- Tables avec recherche, filtres, tri, pagination et états vides explicites.
- Badges d'état cohérents : brouillon, en attente, actif, suspendu, échoué.
- Chaque écran doit avoir un titre, une description, un état de chargement, un état vide et un état d'erreur.
- Langue initiale : français ; prévoir l'internationalisation sans mélanger les libellés.
- Cibles tactiles d'au moins 44 px, navigation clavier et contrastes accessibles.

## 5. Architecture d'accès et de données

Les trois portails utilisent une identité commune, mais des profils d'accès séparés. Les permissions ne sont jamais déterminées uniquement par le frontend.

| Espace | Profil de référence | Périmètre |
|---|---|---|
| Particulier | Titulaire / utilisateur | Ses propres comptes et données |
| Développeur | Propriétaire de projet / développeur / lecteur | Projets et applications autorisés |
| Entreprise | Administrateur d'organisation / opérateur / lecteur | Organisation et ressources attribuées |
| Pilotage | Collaborateur AXIA selon habilitation | Opérations internes et audit |

Contrats API, routes, fournisseurs, tarifs, limites et statuts d'agrément doivent provenir de sources validées. Ils ne sont pas inventés dans cette spécification.

## 6. Limites de la première version

**[ALERTE]** Les portails décrits ne disposent pas encore, dans ce lot, d'une authentification client complète, d'une base de données financière connectée, d'un service de paiement en production, de métriques API réelles ou d'un système de facturation validé.

La première livraison UI devra donc être explicitement marquée **Prototype — données de démonstration**. Les actions financières, cartes, clés de production, webhooks réels et invitations envoyées restent désactivés tant que les services serveur et les validations nécessaires ne sont pas raccordés.

Ne pas créer de fausses routes API, de faux soldes, de faux coûts, de faux agréments ni de faux statuts d'intégration.

## 7. Découpage de réalisation

1. **Fondation UX** — valider les espaces, la navigation, les états et les limites (ce document).
2. **Prototype Particulier** — accueil, comptes de démonstration explicitement étiquetés, historique fictif, budget et sécurité non connectée.
3. **Prototype Développeur** — projets, documentation, Sandbox, requêtes de démonstration, journaux fictifs explicitement signalés.
4. **Prototype Entreprise** — organisation, membres, rôles de démonstration et documents.
5. **Intégration serveur** — contrats approuvés, authentification, autorisation, audit, métriques et connecteurs.
6. **Revue sécurité et conformité** — tests, validation humaine et déploiement progressif.

## 8. Critères d'acceptation UX

- Un particulier ne voit pas les outils développeur dans sa navigation par défaut.
- Un développeur distingue Sandbox et Production sur chaque écran technique pertinent.
- Un membre d'entreprise ne peut pas administrer une ressource hors de son périmètre.
- Les chiffres fictifs sont toujours identifiés comme données de démonstration.
- Aucun secret privé n'est rendu au client web.
- Les opérations non intégrées sont désactivées et expliquées.
- Les trois espaces sont utilisables sur mobile et ordinateur.
- AXIA Pilotage reste distinct des portails clients.
