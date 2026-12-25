# AXIA — Primitives du runtime KIMIA

Date: 25 décembre 2026  
Branche: `work/axia-runtime-primitives-v1`

## Objet

Cette tranche remplace plusieurs fichiers vides du système historique 01 par des adaptateurs vers le runtime canonique et ajoute des primitives testables au backend. Elle ne transforme pas AXIA en système d'exploitation généraliste.

## Implémenté

- Ordonnanceur local à priorité, FIFO à priorité égale, capacité bornée, annulation et détection des identifiants en double.
- Gestionnaire de processus logiques avec transitions d'état explicites. Il ne crée pas de processus Linux/Windows.
- Bus de messagerie local avec enveloppes validées, payload JSON-compatible et boîtes aux lettres bornées. Il n'est ni distribué ni persistant.
- Watchdog déterministe par heartbeat, piloté par l'appelant. Aucun thread de surveillance n'est lancé.
- Adaptateurs de l'arborescence historique 01 vers les implémentations canoniques du backend.
- Tests unitaires dédiés dans `backend/tests/test_runtime_primitives.py`.

## Fichiers historiques renseignés

- `01_SYSTEME_EXPLOITATION/1.1_KERNEL/noyau.py`
- `01_SYSTEME_EXPLOITATION/1.1_KERNEL/ordonnanceur.py`
- `01_SYSTEME_EXPLOITATION/1.1_KERNEL/processus.py`
- `01_SYSTEME_EXPLOITATION/1.1_KERNEL/ipc.py`
- `01_SYSTEME_EXPLOITATION/1.1_KERNEL/watchdog.py`
- `01_SYSTEME_EXPLOITATION/1.1_KERNEL/signaux.py`
- `01_SYSTEME_EXPLOITATION/1.2_NEURONES_AGENTS/base.py`
- `01_SYSTEME_EXPLOITATION/1.2_NEURONES_AGENTS/registre.py`

## Limites

Statut: IMPLEMENTED — TESTS À EXÉCUTER SUR CI.

Ces primitives sont en mémoire, mono-processus et sans persistance. Elles ne fournissent pas encore d'exécution distribuée, de workers autonomes, d'isolation de code, de mémoire vectorielle, de modèle LLM ou d'orchestration Hermes. Les agents du catalogue restent des descriptions tant qu'un runtime d'exécution autorisé n'est pas branché.

Sur `main` au commit de base `1276c453502193ef35ebae5aade9c05f5d5242b6`, 694 fichiers de taille nulle ont été observés: 138 `.gitkeep` et 556 autres fichiers. Cette tranche en traite une sélection de fondation; les autres doivent être rapprochés de leurs sources avant toute implémentation automatique.
