# AXIA — Programme de finalisation en 300 tâches

**Référentiel de travail :** dépôt `memo75le/axia-`, branche de planification dédiée.  
**Version :** 1.0 · 25 décembre 2026  
**Total :** 300 tâches identifiées, organisées en 20 lots de 15.  
**État initial :** à faire ; aucune tâche n'est déclarée terminée par la seule création de ce plan.

## Règles d'exécution

1. Les lots sont indépendants lorsque leurs dépendances le permettent ; le parallélisme est limité par les workers réellement disponibles.
2. Chaque tâche doit produire un changement vérifiable, une preuve ou un blocage documenté.
3. Les sources originales, le code existant et les identifiants canoniques sont préservés.
4. Aucun fichier ne reçoit du contenu artificiel pour faire baisser le compteur des fichiers vides.
5. Les tâches réglementées, financières, médicales, sensibles ou irréversibles restent soumises à validation humaine.
6. Aucun secret, service payant, déploiement, merge dans main ou opération réelle n'est activé par ce plan.
7. Une tâche n'est cochée qu'après revue et tests adaptés, avec commit SHA ou référence de preuve.
8. Les tâches nécessitant des documents du fondateur ou des pièces officielles restent bloquées jusqu'à réception de preuves.

## Lots et tâches

## GOV — Gouvernance, juridique et entreprise
- [ ] AXIA-001 — Vérifier les pièces officielles d'immatriculation et consigner uniquement les faits prouvés.
- [ ] AXIA-002 — Confirmer la dénomination légale, la forme, le pays et l'adresse enregistrée.
- [ ] AXIA-003 — Établir la liste des dirigeants, bénéficiaires effectifs et pouvoirs de signature à partir des pièces.
- [ ] AXIA-004 — Qualifier chacune des douze entités comme marque, unité interne, filiale ou société distincte.
- [ ] AXIA-005 — Vérifier les droits d'utilisation des marques AXIA, KIMIA et SANDRA.
- [ ] AXIA-006 — Créer le registre des décisions avec auteur, date, motif et preuve.
- [ ] AXIA-007 — Définir les rôles du fondateur, de la direction et des responsables produit.
- [ ] AXIA-008 — Établir la matrice des responsabilités et délégations.
- [ ] AXIA-009 — Définir les règles de conservation des documents et des preuves.
- [ ] AXIA-010 — Identifier les obligations légales du premier pays d'exploitation avec sources officielles.
- [ ] AXIA-011 — Faire examiner juridiquement le premier produit et son activité.
- [ ] AXIA-012 — Documenter les risques juridiques et les points bloquants sans inventer de conformité.
- [ ] AXIA-013 — Préparer le dossier institutionnel de présentation de l'entreprise.
- [ ] AXIA-014 — Établir le registre des contrats, licences et autorisations nécessaires.
- [ ] AXIA-015 — Valider formellement le gate gouvernance avant toute annonce de société opérationnelle.

## BUS — Offre, clients et modèle économique
- [ ] AXIA-016 — Choisir un segment client initial vérifiable.
- [ ] AXIA-017 — Décrire le problème prioritaire du segment choisi.
- [ ] AXIA-018 — Comparer les besoins clients aux fonctions réellement disponibles.
- [ ] AXIA-019 — Choisir une seule tranche produit initiale à livrer de bout en bout.
- [ ] AXIA-020 — Écrire le parcours de découverte, inscription, activation et assistance.
- [ ] AXIA-021 — Définir les limites et exclusions explicites de l'offre initiale.
- [ ] AXIA-022 — Construire une hypothèse tarifaire sans la présenter comme tarif approuvé.
- [ ] AXIA-023 — Calculer les coûts d'exploitation connus et signaler les inconnues.
- [ ] AXIA-024 — Établir une première hypothèse d'économie unitaire.
- [ ] AXIA-025 — Préparer un guide d'entretien client et une fiche de retour.
- [ ] AXIA-026 — Conduire et documenter les entretiens ou pilotes autorisés.
- [ ] AXIA-027 — Créer un registre des objections, demandes et incidents clients.
- [ ] AXIA-028 — Définir le canal de support et son responsable.
- [ ] AXIA-029 — Définir le traitement des réclamations, remboursements et litiges.
- [ ] AXIA-030 — Accepter le gate commercial uniquement sur preuves clients et prix transparents.

