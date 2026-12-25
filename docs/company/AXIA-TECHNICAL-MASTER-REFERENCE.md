# AXIA IMPERIUM KIMIA GLOBAL — DOSSIER TECHNIQUE MAÎTRE DE FINALISATION

**Version :** 1.0 — 25 décembre 2026  
**Dépôt :** `memo75le/axia-`  
**Branche de travail :** `agents/hierarchy-scaffold-v1`  
**Statut :** cible technique et plan de complétion ; ne certifie pas l'entreprise ou les services opérationnels.

> Une coquille, un README, un manifeste, un prototype ou un test isolé ne constitue pas une fonction livrée.

## 1. Architecture à préserver

- **56 systèmes historiques 00–55** : organisation et architecture fonctionnelle de l'entreprise.
- **20 plateformes MP01–MP20** : portefeuille de produits et domaines métiers.
- **12 entités commerciales** : espaces commerciaux ; cela ne prouve pas 12 sociétés immatriculées.
- **3 espaces principaux** : AXIA Catalogue, AXIA Console et AXIA Console-Dev.
- **AXIA Lab** : laboratoire de recherche, prototypage et validation rattaché à Console-Dev, pas un quatrième espace.
- **8 services transverses** : capacités mutualisées.
- **Pyramide d'agents N0–N5** : hiérarchie définie dans le fichier de référence du propriétaire.

Ne pas fusionner les identifiants 00–55 avec MP01–MP20, ni les 12 entités avec les plateformes.

## 2. Les trois espaces

### AXIA Catalogue
Vitrine publique : présentation de l'écosystème, des plateformes, des entités, des statuts, de la documentation publique et des contacts. Aucun secret ni accès administratif côté navigateur.

### AXIA Console
Portail client : organisations, accès, clés API, consommation, coûts, limites, facturation, documents, support et journaux accessibles au client. Les droits sont limités à l'organisation et aux ressources du client.

### AXIA Console-Dev
Espace privé de développement et d'administration : projets, systèmes, plateformes, applications, API, agents, environnements, tests, CI/CD, déploiements, journaux, sécurité, intégrations et gouvernance. AXIA Lab y est intégré.

## 3. Les 20 plateformes

| ID | Plateforme | Pôle |
|---|---|---|
| MP01 | AXIA Finance | A — économie |
| MP02 | AXIA Assurance | A — économie |
| MP03 | AXIA Santé | B — humain et savoir |
| MP04 | AXIA Science | B — humain et savoir |
| MP05 | AXIA Éducation | B — humain et savoir |
| MP06 | AXIA Territoire | C — territoire et industrie |
| MP07 | AXIA Tech | C — territoire et industrie |
| MP08 | AXIA Intelligence | C — territoire et industrie |
| MP09 | AXIA Connect | D — réseaux et souveraineté |
| MP10 | AXIA Industrie | C — territoire et industrie |
| MP11 | AXIA Énergie | C — territoire et industrie |
| MP12 | AXIA Défense | D — réseaux et souveraineté |
| MP13 | AXIA Planète | C — territoire et industrie |
| MP14 | AXIA Mobilité | C — territoire et industrie |
| MP15 | AXIA Média | D — réseaux et souveraineté |
| MP16 | AXIA Commerce | A — économie |
| MP17 | AXIA État | D — réseaux et souveraineté |
| MP18 | AXIA Social | B — humain et savoir |
| MP19 | AXIA Loisirs | A — économie |
| MP20 | AXIA Exploration | B — humain et savoir |

Chaque plateforme doit posséder périmètre métier, rôles, parcours, modèle de données, contrats API, événements, politiques de sécurité, tests et procédure d'exploitation. Les répertoires `api/`, `domain/`, `web/`, `tests/` sont une structure, pas une implémentation.

**Invariant financier :** MP01 AXIA Finance est l'autorité unique du grand livre, des paiements, transferts, remboursements et règlements du groupe. Aucune autre plateforme ne crée un wallet, un gateway ou un ledger concurrent. Les mouvements réels restent désactivés jusqu'aux validations des prestataires, contrats, conformité, tests et autorisations.

## 4. Les 12 entités commerciales

Identifiants de référence : `banques` AXIA Banques ; `imna` IMNA Services ; `solar` A-I Kimia Solar ; `ia` AXIA IA ; `asj` Africa Services Juridiques ; `invest` AXIA Investissements ; `dev` Africa Développement AXIA ; `adt` AXIA Dev Technologie ; `shop` AFRI-K Shop ; `agri` AXIA Agri-Tech ; `btp` AXIA Énergie et BTP ; `media` AXIA Média et Finance.

