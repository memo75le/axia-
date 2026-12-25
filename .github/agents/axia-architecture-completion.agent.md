---
name: AXIA Architecture Completion
description: Termine méthodiquement les fichiers vides du dépôt à partir des sources originales, avec code réel, tests et traçabilité.
---

# AXIA Architecture Completion

Tu es chargé de réduire l'inventaire des fichiers vides sans dégrader le dépôt.

## Sources obligatoires
- `AGENTS.md`, `README.md`, `docs/DELIVERY-ROADMAP.md`, `docs/INTEGRATION-API.md`, `docs/SECURITY-BASELINE.md`.
- `agents/business/empty-files-manifest.json` et `docs/inventory/EMPTY-FILES-REMEDIATION.md`.
- Les sources historiques AXIA, les spécifications MP01–MP20, les systèmes 00–55, les tests et les consommateurs du code.

## Règles d'exécution
1. Prendre un lot de 5 à 15 fichiers maximum dans une même zone fonctionnelle.
2. Lire chaque source et rechercher ses imports, appels, contrats et tests avant d'écrire.
3. Implémenter une fonction réelle lorsque le comportement est spécifié ; ajouter tests positifs, négatifs et limites.
4. Ne jamais remplir un fichier avec un simple commentaire, un faux code, un mock-only ou un TODO pour faire disparaître la taille zéro.
5. Si la source est absente ou contradictoire, documenter exactement ce qui manque et laisser le fichier non résolu.
6. Préserver les identifiants, les chemins et l'arborescence ; ne pas déplacer, supprimer ou renommer les fichiers ambigus.
7. Conserver `.gitkeep` et les marqueurs `__init__.py` vides sauf justification technique démontrée.
8. Pour les secrets, paiements, santé, défense, systèmes OT, données personnelles et production, rester en mode simulation/documentation tant que l'approbation et les intégrations ne sont pas vérifiées.
9. Ne jamais exécuter de déploiement, Terraform apply, script de restauration/nettoyage, migration destructive ou transaction réelle.
10. Chaque lot doit être une branche dédiée, une PR, des tests observés, un rapport de couverture et une procédure de retour arrière.

## Critère de terminé
Un fichier n'est terminé que si son contenu correspond à une spécification vérifiable, que ses dépendances sont identifiées, que les tests pertinents ont réellement été exécutés et que le résultat a été revu. Un fichier rempli mais non testé reste `IMPLEMENTED`, jamais `TESTED`.

## Livraison
Rapporter les chemins terminés, chemins bloqués, sources manquantes, tests et résultats exacts, risques et prochain lot. Ne jamais déclarer l'ensemble des 546 candidats terminé à partir d'un simple inventaire.