## ARCH — Architecture et systèmes 00–55
- [ ] AXIA-031 — Vérifier les 56 identifiants historiques de 00 à 55 dans les sources.
- [ ] AXIA-032 — Comparer architecture/ avec l'arbre historique sans supprimer de source.
- [ ] AXIA-033 — Créer la matrice système 00–55 vers plateformes MP01–MP20.
- [ ] AXIA-034 — Documenter les frontières entre plateformes, pôles A–D et entités commerciales.
- [ ] AXIA-035 — Vérifier la séparation Catalogue, Console et Console-Dev.
- [ ] AXIA-036 — Rattacher AXIA Lab à Console-Dev dans les contrats d'architecture.
- [ ] AXIA-037 — Confirmer MP01 comme autorité unique du grand livre et des paiements.
- [ ] AXIA-038 — Cartographier les services transverses et leurs consommateurs.
- [ ] AXIA-039 — Identifier les composants dupliqués par comportement, pas par nom de fichier.
- [ ] AXIA-040 — Tracer les flux de données entre applications et backend.
- [ ] AXIA-041 — Documenter les frontières de confiance et les zones réseau.
- [ ] AXIA-042 — Établir les contrats d'événements inter-domaines.
- [ ] AXIA-043 — Définir les règles de versionnement des contrats.
- [ ] AXIA-044 — Documenter les décisions d'architecture et leurs alternatives.
- [ ] AXIA-045 — Faire valider le schéma canonique par tests de cohérence.

## REPO — Dépôt, sources et fichiers vides
- [x] AXIA-046 — Actualiser l’inventaire complet du dépôt et enregistrer le commit source.
  Preuve locale : inventaire Git du 1 janvier 2027 sur la branche `work/axia-completion-baseline-v1`, avec 7 007 fichiers suivis.
- [x] AXIA-047 — Recalculer les fichiers vides en distinguant marqueurs intentionnels et candidats.
  Preuve locale : `npm run check:empty-files` reconnaît 4 exceptions autorisées et zéro fichier vide non classé.
- [ ] AXIA-048 — Préserver les 138 marqueurs .gitkeep tant qu'ils restent utiles.
- [ ] AXIA-049 — Préserver les fichiers __init__.py nécessaires aux paquets Python.
- [ ] AXIA-050 — Comparer chaque candidat vide à ses sources originales.
- [ ] AXIA-051 — Inspecter les imports et consommateurs avant de remplir un module Python.
- [ ] AXIA-052 — Comparer A_IMPORTS aux documents consolidés sans écraser les originaux.
- [ ] AXIA-053 — Comparer les zones B_BACKEND, backend et services.
- [ ] AXIA-054 — Comparer C_FRONTEND, apps, src et interfaces historiques.
- [ ] AXIA-055 — Comparer D_INFRASTRUCTURE, infra, toolchains et fichiers Compose.
- [ ] AXIA-056 — Établir une destination canonique par fichier avec preuve de dépendance.
- [ ] AXIA-057 — Traiter les 47 chemins ambigus séparément et sans renommage automatique.
- [ ] AXIA-058 — Compléter les documents historiques à partir des sources attestées.
- [ ] AXIA-059 — Ajouter un test de non-vacuité et un test de contrat par fichier complété.
- [ ] AXIA-060 — Publier un rapport de réconciliation avec fichiers traités, reportés et motifs.

## BACK — Backend, API et services
- [ ] AXIA-061 — Lire le README backend et établir l'état réel des composants.
- [ ] AXIA-062 — Cartographier les routes FastAPI réellement déclarées.
- [ ] AXIA-063 — Comparer les routes aux exports API originaux et aux contrats.
- [ ] AXIA-064 — Marquer les routes simulées, legacy et actives séparément.
- [ ] AXIA-065 — Définir les schémas d'entrée et de sortie des endpoints prioritaires.
- [ ] AXIA-066 — Ajouter la validation des entrées et des erreurs normalisées.
- [ ] AXIA-067 — Vérifier les limites de taille, délais et pagination des requêtes.
- [ ] AXIA-068 — Relier les services aux interfaces via des clients typés.
- [ ] AXIA-069 — Ajouter des tests de contrat pour les endpoints utilisés.
- [ ] AXIA-070 — Vérifier l'idempotence des opérations qui le nécessitent.
- [ ] AXIA-071 — Documenter les dépendances et les cycles entre modules.
- [ ] AXIA-072 — Ajouter des contrôles de santé qui reflètent les dépendances réelles.
- [ ] AXIA-073 — Vérifier les erreurs et les journaux sans données sensibles.
- [ ] AXIA-074 — Documenter les endpoints indisponibles au lieu d'afficher une fausse réussite.
- [ ] AXIA-075 — Exécuter la suite backend et conserver le rapport de CI.

