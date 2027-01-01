# AXIA — Registre des oublis et dépendances de réalisation

**Date de contrôle :** 1 janvier 2027  
**Dépôt :** `memo75le/axia-`  
**Référence de conception :** Notion « AXIA — Registre technique global et traçabilité », architecture 00–55, 20 plateformes, 8 services transverses, 12 entités et registre des 54 agents.

Ce document est un registre de travail vérifiable. Une fiche, un dossier, un prototype ou un endpoint ne vaut pas preuve de service opérationnel.

## États utilisés

- **Présent et testé** : code dans la branche de référence et tests correspondants réussis.
- **Partiel** : une tranche existe, mais le parcours ou les dépendances ne sont pas terminés.
- **Spécifié / scaffold** : structure ou documentation seulement.
- **Bloqué externe** : nécessite fournisseur, contrat, licence, secret ou infrastructure.
- **Non vérifié** : preuve d'exécution ou de déploiement absente.

## Écarts identifiés

| Domaine | État constaté | Travail restant |
|---|---|---|
| AXIA ID — identité client | Partiel, PR #93 fusionnée | fournisseur OIDC réel, E2E, récupération, export, fermeture, gestion des sessions, vérification téléphone |
| Organisations et membres | Partiel | gestion complète des membres, retrait/révocation de rôle, journal complet, email d'invitation |
| Accès aux plateformes | Partiel | revue administrative globale, décision approuvée/refusée, entitlements vérifiables, interface d'administration |
| 20 plateformes | Scaffold / spécification | contrats API par plateforme, services métier, UI, tests, données, déploiements et statuts par preuve |
| AXIA Catalogue | Présent comme site de préparation | contenu final et disponibilité réelle par plateforme, pages de service cohérentes |
| AXIA Console | Partiel | parcours d'abonnement, usage, quotas, factures, clés API, support et gestion d'équipe réellement reliés |
| AXIA Console-Dev | Partiel | gouvernance des opérateurs, audit, déploiements, gestion des secrets, approbations et supervision |
| AXIA Lab / OS KIMIA | Partiel / prototypes | runtime durable, sandbox durcie, registre de composants, isolation, métriques et supervision |
| 54 agents | Registre et profils | exécution réelle par fournisseur, outils/scopes, tests, évaluations, coûts, supervision SANDRA |
| 56 systèmes 00–55 | Référentiel de conception | rattachement précis à services, dépôts, responsables, contrats, tests et preuves |
| 8 services transverses | Architecture définie | disponibilité et intégration effective de Gateway, Data, AI Studio, Search, Notify, Documents, Audit/Security |
| Paiement et finance | Prototypes/sandbox | ledger transactionnel, rapprochement, partenaires, KYC/AML, conformité et autorisations avant tout flux réel |
| Facturation et abonnements | Non complet | plans, essais, factures, taxes, relances, annulation, remboursements et rapprochement |
| Notifications | Non complet | fournisseurs email/SMS/push, préférences, modèles, consentements, retry et DLQ |
| Support | Non complet | tickets, SLA, escalade, réclamations, base de connaissances et historique client |
| Sécurité | Partiel | threat model par produit, pentest indépendant, rotation clés, RBAC complet, DLP, réponse incidents et sauvegardes |
| Données et confidentialité | Partiel | classification, consentements, rétention, export/suppression, registre de traitement et résidence |
| Infrastructure et DevOps | Préparation locale | environnements dev/staging/prod, IaC, secrets manager, backups, restore tests, alerting, SLO/DR |
| Qualité et performance | Tests ciblés | tests E2E, charge, chaos, accessibilité, compatibilité mobile et tests de régression |
| Applications mobiles | Prototypes / documentation | builds signés, intégration AXIA ID, distribution, mises à jour et tests appareils |
| Partenaires / intégrations | Registres seulement | contrats, accès sandbox, certification, webhooks signés, rapprochement et procédures d'incident |
| Gouvernance juridique | Documentation à vérifier | existence légale, statuts, contrats, propriété intellectuelle, fiscalité, licences et responsabilités |
| Exploitation commerciale | Incomplète | CRM, acquisition, onboarding entreprise, offres, support, analytics, reporting et procédures internes |

## Lots à livrer dans l'ordre

1. **Accès et gouvernance** : identité partagée, demandes, approbations, entitlements, rôles, audit.
2. **Cycle de vie client** : email/SMS, récupération, sessions, export/fermeture, consentements.
3. **Console client** : plans, abonnements, usage, factures, clés, quotas, support.
4. **Console-Dev** : gouvernance interne, registres, approbations, secrets, déploiements et incidents.
5. **Services transverses** : Gateway, Data, Notify, Search, Documents, Audit/Security, AI Studio.
6. **Plateformes métier** : contrats, services, applications et tests par MP01–MP20.
7. **KIMIA / SANDRA / agents** : runtime, connecteurs, évaluations, budgets et supervision.
8. **Production** : fournisseurs, infrastructure, sécurité indépendante, conformité, sauvegardes, reprise et validation humaine.

## Règles non négociables

- Pas de paiement, transfert, trading, crédit, assurance, acte médical ou décision publique réelle par un prototype.
- Aucun statut « opérationnel » sans preuve d'intégration, tests, observabilité et validation.
- Aucun secret dans Git ou Notion.
- Aucun merge vers `main`, déploiement payant ou changement de permissions sans autorisation explicite.
- Les plateformes peuvent partager AXIA ID et les services transverses, mais gardent leur propre domaine, données, politiques et contrats.
- Les rôles de propriétaires d'organisation client ne donnent jamais automatiquement des privilèges d'administration globale AXIA.

## Première tranche ajoutée dans cette branche

Le service d'administration des demandes d'accès aux plateformes utilise une table séparée `axia.platform_admins`. Les administrateurs AXIA doivent être provisionnés explicitement par un opérateur de base de données de confiance. Les propriétaires et administrateurs clients ne peuvent ni lister ni approuver les demandes globales.

L'approbation active un entitlement pour l'organisation et la plateforme ; elle ne rend pas une plateforme planifiée opérationnelle et n'active aucun paiement.

### Provisionnement contrôlé d'un administrateur AXIA

La migration ne crée aucun administrateur par défaut. Après validation de l'identité du personnel AXIA, un opérateur de base de données autorisé peut enregistrer son UUID d'identité (jamais un UUID fourni librement par un client) :

```sql
INSERT INTO axia.platform_admins (user_identity_id, granted_by, note)
VALUES ('<UUID_IDENTITE_AXIA_VERIFIEE>', '<UUID_IDENTITE_AUTORISATEUR>', 'Provisionnement initial validé')
ON CONFLICT (user_identity_id)
DO UPDATE SET revoked_at = NULL, granted_by = EXCLUDED.granted_by,
              granted_at = NOW(), note = EXCLUDED.note;
```

Pour révoquer : renseigner `revoked_at = NOW()` sur l'entrée concernée. Cette opération reste réservée à l'opérateur DB ; aucun endpoint public ne peut s'accorder le rôle.