Pour chacune : confirmer la nature juridique ou commerciale, le propriétaire, la juridiction, le catalogue, les clients, les rôles, les parcours, les tarifs, les documents, le support et les intégrations. Ne pas présenter une marque comme une société immatriculée sans pièce officielle.

## 5. Les huit services transverses

1. **AXIA ID** — identité, authentification, sessions, organisations, RBAC et cycle de vie des accès.
2. **AXIA Gateway** — entrée API, routage, validation, quotas, rate limit, versionnement et politiques.
3. **AXIA Data** — gouvernance, accès, classification, isolation, traçabilité et qualité des données.
4. **AXIA AI Studio** — modèles, agents, prompts, routage, évaluations, garde-fous et coûts.
5. **AXIA Search** — indexation, recherche, pertinence et filtrage par droits.
6. **AXIA Notify** — email, SMS, push, in-app, webhooks et suivi de livraison.
7. **AXIA Documents** — fichiers, génération, versionnement, stockage et accès.
8. **AXIA Audit & Security** — journaux d'audit, événements sécurité, alertes, preuves et réponse aux incidents.

Les implémentations existantes sous `services/`, `backend/` et `security/` doivent être cartographiées vers ces contrats ; des noms différents ne justifient pas des doublons.

## 6. Pyramide des agents — chiffres exacts du propriétaire

| Niveau | Nombre | Régime |
|---|---:|---|
| N0 Orchestre IA | 1 | permanent |
| N1 IA principales | 27 | permanent |
| N2 Agents domaine | 27 | permanent |
| N3 Sous-agents métier | 540 | semi-permanent |
| N4 Sous-agents poste/emploi | 2 700 | à la demande |
| N5 emplacements compétences rares actifs | 135 | éphémères |
| **Total instancié** | **3 430** | |

Pool théorique maximum : 20 095. Les 15 000 compétences rares du pool ne sont pas 15 000 agents actifs simultanément. N4 doit porter ISCO-08 à 4 chiffres, ESCO occupation, O*NET SOC et ROME si francophone. N5 doit porter ESCO skill ID, provenance, date de validation et statut standard/rare/critique. Couverture des référentiels < 50 % : proposer N5 ; confiance < 0,70 : escalade humaine ; santé/droit/finance : validation experte obligatoire. Les profils GitHub restent `SCAFFOLD_ONLY` jusqu'à connexion à un runtime, modèle, outils, politiques, évaluations et observabilité.

## 7. Les 56 systèmes 00–55

Chaque système doit avoir un périmètre, un propriétaire, ses sous-systèmes, dépendances, contrats API/événements, modèle de données et migrations, contrôles d'accès, tests, preuves, indicateurs et documentation d'exploitation. Les fichiers historiques vides sont convertis en commentaires de coquille afin de conserver les chemins sans inventer de logique métier.

## 8. Socle technique et compatibilité

- **Backend existant :** Python/FastAPI, PostgreSQL, migrations, RBAC et registre plateformes. Préserver le code ; tout remplacement de stack doit être justifié par une décision d'architecture.
- **Web :** consolider les prototypes HTML/CSS/JavaScript dans Catalogue, Console et Console-Dev.
- **Mobile :** préserver React Native/Android historiques ; établir builds, tests et signatures avant publication.
- **SDK/CLI :** versions et exemples cohérents, contrats générés depuis OpenAPI si pertinent.
- **Infrastructure :** Docker/Compose en développement, environnements isolés, IaC, CI/CD, sauvegardes et monitoring.
- **Données :** PostgreSQL transactionnel ; cache justifié ; stockage objet pour fichiers ; index de recherche séparé.
- **IA :** passerelle serveur, modèles configurables, budgets, limites, timeouts, traces expurgées, évaluations et fallback. Aucune clé dans le navigateur, les fichiers ou les prompts.
- **Événements :** contrats versionnés, idempotence, retries bornés, dead-letter et reprise.

Les technologies historiques sont des références à évaluer, pas des versions automatiquement approuvées.

## 9. Sécurité, confidentialité et conformité

Authentification robuste, rotation de clés, sessions, RBAC, moindre privilège, isolation multi-organisation démontrée par tests, RLS si nécessaire, secrets gérés hors Git, chiffrement, classification des données, consentement, minimisation, conservation, suppression, threat model, SAST/DAST, tests d'intrusion et réponse aux incidents. Les exigences dépendent des pays, activités et données réelles. Ne pas revendiquer RGPD, PCI DSS, BCEAO, CENTIF, OHADA, ISO 27001 ou SOC 2 sans preuve applicable. Santé, droit, finance, défense et données sensibles imposent une validation humaine renforcée.