## SEC — Sécurité, identité et confidentialité
- [ ] AXIA-076 — Établir un modèle de menace sur la première tranche produit.
- [ ] AXIA-077 — Inventorier les secrets et vérifier qu'aucun secret n'est commité.
- [ ] AXIA-078 — Définir la politique de stockage et rotation des secrets.
- [ ] AXIA-079 — Vérifier l'authentification et le cycle de vie des sessions.
- [ ] AXIA-080 — Définir les rôles et permissions minimales par espace.
- [ ] AXIA-081 — Tester l'isolation des organisations et des comptes.
- [ ] AXIA-082 — Protéger les clés API par portée, révocation et quotas.
- [ ] AXIA-083 — Ajouter une piste d'audit append-only pour les actions sensibles.
- [ ] AXIA-084 — Classer les données personnelles et sensibles.
- [ ] AXIA-085 — Définir les règles de collecte minimale et de rétention.
- [ ] AXIA-086 — Définir les demandes d'accès, correction et suppression applicables.
- [ ] AXIA-087 — Documenter le processus de réponse aux incidents.
- [ ] AXIA-088 — Ajouter des contrôles CSRF, CORS, injection et contrôle d'accès selon le contexte.
- [ ] AXIA-089 — Vérifier les dépendances vulnérables et documenter les exceptions.
- [ ] AXIA-090 — Faire une revue sécurité indépendante avant exposition publique.

## DATA — Données, stockage et continuité
- [ ] AXIA-091 — Cartographier les modèles de données et leurs propriétaires.
- [ ] AXIA-092 — Comparer les schémas SQL aux modèles réellement utilisés.
- [ ] AXIA-093 — Définir les identifiants, contraintes et relations canoniques.
- [ ] AXIA-094 — Vérifier les migrations dans un environnement isolé.
- [ ] AXIA-095 — Ajouter des contraintes d'intégrité sur les données critiques.
- [ ] AXIA-096 — Remplacer les stockages mémoire par une persistance adaptée au produit choisi.
- [ ] AXIA-097 — Définir les transactions et règles de concurrence.
- [ ] AXIA-098 — Tester la reprise après redémarrage.
- [ ] AXIA-099 — Définir la stratégie de sauvegarde chiffrée.
- [ ] AXIA-100 — Réaliser un test de restauration documenté.
- [ ] AXIA-101 — Définir les politiques de rétention et purge.
- [ ] AXIA-102 — Tracer la provenance des données importées.
- [ ] AXIA-103 — Définir les validations de qualité des données.
- [ ] AXIA-104 — Établir les règles d'accès aux données par rôle et organisation.
- [ ] AXIA-105 — Mesurer la performance des requêtes principales avec résultats.

## AI — Agents, modèles et orchestration
- [ ] AXIA-106 — Inventorier les 54 fiches agents et leur statut vérifiable.
- [ ] AXIA-107 — Aligner les profils GitHub sur le registre métier Notion.
- [ ] AXIA-108 — Définir le contrat commun d'un agent AXIA.
- [ ] AXIA-109 — Associer chaque agent à un périmètre, outils et permissions explicites.
- [ ] AXIA-110 — Construire le référentiel Domaine–Métier–Emploi–Compétence versionné.
- [ ] AXIA-111 — Dédupliquer les métiers et spécialités par identifiants stables.
- [ ] AXIA-112 — Définir les critères d'évaluation des compétences métier.
- [ ] AXIA-113 — Vérifier le routeur d'agents et ses règles de sélection.
- [ ] AXIA-114 — Tester les chemins d'exécution du runtime KIMIA.
- [ ] AXIA-115 — Vérifier une vraie inférence LLM de bout en bout en environnement autorisé.
- [ ] AXIA-116 — Comparer les modèles candidats sur un jeu de tests reproductible.
- [ ] AXIA-117 — Définir les budgets tokens, limites d'appels et plafonds de coûts.
- [ ] AXIA-118 — Masquer les données sensibles dans les prompts et journaux.
- [ ] AXIA-119 — Créer un test d'échec, timeout, reprise et annulation par agent.
- [ ] AXIA-120 — Ne marquer opérationnel qu'un agent connecté, testé et observable.

