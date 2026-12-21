# Arborescence technique AXIA

Ce document décrit l'organisation cible du monorepo AXIA. Les espaces publics, les outils internes, les services partagés et les 20 plateformes sont séparés pour éviter les dépendances circulaires.

## Responsabilités
- apps/ contient les interfaces et applications livrables.
- services/ contient les API et traitements backend mutualisés.
- platforms/ contient les modules propres à MP01–MP20.
- packages/ contient les bibliothèques réutilisables.
- database/ contient migrations, seeds et contrats de données.
- infra/ contient les environnements et déploiements.
- security/ et observability/ regroupent les contrôles transversaux.
- docs/ contient les décisions techniques et guides du dépôt.
- Chaque composant doit avoir des tests, une documentation et un statut de maturité.

## État
**Structure initiale — à implémenter et valider.** Ce dossier ne signifie pas que le service est déjà opérationnel.
