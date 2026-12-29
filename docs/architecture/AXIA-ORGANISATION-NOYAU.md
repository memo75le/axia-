# AXIA — Organisation NOYAU (Système de travail)

**Source :** schéma Mermaid fourni par le propriétaire le 29/12/2026 (`flowchart TD`), corrigé par
lui le 29/12/2026 : le nœud sous `AXIA` est **`Système de travail - NOYAU`**, pas « QG de travail »
(la première transcription avait écrit « QG de travail - NOYAU » par erreur).
**Statut :** `SPECIFIED` — organisation de travail décrite ; aucune fonction opérationnelle n'est
déclarée par ce document.
**Nom :** NOYAU — Système de travail AXIA.

Ce document transcrit le schéma tel que le propriétaire l'a corrigé. Il ne remplace pas
l'architecture canonique (`AXIA_CANONICAL_ARCHITECTURE.md`) ni la carte des systèmes 00–55
(`AXIA_SYSTEM_MAP_00_55.md`) : il décrit la chaîne de pilotage Humain → AXIA → Système de travail
NOYAU → filiales, avec les boucles de retour vers l'orchestrateur.

## 1. Diagramme corrigé

```mermaid
flowchart TD
    H[Humain] <--> A[AXIA]
    A --> QG[Système de travail - NOYAU]
    QG --> O[Orchestrateur système + Système de travail]
    QG --> SEC[Secteur]
    QG --> ST[Système de travail]

    O --> AF[AXIA Filiale - Entité - NOYAU]
    SEC --> AF
    ST --> AF

    AF --> F1[Filiale 1 - NOYAU]
    AF --> F2[Filiale 2]
    AF --> F3[Filiale 3]
    AF --> F4[Filiale 4...]

    F1 --> SN[Sous-noyau]
    SN --> EXP[Système exploitation]
    EXP --> SYS[Système]
    SYS --> SS1[Sous-système]
    SYS --> SS2[Sous-système]
    SYS --> IAA[Système d'IA et agents]

    SS1 --> PLAT[Plateforme MP01-MP20]
    SS2 --> APP[App - apps/]
    IAA --> SERV[Service / Outil]

    PLAT --> OUT1[Sortie pour particulier]
    APP --> OUT1
    APP --> CONN[Connecteur avec App et service partenaire]
    SERV --> CONN

    %% Boucles d'orchestration / feedback
    PLAT -.-> O
    APP -.-> O
    SYS -.-> O
    F1 -.-> O
    OUT1 -.-> O
    CONN -.-> O
```

## 2. Lecture de la structure

**Chaîne descendante :**
1. `Humain` ↔ `AXIA` (aller-retour) ;
2. `AXIA` → `Système de travail - NOYAU` ;
3. le Système de travail porte trois entrées : `Orchestrateur système + Système de travail`,
   `Secteur`, `Système de travail` ;
4. les trois convergent vers `AXIA Filiale - Entité - NOYAU` ;
5. celle-ci se décompose en `Filiale 1 - NOYAU`, `Filiale 2`, `Filiale 3`, `Filiale 4...` ;
6. `Filiale 1 - NOYAU` → `Sous-noyau` → `Système exploitation` → `Système` ;
7. `Système` porte deux `Sous-système` et le `Système d'IA et agents` ;
8. les sous-systèmes mènent à `Plateforme MP01-MP20` et `App - apps/` ; la couche IA mène à
   `Service / Outil` ;
9. en bas : `Plateforme MP01-MP20` → `Sortie pour particulier` ; `App - apps/` →
   `Sortie pour particulier` et → `Connecteur avec App et service partenaire` ;
   `Service / Outil` → `Connecteur avec App et service partenaire`.

**Boucles de retour (pointillés) vers l'Orchestrateur :**
`Plateforme MP01-MP20`, `App - apps/`, `Système`, `Filiale 1 - NOYAU`,
`Sortie pour particulier`, `Connecteur avec App et service partenaire` renvoient tous vers
`Orchestrateur système + Système de travail`.

## 3. Table des nœuds