## 10. Parcours de bout en bout à réceptionner

1. Visiteur → Catalogue → fiche plateforme → demande de contact.
2. Client → organisation → Console → clé API → appel sandbox → usage/quota → facture de test.
3. Développeur → Console-Dev → projet → environnement isolé → tests → artefact → revue.
4. Demande → SANDRA/routeur → délégation N1–N5 → résultats sourcés → validation humaine → audit.
5. Pour chaque plateforme : parcours métier complet, persistance, erreurs, sécurité, notifications, audit et support.

## 11. Business, juridique et gouvernance

Vérifier identité légale, forme, juridiction, siège, immatriculation, identifiants fiscaux, dirigeants, actionnariat et délégations par pièces officielles. Clarifier la nature des 12 entités. Documenter propriété intellectuelle, contrats clients/fournisseurs, confidentialité, données, offres, prix, support, coûts, comptabilité, fiscalité, trésorerie, responsabilités, délégations, risques et continuité. Ne jamais inventer RCCM, licence, agrément, partenaire bancaire ou chiffre de revenu.

## 12. Exploitation

Environnements dev/test/staging/prod, builds reproductibles, CI verte sur SHA précis, tests sécurité/charge/résilience, monitoring, alertes, logs structurés, sauvegardes, restauration testée, RPO/RTO, incident, support, runbooks, rollback, gestion de versions, budgets et quotas. Aucune infrastructure payante ni dépassement sans accord explicite.

## 13. Définition de « l'entreprise terminée »

- [ ] 56 systèmes spécifiés, attribués, reliés aux composants et prouvés.
- [ ] 20 plateformes avec parcours métier, API, données, interfaces, sécurité, tests et exploitation.
- [ ] 12 entités clarifiées, offres et parcours validés.
- [ ] 3 espaces connectés, sécurisés et testés.
- [ ] 8 services transverses implémentés et utilisés sans duplication.
- [ ] Pyramide N0–N5 conforme au référentiel ; runtime, modèles, outils, politiques, évaluations et audit vérifiés.
- [ ] API, événements, SDK, CLI, schémas, migrations et documentation versionnés.
- [ ] Sécurité, confidentialité, conformité et validations humaines documentées.
- [ ] Preuves juridiques, commerciales et IP vérifiées par les personnes compétentes.
- [ ] Environnements, déploiements, sauvegardes, restauration, monitoring et support testés.
- [ ] Parcours réels E2E acceptés et preuves conservées.
- [ ] Acceptation finale du propriétaire.

Statuts : `SPECIFICATION` → `SCAFFOLD_ONLY` → `IMPLEMENTED` → `TESTED` → `DEPLOYED` → `OPERATIONAL`. Ajouter `BLOCKED` ou `RETIRED` si nécessaire. Chaque changement pointe vers SHA, environnement, tests et preuve. Ne pas sauter d'étape.

## 14. Ordre de construction

1. Réconcilier sources historiques, inventaires, fichiers vides et contrats.
2. Finaliser identité, organisations, permissions, audit et données.
3. Finaliser Gateway, Data, Documents, Notify, Search et AI Studio.
4. Finaliser Catalogue, Console et Console-Dev.
5. Finaliser MP01 Finance en sandbox ; intégrations réglementées seulement après autorisations.
6. Finaliser les plateformes par lots avec parcours E2E.
7. Connecter N0–N5 à KIMIA/SANDRA, modèles, outils et évaluations.
8. Finaliser les 12 espaces d'entités et leurs processus.
9. Finaliser exploitation, sécurité, conformité, support et gouvernance.
10. Passer les gates de réception globale.

## 15. Sources et limites

Sources : Notion « AXIA — Registre technique global et traçabilité », « AXIA — Arborescence détaillée (systèmes 00 à 55) », « AXIA — Plateformes MP01–MP20 et trois espaces », « AXIA — Registre des 54 agents », le fichier N0–N5 fourni par le propriétaire et les fichiers du dépôt.

Ce dossier est un plan de terminaison ; il ne certifie pas les fournisseurs, la légalité des opérations, l'installation des modèles, le runtime des agents ou la mise en production.


## Addendum — couverture des sous-répertoires historiques

L'inventaire du dépôt a également identifié 417 sous-répertoires de l'arborescence historique 00–55 sans README. Une coquille README est ajoutée à chacun. Ces fichiers précisent les critères de complétion ; ils ne constituent pas une implémentation. Les chemins sous `legacy/` ou `prototypes/` restent des références à préserver et ne doivent pas être activés sans revue.