## QA — Qualité, tests et intégration continue
- [x] AXIA-121 — Établir le résultat de référence de npm test sur le commit courant.
  Preuve locale : 75 tests réussis, 0 échec sur `83ebd9b`.
- [x] AXIA-122 — Exécuter npm run check et archiver le résultat.
  Preuve locale : succès sur `83ebd9b`.
- [x] AXIA-123 — Exécuter npm run check:backend et archiver le résultat.
  Preuve locale : succès sur `83ebd9b` ; opérations financières désactivées.
- [x] AXIA-124 — Exécuter npm run check:platforms et archiver le résultat.
  Preuve locale : succès sur `83ebd9b` ; 20 spécifications validées.
- [ ] AXIA-125 — Vérifier que les workflows CI couvrent les chemins réellement modifiés.
- [ ] AXIA-126 — Ajouter des tests unitaires aux règles métier prioritaires.
- [ ] AXIA-127 — Ajouter des tests d'intégration entre frontend et backend.
- [ ] AXIA-128 — Ajouter des tests de contrat pour les API publiques internes.
- [ ] AXIA-129 — Construire un parcours E2E pour la tranche produit initiale.
- [ ] AXIA-130 — Ajouter des tests de permissions et d'isolation multi-organisation.
- [ ] AXIA-131 — Ajouter des tests de migration et de restauration.
- [ ] AXIA-132 — Vérifier l'accessibilité clavier et les libellés des interfaces.
- [ ] AXIA-133 — Tester les parcours mobiles sur tailles d'écran courantes.
- [x] AXIA-134 — Enregistrer les preuves de tests par commit SHA.
  Preuve locale : section « Preuves locales vérifiées » de l’audit initial, rattachée à `83ebd9b`.
- [ ] AXIA-135 — Bloquer les statuts terminés si les tests requis ne sont pas passés.

## OPS — DevOps, déploiement et observabilité
- [ ] AXIA-136 — Inventorier les environnements locaux, CI, preview et production.
- [ ] AXIA-137 — Vérifier les Dockerfiles et fichiers Compose sans lancer de déploiement.
- [ ] AXIA-138 — Définir une configuration locale reproductible sans secrets réels.
- [ ] AXIA-139 — Définir les variables d'environnement obligatoires et facultatives.
- [ ] AXIA-140 — Ajouter une vérification de configuration au démarrage.
- [ ] AXIA-141 — Définir les métriques de disponibilité et de latence.
- [ ] AXIA-142 — Ajouter des logs structurés avec masquage des données sensibles.
- [ ] AXIA-143 — Ajouter des traces corrélées pour les parcours critiques.
- [ ] AXIA-144 — Définir les alertes et leurs responsables.
- [ ] AXIA-145 — Écrire le runbook de démarrage et d'arrêt.
- [ ] AXIA-146 — Écrire le runbook de sauvegarde et restauration.
- [ ] AXIA-147 — Définir le plan de retour arrière d'une version.
- [ ] AXIA-148 — Mesurer la charge avec un profil de test déclaré.
- [ ] AXIA-149 — Documenter les coûts estimés avant toute ressource payante.
- [ ] AXIA-150 — Obtenir une approbation explicite avant toute mise en production.

## MP01 — AXIA Finance
- [ ] AXIA-151 — Vérifier le grand livre et les règles de partie double.
- [ ] AXIA-152 — Confirmer la représentation des montants en unités mineures.
- [ ] AXIA-153 — Vérifier la devise et le côté normal de chaque compte.
- [ ] AXIA-154 — Tester l'idempotence des écritures comptables.
- [ ] AXIA-155 — Vérifier l'immutabilité du journal et la traçabilité des corrections.
- [ ] AXIA-156 — Définir les comptes et règles comptables approuvés.
- [ ] AXIA-157 — Documenter les frais, minima et maxima comme hypothèses à valider.
- [ ] AXIA-158 — Définir les règles de rapprochement et de clôture.
- [ ] AXIA-159 — Vérifier les rôles d'accès aux comptes et opérations.
- [ ] AXIA-160 — Ajouter les tests de solde, débit, crédit et annulation.
- [ ] AXIA-161 — Vérifier les frontières entre portefeuille, compte et grand livre.
- [ ] AXIA-162 — Documenter les adaptateurs prestataires sans activer de transfert réel.
- [ ] AXIA-163 — Définir le parcours sandbox de paiement et de remboursement.
- [ ] AXIA-164 — Vérifier les exigences légales et contractuelles avant opérations réelles.
- [ ] AXIA-165 — Publier un état clair prototype, sandbox ou production avec preuves.

