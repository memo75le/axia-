# AXIA — registre des coquilles et fiches de remplissage

**Objectif.** Relier chaque coquille vide ou composant seulement spécifié à une fiche de travail traçable, sans confondre documentation, prototype, code testé et service opérationnel.

## Source de vérité

- Le code, les manifestes et les fiches techniques vivent dans GitHub.
- Notion reste la source documentaire et décisionnelle; les références Notion sont conservées dans les fiches.
- Une fiche décrit ce qu'il faut construire et prouver. Elle n'est pas une preuve que le composant existe.
- Les fichiers historiques ne sont ni écrasés ni supprimés par le générateur.

## Génération exhaustive dans le dépôt

Depuis la racine du dépôt :

```bash
python3 scripts/completion/generate-filling-sheets.py
```

Le générateur parcourt les fichiers et répertoires du dépôt, repère les fichiers vides, les marqueurs de coquille et les répertoires ne contenant que des marqueurs, puis crée **une fiche unique par cible** dans `docs/completion/fiches/`. Il met à jour les deux registres générés :

- `REGISTRE-COQUILLES-VIDES.csv`
- `REGISTRE-FICHES-REMPLISSAGE.csv`

Il ignore ses propres sorties, les dépendances, les caches et les répertoires Git. Il ne modifie jamais le code source métier.

## Statuts autorisés

| Statut | Signification |
|---|---|
| EMPTY | Cible vide ou absente de contenu métier |
| SPECIFIED | Besoin décrit, implémentation non prouvée |
| IN_PROGRESS | Travail commencé, critères incomplets |
| IMPLEMENTED | Code présent, tests/validation non suffisants |
| TESTED | Tests reproductibles réussis |
| OPERATIONAL | Intégration réelle prouvée, observabilité et procédure d'exploitation disponibles |

Ne jamais passer directement de SPECIFIED à OPERATIONAL. Un README, une fiche, un mock, une réponse simulée ou un test unitaire isolé ne prouve pas l'exploitation réelle.

## Contrat minimal de chaque fiche

ID stable, chemin cible, famille, statut, source Notion exacte, date/version de source, objectif, périmètre inclus/exclu, entrées/sorties, données, API/événements, dépendances, sécurité, fichiers attendus, tests, critères d'acceptation, preuves, risques, responsable, historique.

## Garde-fous

- Aucun secret, identifiant privé, clé API ou mot de passe dans les fiches.
- Les opérations de finance, KYC, identité, santé et droit nécessitent contrôles humains et conformité adaptés.
- Les algorithmes cryptographiques « simulés » ne doivent jamais être décrits comme sécurité réelle.
- Les routes, systèmes, algorithmes et couches non identifiés restent explicitement UNMAPPED.
- Les décomptes issus de Notion sont des revendications de source tant qu'ils ne sont pas rapprochés d'un inventaire vérifiable.

## Exécution et revue

Le générateur doit être exécuté dans un clone complet du dépôt. Après génération : examiner le CSV, attribuer les responsables, ordonner les dépendances, implémenter par lots, lancer les tests, joindre les preuves et faire une revue humaine. Aucun merge ni déploiement n'est déclenché par ce mécanisme.
