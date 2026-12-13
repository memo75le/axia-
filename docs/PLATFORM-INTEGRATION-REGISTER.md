# Registre des raccordements AXIA

- Version : 1.0
- Date : 2026-12-13
- Statut général : architecture et interfaces de catalogue intégrées ; raccordements de production non activés.

## États normalisés

| État | Signification |
|---|---|
| Documenté | Le service ou la dépendance apparaît dans les sources ou dans le registre d'architecture. |
| Prototype UI | Une page ou navigation de démonstration existe dans le dépôt. |
| Contrat à importer | Le contrat API original, son propriétaire ou sa version manque. |
| Test d'intégration à faire | Contrat et environnement de test disponibles, mais liaison non certifiée. |
| Actif en production | Contrat, secrets, contrôles, tests, supervision et autorisation validés. |

Aucun raccordement ne peut être marqué « actif en production » sur la seule base d'une carte ou d'un lien dans l'interface.

## Registre transversal

| Service logique | Consommateurs | État actuel | Condition de raccordement |
|---|---|---|---|
| AXIA ID | Toutes les suites | Documenté / prototype d'architecture | Fournir le service d'identité, les protocoles, les rôles, MFA, clés et environnements |
| AXIA Gateway | Toutes les suites | Documenté / contrat à importer | Importer les routes et spécifications originales, vérifier auth, versionnement et quotas |
| AXIA Data | Toutes les suites | Documenté | Définir propriétaires, schémas, classification, rétention et contrats |
| AXIA AI Studio | Toutes les suites | Documenté | Importer le registre des agents, permissions, évaluations, supervision et limites |
| AXIA Search | Toutes les suites | Documenté | Brancher l'indexation et appliquer les autorisations au niveau des résultats |
| AXIA Notify | Toutes les suites | Documenté | Configurer fournisseurs, consentements, modèles, quotas et suivi de livraison |
| AXIA Documents | Toutes les suites | Documenté | Définir stockage, signature, conservation, chiffrement et accès |
| AXIA Audit & Security | Toutes les suites | Documenté | Définir collecte, intégrité des journaux, alertes, réponse et rétention |

## Registre par suite

| Suite | Domaines | Connexions métier attendues | État |
|---|---|---|---|
| Finance & Protection | MP01, MP02 | Identité, KYC/AML, ledger, transactions, contrats, notifications, audit | Catalogue UI ; APIs à importer |
| Santé | MP03 | Identité, consentement, dossiers, rendez-vous, documents sécurisés | Domaine cartographié ; intégration santé non activée |
| Savoirs & Recherche | MP04, MP05, MP20 | Identité, catalogue, recherche, IA Studio, documents | Domaine cartographié ; contrats à importer |
| Tech & Intelligence | MP07, MP08 | Gateway, Data, AI Studio, observabilité, registre agents | Socle cartographié ; services réels à raccorder |
| Connect & Social | MP09, MP18 | Identité, messagerie, notifications, annuaire | Domaine cartographié ; services à raccorder |
| Territoire | MP06 | Cartographie, documents, projets, commerce B2B | Domaine cartographié ; contrats à importer |
| Industrie & Énergie | MP10, MP11 | IoT/edge, maintenance, supply chain, données OT, cybersécurité | Domaine cartographié ; environnements OT non connectés |
| Défense & Souveraineté | MP12 | Identité renforcée, habilitations, journaux protégés, infrastructure dédiée | Domaine isolé ; aucun raccordement public |
| Planète & Ressources | MP13 | Cartographie, géodonnées, capteurs, logistique, analytique | Domaine cartographié ; contrats à importer |
| Mobilité & Logistique | MP14 | Cartographie, notifications, IoT, logistique, paiement autorisé | Domaine cartographié ; contrats à importer |
| Média & Création | MP15 | CMS, stockage média, recherche, distribution, transparence | Film Factory à traiter comme module ; services à importer |
| Commerce & Services | MP16 | Catalogue, commandes, paiement via Finance, livraison, CRM | Vitrine existante ; catalogue réel et API à importer |
| État & Gouvernance | MP17 | Identité institutionnelle, documents, signature, audit, interopérabilité | Domaine isolé ; aucun service public connecté |
| Loisirs & Sport | MP19 | Réservation, commerce, mobilité, média, paiement via Finance | Domaine cartographié ; contrats à importer |

## Finance : séquence de raccordement

1. Importer le catalogue Finance officiel complet et identifier le propriétaire de chaque sous-plateforme.
2. Importer l'archive API historique et vérifier chaque chemin ; ne pas générer de routes supposées.
3. Identifier les fournisseurs réellement contractés : banque, cartes, Mobile Money, marché et crypto.
4. Définir les environnements sandbox et les secrets côté serveur.
5. Implémenter les contrats de lecture avant les opérations d'écriture.
6. Ajouter tests de contrat, idempotence, réconciliation, audit, sécurité et tests de bout en bout.
7. Activer progressivement par pays, partenaire, produit et autorisation réglementaire.

Les éléments historiques (MTN MoMo, Wave, Orange Money, Moov Money, Airtel Money, M-Pesa, Visa, Mastercard, Bitcoin, Ethereum, USDT) sont des candidats d'inventaire, pas des intégrations disponibles ou autorisées.

## Données sources encore nécessaires

- Catalogue détaillé des 138 sous-plateformes, avec identifiants et propriétaires.
- Archive API d'origine (dont l'archive historique mentionnée dans le projet).
- Schémas de données et contrats événementiels.
- Liste des environnements, fournisseurs, contrats et clés de test.
- Matrice pays / licences / autorisations et règles de conservation.
- Liste des applications existantes à maintenir, fusionner ou retirer.

## Critères de sortie d'une intégration

- Contrat API versionné et propriétaire désigné.
- Authentification et autorisation côté serveur.
- Gestion des erreurs, timeouts, reprises et idempotence.
- Journal d'audit et observabilité.
- Tests unitaires, contrat, intégration, sécurité et E2E.
- Documentation de déploiement et procédure de rollback.
- Validation du responsable métier et, si nécessaire, conformité/réglementation.
