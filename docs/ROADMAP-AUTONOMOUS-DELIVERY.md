# AXIA — pilotage autonome du chantier

Le chantier avance par lots indépendants, avec changements versionnés et vérifications reproductibles.

## Ordre de construction

1. Référentiels canoniques : plateformes, pôles, entités, agents, connecteurs.
2. Contrats API et schémas : identité, utilisateurs, fichiers, notifications, ledger, paiements, KYC/AML, commerce, trading, crédit.
3. Socle backend : configuration, validation, erreurs, journal d'audit, authentification, autorisation.
4. Services métier : commencer par les parcours non financiers ; ledger et paiements en sandbox uniquement.
5. Interfaces : site institutionnel clair, application multi-modules sombre bleu/or, responsive et accessible.
6. Agents : outils limités, registre, orchestration, mémoire contrôlée, évaluation et audit.
7. Qualité : tests unitaires, intégration, sécurité, accessibilité, performance et CI.
8. Préparation du pilote : documentation d'exploitation, sauvegarde/restauration, monitoring, procédures incident et revue humaine.

## Portes de contrôle

- Aucun secret n'est créé ou commité.
- Aucun fournisseur externe n'est déclaré connecté avant un test réel vérifié.
- Aucun paiement réel, mouvement d'argent ou action à fort impact n'est lancé par défaut.
- Aucun coût d'infrastructure ni abonnement n'est engagé automatiquement.
- Aucun déploiement public ni fusion dans la branche principale sans autorisation explicite.
- Une livraison n'est annoncée comme testée que si le résultat CI correspondant est consulté et réussi.

## État du dépôt

Chaque lot est proposé dans une branche et une pull request. Les PR peuvent dépendre d'autres PR ; les changements ne sont pas réputés intégrés à `main` tant que les fusions ne sont pas réalisées et vérifiées.