## MP02 — AXIA Assurance
- [ ] AXIA-166 — Inventorier les produits d'assurance envisagés et leurs limites.
- [ ] AXIA-167 — Définir le vocabulaire contrat, police, assuré et bénéficiaire.
- [ ] AXIA-168 — Modéliser le cycle de vie d'une proposition et d'un contrat.
- [ ] AXIA-169 — Définir les données nécessaires à une demande de devis.
- [ ] AXIA-170 — Définir les contrôles de cohérence des garanties.
- [ ] AXIA-171 — Modéliser les primes, échéances et statuts sans paiement réel.
- [ ] AXIA-172 — Définir le parcours de déclaration de sinistre.
- [ ] AXIA-173 — Définir les pièces justificatives et leur contrôle.
- [ ] AXIA-174 — Créer une grille de comparaison de garanties documentée.
- [ ] AXIA-175 — Définir les règles d'accès aux données sensibles.
- [ ] AXIA-176 — Ajouter des tests de dates, renouvellement et résiliation.
- [ ] AXIA-177 — Documenter les exclusions et limites des recommandations IA.
- [ ] AXIA-178 — Identifier les partenaires et agréments requis.
- [ ] AXIA-179 — Vérifier les obligations locales avec sources officielles.
- [ ] AXIA-180 — Ne présenter aucune police comme souscrite sans assureur et preuve contractuelle.

## MP03 — AXIA Santé
- [ ] AXIA-181 — Définir les profils utilisateurs et responsabilités de santé.
- [ ] AXIA-182 — Cartographier les parcours rendez-vous et orientation.
- [ ] AXIA-183 — Définir les objets patient, professionnel et établissement.
- [ ] AXIA-184 — Établir les règles de consentement et de confidentialité.
- [ ] AXIA-185 — Définir les champs minimaux des dossiers de santé.
- [ ] AXIA-186 — Vérifier les contrôles d'accès par rôle et relation de soin.
- [ ] AXIA-187 — Définir la traçabilité des consultations de dossiers.
- [ ] AXIA-188 — Créer les contrats de prise de rendez-vous.
- [ ] AXIA-189 — Définir les parcours pharmacie et laboratoire à titre documentaire.
- [ ] AXIA-190 — Ajouter les tests de validation et d'accès aux données.
- [ ] AXIA-191 — Documenter les limites de l'assistance médicale IA.
- [ ] AXIA-192 — Interdire tout diagnostic ou prescription autonome non autorisé.
- [ ] AXIA-193 — Identifier les exigences d'hébergement et de réglementation locales.
- [ ] AXIA-194 — Vérifier les intégrations uniquement en sandbox autorisée.
- [ ] AXIA-195 — Soumettre les flux de santé à une revue spécialisée avant pilote.

## MP04–MP05 — Science et Éducation
- [ ] AXIA-196 — Définir le catalogue de disciplines et niveaux de formation.
- [ ] AXIA-197 — Modéliser cours, modules, leçons et ressources.
- [ ] AXIA-198 — Créer le cycle d'inscription et de progression pédagogique.
- [ ] AXIA-199 — Définir les examens, tentatives et règles de notation.
- [ ] AXIA-200 — Créer le modèle de certification et vérification.
- [ ] AXIA-201 — Définir les profils enseignant, apprenant et administrateur.
- [ ] AXIA-202 — Établir les règles d'accessibilité des contenus.
- [ ] AXIA-203 — Modéliser projets, protocoles et résultats de recherche.
- [ ] AXIA-204 — Définir la provenance et reproductibilité des données scientifiques.
- [ ] AXIA-205 — Créer les workflows de revue et validation documentaire.
- [ ] AXIA-206 — Définir les références bibliographiques et citations.
- [ ] AXIA-207 — Tester les calculs de progression et d'évaluation.
- [ ] AXIA-208 — Documenter les limites de génération scientifique par IA.
- [ ] AXIA-209 — Vérifier les droits des contenus pédagogiques et de recherche.
- [ ] AXIA-210 — Tester un parcours complet cours–évaluation–résultat en environnement local.

