# Registre des systèmes et raccordements AXIA

- Version : 2.0
- Statut : contrats logiques documentés ; fournisseurs et services de production non activés.

## 1. Architecture des systèmes

AXIA fonctionne selon quatre couches :

1. **Suites métier** : 10 plateformes visibles regroupant les 20 mégapôles.
2. **Modules métier** : vente, stock, réservation, transport, dossiers, production, etc.
3. **Services transversaux** : identité, API Gateway, recherche, documents, notifications, données, IA, sécurité.
4. **Systèmes de référence** : AXIA Finance pour les paiements et écritures financières ; systèmes métier propriétaires pour leurs données et opérations.

Le regroupement des interfaces ne fusionne pas les données sensibles, les responsabilités réglementaires ou les droits.

## 2. AXIA Finance — système central de paiement

**Règle non négociable : tous les modules de l'écosystème qui encaissent, débitent, remboursent ou règlent une transaction passent par AXIA Finance.**

Les plateformes consommatrices ne créent pas de passerelle, de portefeuille, de ledger ou de système de règlement parallèle.

### Flux standard

1. Le module métier crée une commande, facture, réservation, inscription ou demande de service.
2. Il transmet à AXIA Finance : identifiant de référence métier, montant en unité mineure entière, devise, pays, client, motif et URL de retour autorisée.
3. AXIA Finance vérifie l'éligibilité, les règles, les limites, le profil et les moyens disponibles.
4. AXIA Finance crée l'intention de paiement et choisit le connecteur autorisé.
5. Le fournisseur traite le paiement ; sa notification serveur est vérifiée par AXIA Finance.
6. AXIA Finance publie un état signé/fiable et une référence de transaction.
7. Le module métier confirme la commande ou la réservation uniquement après vérification serveur.
8. Les remboursements, commissions, frais, reversements et rapprochements sont exécutés et comptabilisés par AXIA Finance.

### Contrats API logiques à implémenter

| Contrat | Fonction |
|---|---|
| CreatePaymentIntent | Créer une demande de paiement liée à une référence métier |
| GetPaymentStatus | Lire l'état confirmé côté serveur |
| CancelPaymentIntent | Annuler une intention encore annulable |
| CreateRefund | Demander un remboursement total ou partiel |
| ListPaymentMethods | Retourner les moyens autorisés pour pays, devise, montant et profil |
| PaymentWebhook | Recevoir et vérifier les notifications fournisseurs |

Ces noms définissent les contrats attendus ; ils ne prétendent pas que les routes API existent déjà dans le dépôt.

### Moyens de paiement à connecter

| Moyen | Exemples de connecteurs candidats | Condition |
|---|---|---|
| Mobile Money | MTN MoMo, Airtel Money, Moov Money, Orange Money, M-Pesa, Wave | Contrat, disponibilité pays, sandbox et validation fournisseur |
| Carte | Visa, Mastercard via acquéreur | Contrat acquéreur, conformité et tokenisation |
| Virement | Banques locales et interbancaires | Partenaire bancaire, rapprochement et notifications |
| Portefeuille AXIA | Solde et transferts internes | Ledger, statut réglementaire et autorisations |
| Espèces via agent | Réseau de points agréés | Contrat agent, preuve de collecte et rapprochement |

La liste est un inventaire de candidats, pas une liste de connexions actives. Les moyens affichés à un client doivent être filtrés par pays, devise, montant, statut du fournisseur et règles applicables.

## 3. Modules commerciaux et dépendances

| Module commercial | Fonction métier | Système AXIA Finance appelé |
|---|---|---|
| Marketplace / e-commerce | Panier, commande, paiement | CreatePaymentIntent, GetPaymentStatus |
| Point de vente (POS) | Encaissement en magasin | CreatePaymentIntent, GetPaymentStatus |
| Catalogue et vendeurs | Prix, produits, commissions | ListPaymentMethods pour affichage conditionnel ; règlement via Finance |
| Stocks et approvisionnement | Achats et factures fournisseurs | Paiement fournisseur, rapprochement |
| Promotions et coupons | Réductions et règles commerciales | Montant final transmis à Finance |
| Facturation commerciale | Factures et échéances | CreatePaymentIntent, GetPaymentStatus |
| Retours et SAV | Retours et remboursements | CreateRefund |
| Commerce B2B / grossistes | Devis, commandes, règlements | Paiement, crédit autorisé, règlement |
| Restaurants | Commandes, livraison, additions | CreatePaymentIntent, CreateRefund |
| Hôtels / hébergements | Réservations, acomptes, cautions autorisées | Paiement et remboursement selon contrat |
| Tourisme / billetterie | Réservation, billet, annulation | Paiement et remboursement |
| Sport / loisirs | Abonnements et réservations | Paiement récurrent si autorisé, paiement ponctuel |
| Livraison | Frais de livraison et reversement | Paiement client et règlement partenaire |
| Commissions vendeurs | Calcul commercial et reversement | Finance calcule/valide et exécute le règlement |

