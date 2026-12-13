# Registre des systèmes et raccordements AXIA — KIMIA 1 à 4

- Version : 3.0
- Statut : architecture et contrats logiques documentés ; fournisseurs et services de production non activés.

## 1. Organisation

Les quatre plateformes d'accès sont KIMIA 1 (économie et échanges), KIMIA 2 (personnes, santé et connaissance), KIMIA 3 (technologie et monde physique) et KIMIA 4 (communication et institutions). Elles regroupent les vingt mégapôles d'origine. Les domaines, données, propriétaires et règles restent séparés.

## 2. AXIA Finance — système central de paiement

**AXIA Finance est le seul système de référence pour les paiements et règlements de l'écosystème.** Les modules métier créent une commande, facture, réservation ou inscription, puis appellent AXIA Finance. Celui-ci orchestre les moyens autorisés, vérifie les notifications serveur, comptabilise les opérations, remboursements, commissions et reversements.

Contrats logiques à implémenter :
- `CreatePaymentIntent` : créer une demande de paiement liée à une référence métier.
- `GetPaymentStatus` : lire l'état confirmé côté serveur.
- `CancelPaymentIntent` : annuler une intention encore annulable.
- `CreateRefund` : demander un remboursement total ou partiel.
- `ListPaymentMethods` : lister les moyens disponibles pour pays, devise, montant et profil.
- `PaymentWebhook` : recevoir et vérifier les notifications fournisseurs.

Ces noms décrivent des contrats attendus, pas des routes déjà opérationnelles.

## 3. Matrice des plateformes et dépendances

| Plateforme | Domaines | Modules dominants | Dépendances |
|---|---|---|---|
| KIMIA 1 | Finance, assurance, commerce, loisirs | Banque, assurance, paiement, marketplace, POS, stocks, commandes, hôtels, restauration, tourisme, sport, livraison, CRM | AXIA Finance, ID, Gateway, Documents, Notify, Audit |
| KIMIA 2 | Santé, science, éducation, social, exploration | Hôpitaux, médecine, pharmacie, universités, formation, recherche, services sociaux, exploration | ID, consentements, Documents, Search, AI Studio, Finance pour frais autorisés |
| KIMIA 3 | Territoire, tech, intelligence, industrie, énergie, planète, mobilité | Cloud, cyber, data, IA, BTP, usines, énergie, agriculture, eau, transports, logistique, IoT | Gateway, Data, AI Studio, sécurité IT/OT, cartographie, IoT/edge, Finance |
| KIMIA 4 | Connect, défense, média, État | Télécoms, messagerie, médias, Film Factory, défense, administration, justice, diplomatie | ID renforcée, CMS, Documents, signature, audit, infrastructure dédiée, Finance si autorisé |

## 4. Flux de paiement sécurisé

1. Le module métier crée une référence unique et calcule le montant à payer.
2. Il appelle AXIA Finance avec référence, montant en unité mineure entière, devise, pays et motif.
3. AXIA Finance vérifie les limites, l'éligibilité et les moyens disponibles.
4. Un fournisseur autorisé traite l'opération.
5. AXIA Finance vérifie la notification serveur ou interroge le fournisseur.
6. AXIA Finance publie un statut confirmé et la référence de transaction.
7. Le module métier confirme alors la commande ou la réservation.
8. Les remboursements et reversements sont exécutés et comptabilisés par AXIA Finance.

Aucune confirmation n'est fondée uniquement sur une redirection navigateur.

## 5. Moyens de paiement candidats

| Moyen | Exemples | Condition préalable |
|---|---|---|
| Mobile Money | MTN MoMo, Airtel Money, Moov Money, Orange Money, M-Pesa, Wave | Contrat, disponibilité pays, sandbox et validation |
| Carte | Visa, Mastercard via acquéreur | Contrat acquéreur, conformité et tokenisation |
| Virement | Banques locales et interbancaires | Partenaire bancaire et rapprochement |
| Portefeuille AXIA | Solde et transferts internes | Ledger, statut réglementaire et autorisations |
| Espèces via agent | Réseau de points agréés | Contrat agent, preuve de collecte et rapprochement |

Cette liste est un inventaire de candidats, pas une liste de connexions actives.

## 6. Services transversaux

| Service | Responsabilité | Contrôle requis |
|---|---|---|
| AXIA ID | Identité, authentification, rôles, consentements | MFA et autorisation côté serveur |
| AXIA Gateway | Routage API, quotas, versionnement | Contrats et politiques d'accès |
| AXIA Data | Catalogue, schémas, qualité | Propriétaires, classification et rétention |
| AXIA AI Studio | Agents, modèles et évaluations | Permissions minimales, garde-fous et supervision |
| AXIA Search | Recherche transverse | Filtrage des résultats par droits |
| AXIA Notify | SMS, email, push, in-app | Fournisseurs et consentements |
| AXIA Documents | Contrats, factures, signatures | Chiffrement et règles de conservation |
| AXIA Audit & Security | Journaux, détection et incidents | Intégrité et réponse aux incidents |

## 7. Statuts de raccordement

- **Documenté** : dépendance prévue dans le catalogue.
- **Prototype UI** : interface de démonstration présente.
- **Connecté en test** : sandbox raccordée, tests incomplets.
- **Actif en production** : contrats, secrets, contrôles, tests, supervision et autorisations validés.

État actuel : registre et navigation documentés ; aucun fournisseur de paiement connecté ; aucune opération financière réelle activée.

## 8. Exigences de sécurité

- Secrets exclusivement côté serveur.
- Webhooks signés, vérifiés et protégés contre le rejeu.
- Idempotence pour paiements, captures et remboursements.
- Montants en unités mineures entières et devise ISO 4217.
- Aucun statut payé basé sur une redirection navigateur.
- Rapprochement des paiements, frais, commissions et reversements.
- Séparation des rôles clients, vendeurs, opérateurs, finance, support et administrateurs.
- Journalisation des changements d'état et remboursements.
- Données carte brutes exclues des applications métier.
- Tests de contrat, intégration, sécurité, charge et bout en bout avant activation.

## 9. Éléments sources à importer

- Catalogue détaillé des 138 sous-plateformes avec propriétaires et descriptions.
- Routes API originales, schémas de données et événements.
- Applications existantes à maintenir, fusionner ou retirer.
- Fournisseurs réellement contractés, environnements sandbox et secrets gérés.
- Matrice pays, devises, licences, plafonds et autorisations.
