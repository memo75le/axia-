# AXIA — coquilles instanciées selon le référentiel du propriétaire

Ce répertoire applique littéralement les volumes du fichier de référence : N0=1, N1=27, N2=27, N3=540, N4=2700, N5=135 emplacements actifs simultanés, soit 3430 emplacements au total.

- N1 réutilise les 27 profils d'orchestrateurs déjà présents dans .github/agents/.
- N2 possède exactement 27 fichiers distincts, un par IA N1.
- Chaque N2 réserve 20 sous-agents N3.
- Chaque N3 réserve 5 sous-agents N4, soit 100 N4 par N2.
- Chaque N2 réserve 5 emplacements N5 actifs, soit 135 au total.
- Les intitulés N3/N4 restent volontairement non renseignés jusqu'au mapping sourcé ISCO-08 / ESCO / O*NET / ROME.
- Les N5 sont des emplacements d'activation temporaires, pas des compétences inventées.

Tous les fichiers sont des coquilles documentaires SCAFFOLD_ONLY. Aucun runtime ni modèle n'est connecté.