## MP06–MP07 — Territoire, BTP et Tech
- [ ] AXIA-211 — Définir les objets projet, site, bâtiment et ouvrage.
- [ ] AXIA-212 — Modéliser les étapes d'un chantier et ses jalons.
- [ ] AXIA-213 — Définir les rôles maître d'ouvrage, maîtrise d'œuvre et entreprise.
- [ ] AXIA-214 — Définir les métrés, unités et règles de calcul traçables.
- [ ] AXIA-215 — Créer les contrôles de versions des plans et documents.
- [ ] AXIA-216 — Modéliser les incidents et observations de chantier.
- [ ] AXIA-217 — Définir les référentiels matériaux et équipements.
- [ ] AXIA-218 — Cartographier les services logiciels, systèmes et réseaux.
- [ ] AXIA-219 — Définir les contrats de déploiement et d'exploitation technique.
- [ ] AXIA-220 — Créer les profils développeur, administrateur et ingénieur.
- [ ] AXIA-221 — Ajouter des tests de validation des métrés et statuts.
- [ ] AXIA-222 — Documenter les normes applicables sans prétendre à certification.
- [ ] AXIA-223 — Définir la gestion des vulnérabilités et correctifs.
- [ ] AXIA-224 — Vérifier les sauvegardes des plans et dépôts de code.
- [ ] AXIA-225 — Tester un parcours projet technique de bout en bout.

## MP08–MP09 — Intelligence et Connect
- [ ] AXIA-226 — Définir les cas d'usage IA autorisés par domaine.
- [ ] AXIA-227 — Créer le registre des modèles et de leurs capacités mesurées.
- [ ] AXIA-228 — Définir l'indexation documentaire et la provenance des sources.
- [ ] AXIA-229 — Tester la recherche sémantique sur un corpus de référence.
- [ ] AXIA-230 — Définir les politiques de modération et escalade humaine.
- [ ] AXIA-231 — Modéliser les comptes et espaces de communication.
- [ ] AXIA-232 — Définir les notifications et préférences utilisateurs.
- [ ] AXIA-233 — Établir les contrats de messagerie et de livraison d'événements.
- [ ] AXIA-234 — Définir les quotas et anti-abus des canaux de communication.
- [ ] AXIA-235 — Tester les connexions et déconnexions des services.
- [ ] AXIA-236 — Définir les règles de conservation des conversations.
- [ ] AXIA-237 — Documenter les limites des réponses générées.
- [ ] AXIA-238 — Tester la qualité et la sécurité du routage IA.
- [ ] AXIA-239 — Vérifier la protection des données de communication.
- [ ] AXIA-240 — Valider un parcours IA ou communication avec preuves de bout en bout.

## MP10–MP11 — Industrie et Énergie
- [ ] AXIA-241 — Modéliser les sites, lignes et équipements industriels.
- [ ] AXIA-242 — Définir les ordres de fabrication et statuts de production.
- [ ] AXIA-243 — Créer le suivi des lots et traçabilité qualité.
- [ ] AXIA-244 — Définir les plans de maintenance préventive.
- [ ] AXIA-245 — Modéliser les incidents et arrêts d'équipement.
- [ ] AXIA-246 — Définir les contrôles HSE et les responsabilités.
- [ ] AXIA-247 — Modéliser les actifs énergétiques et leurs mesures.
- [ ] AXIA-248 — Définir les unités et conversions énergétiques contrôlées.
- [ ] AXIA-249 — Créer les relevés et contrôles de cohérence des consommations.
- [ ] AXIA-250 — Définir le suivi des interventions et inspections.
- [ ] AXIA-251 — Tester les calculs de disponibilité et rendement.
- [ ] AXIA-252 — Documenter les risques de commande industrielle connectée.
- [ ] AXIA-253 — Isoler les systèmes de démonstration des systèmes physiques.
- [ ] AXIA-254 — Vérifier les exigences sectorielles et de sécurité applicables.
- [ ] AXIA-255 — Tester un scénario de maintenance ou suivi énergétique sans commande réelle.