| Nœud | Lien sortant | Rôle |
|---|---|---|
| `Humain` | ↔ `AXIA` | Propriétaire / décideur ; seule autorité de validation |
| `AXIA` | `Système de travail - NOYAU` | Marque et groupe AXIA Imperium Kimia Global |
| `Système de travail - NOYAU` | Orchestrateur, Secteur, Système de travail | Système de travail NOYAU (nom corrigé — pas un « QG ») |
| `Orchestrateur système + Système de travail` | `AXIA Filiale - Entité - NOYAU` | Orchestration ; reçoit toutes les boucles de retour |
| `Secteur` | `AXIA Filiale - Entité - NOYAU` | Secteur d'activité |
| `Système de travail` | `AXIA Filiale - Entité - NOYAU` | Système de travail (nœud distinct de l'orchestrateur) |
| `AXIA Filiale - Entité - NOYAU` | Filiales 1–4 | Point d'entrée des filiales |
| `Filiale 1 - NOYAU` | `Sous-noyau` | Filiale détaillée (les autres sont `Filiale 2`, `3`, `4...`) |
| `Sous-noyau` | `Système exploitation` | Sous-noyau opérationnel |
| `Système exploitation` | `Système` | Système d'exploitation |
| `Système` | 2 `Sous-système` + `Système d'IA et agents` | Système applicatif |
| `Sous-système` (SS1) | `Plateforme MP01-MP20` | Sous-système des plateformes |
| `Sous-système` (SS2) | `App - apps/` | Sous-système des applications du dépôt |
| `Système d'IA et agents` | `Service / Outil` | Couche IA |
| `Plateforme MP01-MP20` | `Sortie pour particulier` ; retour à `O` | Les 20 plateformes |
| `App - apps/` | `Sortie pour particulier`, `Connecteur...` ; retour à `O` | Les applications du dossier `apps/` |
| `Service / Outil` | `Connecteur avec App et service partenaire` | Services exposés |
| `Sortie pour particulier` | retour à `O` | Sortie vers un client particulier |
| `Connecteur avec App et service partenaire` | retour à `O` | Connecteurs vers applications et services partenaires |

## 4. Correspondance avec l'existant

| Élément NOYAU | Équivalent documenté | Règle |
|---|---|---|
| `Plateforme MP01-MP20` | `platforms/MP01..MP20` | 20 plateformes, 4 pôles, 8 services transverses (`docs/PLATFORM-REGISTRY.md`) |
| `App - apps/` | dossier `apps/` (11 apps) | toutes vitrines ou squelettes, aucune opération réelle |
| `Système d'IA et agents` | `docs/agents/AXIA-AGENT-ROSTER.md`, `docs/agents/data-ai.md` | profils d'instructions, pas des workers |
| `Orchestrateur système` | `orchestration/runtime/engine.py`, `docs/architecture/AXIA-AGENT-HIERARCHY.md` | moteur en mémoire, pas d'actions réelles |
| `AXIA Filiale - Entité - NOYAU` | 12 entités commerciales (`docs/KIMIA-PLATFORM-WORKSPACES.md`) | à confirmer : filiale, marque ou unité interne `[À FOURNIR]` |
| `Système exploitation` / `Sous-système` | systèmes historiques 00–55 | trois nomenclatures distinctes, ne pas les confondre |
| `Connecteur avec App et service partenaire` | `docs/CONNECTORS-REGISTER.md` (PR #12) | tous en `sandbox`, `live` désactivé |

## 5. Questions ouvertes (`[À FOURNIR]`)

1. `Système de travail - NOYAU` : son périmètre exact et son responsable (`[À FOURNIR]`).
2. `Filiale 1` à `Filiale 4...` : filiales juridiquement enregistrées (pays ?) ou unités de
   travail internes ? Pièces officielles requises (gates §2).
3. `Secteur` et `Système de travail` : rôles détaillés, distincts de `docs/WORKFORCE-PLAN.md` ?
4. `Sortie pour particulier` : service rendu à un client individuel (définition, parcours) ?
5. `AXIA Filiale - Entité - NOYAU` : entité distincte des `Filiale 1..4` ou leur regroupement ?
6. Les boucles `.-> O` : feedback automatique (télémétrie, événements) ou remontée humaine ?
   Aucun mécanisme n'est implémenté à ce jour.

## 6. Statut

`SPECIFIED` — transcription du schéma corrigé par le propriétaire (« Système de travail - NOYAU »,
et non « QG de travail »). Aucune implémentation logicielle associée. Toute création de module
NOYAU suit `AGENTS.md` : une tâche = une branche = une PR, aucune donnée inventée, aucun secret.