## 4. Autres suites et systèmes raccordés

| Plateforme | Modules dominants | Dépendances transverses |
|---|---|---|
| Finance & Protection | Banque, paiements, marchés, crédit, investissement, assurance | AXIA ID, Gateway, Audit, conformité |
| Santé | Hôpitaux, médecine, pharmacie, imagerie, laboratoires, télémédecine | Identité, consentement, documents, Finance pour factures autorisées |
| Savoirs & Recherche | Écoles, universités, formation, recherche, exploration | Identité, contenus, recherche, IA, Finance pour frais |
| Tech & Intelligence | Cloud, cyber, data, IA, DevTools, ingénierie | Gateway, Data, observabilité, sécurité |
| Communication, Médias & Services | Télécoms, social, presse, streaming, culture, RH et services sociaux | Identité, messagerie, CMS, Finance pour abonnements |
| Territoire & Mobilité | Construction, immobilier, transport, logistique, flotte | Cartographie, IoT, documents, Finance pour billets/factures |
| Industrie & Ressources | Industrie, énergie, agriculture, environnement, eau, ressources | IoT/edge, OT security, supply chain, Finance pour achats |
| Défense & Souveraineté | Défense, aérospatial, renseignement, souveraineté | Infrastructure dédiée, identité renforcée, journaux protégés |
| Commerce, Distribution & Services | Retail, e-commerce, restauration, hôtels, tourisme, sport, services | Finance obligatoire pour paiements, remboursements et règlements |
| État & Gouvernance | Administration, élections, diplomatie, police, justice | Identité institutionnelle, documents, signature, audit ; paiement seulement si autorisé |

## 5. Services transversaux

| Service | Responsabilité | Raccordement requis |
|---|---|---|
| AXIA ID | Identité, authentification, rôles, consentements | OIDC/OAuth ou protocole retenu, MFA, rôles serveur |
| AXIA Gateway | Entrée API, quotas, routage | Contrats versionnés, auth, limites |
| AXIA Data | Catalogue, schémas, qualité et gouvernance | Propriétaires, classification, rétention |
| AXIA AI Studio | Agents, modèles, évaluations et garde-fous | Registre, permissions minimales, supervision |
| AXIA Search | Recherche transverse | Filtrage par droits au niveau des résultats |
| AXIA Notify | SMS, email, push, in-app | Fournisseurs, consentement, quotas |
| AXIA Documents | Contrats, factures, signatures et archivage | Chiffrement, accès, durée de conservation |
| AXIA Audit & Security | Journaux, détection et réponse | Intégrité, alertes, rétention, procédures |

## 6. Statuts de raccordement

- **Documenté** : dépendance prévue dans le catalogue.
- **Prototype UI** : interface de démonstration présente.
- **Contrat à importer** : spécification et propriétaire manquants.
- **Connecté en test** : sandbox raccordée, tests incomplets.
- **Actif en production** : contrats, secrets, contrôles, tests, supervision et autorisations validés.

État du dépôt : les contrats logiques et la visualisation de l'architecture sont documentés. Aucun fournisseur de paiement n'est connecté ; aucune opération financière réelle n'est activée.

## 7. Conditions de sécurité

- Secrets exclusivement côté serveur ; aucune clé dans le frontend.
- Webhooks signés, vérifiés et protégés contre le rejeu.
- Idempotence pour paiements, captures et remboursements.
- Montants en unités mineures entières et devise ISO 4217.
- Aucune confirmation de paiement basée uniquement sur une redirection navigateur.
- Réconciliation systématique entre AXIA Finance et les fournisseurs.
- Séparation des rôles commerçant, opérateur, finance, support et administrateur.
- Journaux d'audit des changements d'état et remboursements.
- Les données carte brutes ne transitent pas par les applications métier.
- Tests de contrat, intégration, sécurité, charge et bout en bout avant activation.

## 8. Éléments sources à importer

- Catalogue détaillé des 138 sous-plateformes et propriétaires.
- Archive originale des routes API et contrats.
- Schémas de données et événements.
- Fournisseurs réellement contractés, environnements sandbox et secrets gérés.
- Matrice pays, devises, licences, plafonds et autorisations.
- Liste des applications existantes à maintenir, fusionner ou retirer.
