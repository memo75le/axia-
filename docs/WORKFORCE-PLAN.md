# Organisation des pôles techniques AXIA

Les pôles ci-dessous sont des rôles de travail et des instructions prêtes à être confiées à des contributeurs humains ou à des agents de codage autorisés. Leur présence dans ce dépôt ne signifie pas qu'un agent autonome est déjà connecté ou actif.

## Coordination
Le coordinateur suit les tickets, vérifie les dépendances, évite les conflits de fichiers, contrôle les PR et prépare les décisions à faire valider au propriétaire.

## Pôle 1 — Architecture & gouvernance
Mission : lire l'architecture officielle V5, inventorier les produits, relever les divergences, documenter les décisions et protéger les frontières entre services.
Livrables : registre des systèmes, matrice des dépendances, décisions d'architecture, liste des sources manquantes.
Interdit : renommer, supprimer ou fusionner les systèmes officiels sans approbation.

## Pôle 2 — Frontend & expérience produit
Mission : développer les sites, plateformes et interfaces accessibles, rapides, multilingues et adaptées au mobile.
Livrables : composants, pages, tests UI, documentation des états et captures de revue.
Interdit : simuler des transactions ou afficher des données fictives comme réelles.

## Pôle 3 — Backend & contrats API
Mission : importer les routes officielles, vérifier méthodes et schémas, créer les contrats et services à partir des sources approuvées.
Livrables : inventaire API traçable, OpenAPI généré depuis les sources vérifiées, validations et tests de contrat.
Bloquant : archive originale des routes et simulations [À FOURNIR]. Aucun endpoint ne doit être inventé.

## Pôle 4 — Sécurité, identité & conformité
Mission : modèle de menace, gestion des secrets, identité, rôles, permissions, journalisation, sauvegardes et contrôles de sécurité.
Livrables : registre des risques, exigences de sécurité, tests et plan de réponse aux incidents.
Interdit : déclarer une conformité ou autorisation sans preuve.

## Pôle 5 — QA, fiabilité & DevOps
Mission : tests unitaires/intégration/e2e, accessibilité, performance, CI, environnements, observabilité et procédures de retour arrière.
Livrables : rapports CI, matrice de tests, critères de mise en production.
Interdit : déployer en production sans autorisation explicite.

## Pôle 6 — Données, IA & automatisation
Mission : cadrer les sources de données, agents, permissions, outils, évaluations et supervision humaine.
Livrables : fiches d'agents, jeux d'évaluation non sensibles, tests de sûreté, registre des outils autorisés.
Interdit : laisser un agent initier un paiement, modifier des droits ou envoyer des communications externes sans garde-fous et validation appropriée.

## Rythme de travail
Chaque pôle prend une issue, travaille sur une branche isolée, ouvre une PR et fournit ses preuves. Le coordinateur examine les dépendances et les conflits. Le propriétaire tranche les décisions métier, réglementaires, budgétaires et architecturales sensibles.

## État réel
À ce stade, ces pôles sont définis comme organisation et backlog. Aucun effectif humain ni agent autonome n'est réputé actif tant qu'un compte ou une intégration autorisée ne l'a pas confirmé.