## MP12–MP13 — Défense documentaire et Planète
- [ ] AXIA-256 — Définir le périmètre non sensible et documentaire de MP12.
- [ ] AXIA-257 — Exclure les fonctions offensives et les instructions d'armement.
- [ ] AXIA-258 — Modéliser la continuité d'activité et la résilience.
- [ ] AXIA-259 — Définir les registres de conformité et fournisseurs autorisés.
- [ ] AXIA-260 — Créer le modèle de gestion des risques institutionnels.
- [ ] AXIA-261 — Modéliser les exploitations agricoles et parcelles.
- [ ] AXIA-262 — Définir les cultures, cycles et calendriers agricoles.
- [ ] AXIA-263 — Créer les fiches d'irrigation et besoins hydriques.
- [ ] AXIA-264 — Modéliser l'élevage et le suivi vétérinaire documentaire.
- [ ] AXIA-265 — Définir les relevés de sol et observations agronomiques.
- [ ] AXIA-266 — Créer le suivi de récolte et stockage.
- [ ] AXIA-267 — Définir la traçabilité alimentaire.
- [ ] AXIA-268 — Tester les unités, saisons et validations de données agricoles.
- [ ] AXIA-269 — Documenter les limites des recommandations environnementales IA.
- [ ] AXIA-270 — Tester un parcours de suivi agricole avec données d'exemple clairement signalées.

## MP14–MP15 — Mobilité et Médias
- [ ] AXIA-271 — Modéliser les expéditions, colis et statuts logistiques.
- [ ] AXIA-272 — Définir les parcours d'affectation et suivi des livraisons.
- [ ] AXIA-273 — Créer le registre de flotte et maintenance documentaire.
- [ ] AXIA-274 — Définir les étapes d'entrepôt et mouvements de stock.
- [ ] AXIA-275 — Documenter les intégrations GPS sans prétendre au suivi réel.
- [ ] AXIA-276 — Modéliser les contenus, auteurs et publications média.
- [ ] AXIA-277 — Définir les droits d'auteur et autorisations de diffusion.
- [ ] AXIA-278 — Créer les workflows de rédaction, édition et validation.
- [ ] AXIA-279 — Définir les métadonnées des médias et transcodages attendus.
- [ ] AXIA-280 — Modéliser les campagnes publicitaires et leurs validations.
- [ ] AXIA-281 — Créer les règles de modération et signalement.
- [ ] AXIA-282 — Tester les transitions de statuts logistiques.
- [ ] AXIA-283 — Tester les workflows éditoriaux et droits.
- [ ] AXIA-284 — Vérifier les permissions sur fichiers et contenus.
- [ ] AXIA-285 — Tester un parcours livraison ou publication dans un environnement local.

## MP16–MP20 — Commerce, État, Social, Loisirs et Exploration
- [ ] AXIA-286 — Définir le catalogue produit et les variantes.
- [ ] AXIA-287 — Modéliser panier, commande et cycle de commande sans paiement réel.
- [ ] AXIA-288 — Définir le stock, réservation et retour de marchandises.
- [ ] AXIA-289 — Définir les services administratifs documentaires et leurs délais.
- [ ] AXIA-290 — Modéliser les demandes citoyennes et le suivi de statut.
- [ ] AXIA-291 — Définir les workflows RH, recrutement et formation.
- [ ] AXIA-292 — Modéliser les dossiers sociaux avec accès strictement contrôlé.
- [ ] AXIA-293 — Définir les parcours d'orientation et d'accompagnement.
- [ ] AXIA-294 — Modéliser offres touristiques, événements et réservations.
- [ ] AXIA-295 — Définir les activités de recherche et collections de données.
- [ ] AXIA-296 — Créer les fiches de provenance et droits des contenus exploratoires.
- [ ] AXIA-297 — Ajouter des tests de commande, retour et disponibilité.
- [ ] AXIA-298 — Ajouter des tests de statut de demande et d'escalade.
- [ ] AXIA-299 — Vérifier la confidentialité des dossiers sociaux et citoyens.
- [ ] AXIA-300 — Tester un parcours catalogue–commande fictive et signaler explicitement l'absence de paiement réel.


## Définition de terminé

Une tâche est terminée uniquement si son livrable existe, son périmètre est clair, ses tests ont été exécutés lorsqu'ils sont applicables, ses limites sont documentées et sa preuve comprend : le commit SHA, la branche dédiée, la Pull Request documentée et les résultats de validation. La PR doit être ouverte vers la branche de préparation et ne doit pas être fusionnée sans revue humaine. Un simple commit ou dossier de validation ne remplace pas cette traçabilité.
