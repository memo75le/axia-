# Modèle cible : 300 agents IA par plateforme AXIA

## Cible et état réel

- 300 profils d'agents IA spécialisés pour chaque plateforme MP01–MP20, soit **6 000 profils** au total.
- Il s'agit de profils/rôles logiques générés à la demande, pas de 6 000 processus LLM lancés en permanence.
- Le dépôt contient déjà 54 définitions d'agents génériques KIMIA. Le catalogue plateforme les complète par des profils propres à chaque domaine.
- Chaque profil peut être invoqué à la demande pour proposer du code via l'API de génération. Cette API n'écrit pas de fichier et n'exécute pas de commande ; elle retourne un brouillon borné à la plateforme, à relire et appliquer.
- Aucun profil n'a d'outil d'écriture GitHub, d'accès aux secrets ni de droit de déploiement. L'exécution des appels dépend du runtime Gemini et de sa configuration.
- Le modèle, les quotas, l'orchestration, la mémoire, les autorisations d'outils et l'audit d'exécution restent à provisionner avant d'activer ces agents.

## Répartition par plateforme

| Groupe | Composition | Profils |
|---|---|---:|
| Agents de construction | 30 squads × 7 rôles spécialisés | 210 |
| Coordination | 1 orchestrateur plateforme, 4 coordinateurs de groupe, 30 coordinateurs de squad, 2 programme, 6 chapters, 2 opérations | 45 |
| Ingénierie plateforme | 30 profils DevOps/SRE, CI, fiabilité et observabilité | 30 |
| Spécialistes | 6 sécurité/conformité, 3 architecture, 4 données/IA, 2 release | 15 |
| **Total par plateforme** |  | **300** |

### Les sept rôles de chaque squad

1. Analyste produit : décomposer les besoins documentés en critères d'acceptation.
2. Ingénieur backend/API : proposer les contrats, validations et services.
3. Ingénieur frontend/mobile : proposer les écrans et parcours.
4. Ingénieur domaine/intégration : concevoir les adaptateurs et modèles propres au domaine.
5. Agent QA : définir et produire des tests.
6. Agent UX/accessibilité : analyser les parcours, langues et besoins d'accessibilité.
7. Agent documentation/revue : maintenir les spécifications et vérifier les limites annoncées.

Les squads sont regroupées par flux de valeur, par exemple 8 + 8 + 7 + 7 : onboarding, flux métier, partenaires/réalisation du service, puis suivi/confiance/cycle de vie. Ce découpage ne remplace pas les spécialités propres à chaque plateforme.

## Spécialisation par plateforme

| Plateforme | Domaine ajouté au contexte des profils |
|---|---|
| MP01 Finance | Wallet, grand livre, paiement, risque, KYC/AML ; aucune opération financière réelle |
| MP02 Assurance | Produits, polices, souscription et sinistres ; décisions réservées aux processus validés |
| MP03 Santé | Interopérabilité, consentement et sécurité clinique ; pas de diagnostic autonome |
| MP04 Science | Métadonnées de recherche, provenance et reproductibilité |
| MP05 Éducation | Cours, progression, évaluation, accessibilité et intégration LTI si retenue |
| MP06 Territoire | Données géospatiales, immobilier et sources juridiques locales |
| MP07 Tech | Catalogue développeur, API, contrats et expérience développeur |
| MP08 Intelligence | LLM, vision, évaluation, garde-fous et orchestration KIMIA/SANDRA |
| MP09 Connect | Protocoles, fédération, identité et événements ; périmètre à confirmer |
| MP10 Industrie | Interopérabilité OT et sûreté ; pas de commande d'équipement |
| MP11 Énergie | Solaire, énergie, IoT et sécurité fonctionnelle ; pas de contrôle d'équipement |
| MP12 Défense | Gouvernance et sécurité civile non opérationnelle ; aucun armement ni rôle offensif |
| MP13 Planète | Agronomie, cultures, météo et provenance des prix |
| MP14 Mobilité | Transport, livraison, suivi et sécurité des déplacements |
| MP15 Média | Métadonnées éditoriales, provenance, droits et modération |
| MP16 Commerce | Catalogue, vendeurs, annonces, commandes et protection du consommateur |
| MP17 État | Services publics, confidentialité et intégrations autorisées |
| MP18 Social | Communautés, messagerie, modération et protection des utilisateurs |
| MP19 Loisirs | Événements, lieux, billetterie, accessibilité et remboursements |
| MP20 Exploration | Recherche, catalogues spatio-temporels et données scientifiques ouvertes |

Les domaines encore imprécis s'appuient sur les [références publiques étudiées](PLATFORM-REFERENCE-RESEARCH.md), sans en faire des exigences AXIA.

## Règles d'activation

- Les profils peuvent proposer des plans, correctifs et tests ; une personne autorisée révise et applique toute modification du dépôt.
- Pas d'accès implicite aux secrets, à GitHub en écriture, au déploiement, aux paiements, aux systèmes médicaux ou aux équipements industriels.
- Avant tout appel LLM : authentification, quotas/coûts, journalisation, isolation des tâches et politiques d'outils doivent être vérifiés.
- La génération de 300 profils par plateforme ne signifie pas que 300 appels LLM peuvent être lancés simultanément.
- L'endpoint de génération est `POST /api/v1/platforms/{code}/agents/{agent_id}/code` et requiert `agent:run` ainsi qu'une configuration Gemini.
