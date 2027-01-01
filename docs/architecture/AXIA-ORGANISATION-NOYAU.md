# AXIA — Organisation NOYAU (Système de travail)

**Source :** diagramme Mermaid fourni par le propriétaire le 29/12/2026 (`flowchart TD`).
**Nom du nœud sous AXIA :** `Système de travail - NOYAU` (correction du propriétaire, 29/12/2026).
**Statut :** `SPECIFIED` — transcription du diagramme, sans interprétation ni fonction déclarée.

Ce document reproduit le diagramme tel que le propriétaire l'a écrit. Il ne remplace ni
`AXIA_CANONICAL_ARCHITECTURE.md` ni `AXIA_SYSTEM_MAP_00_55.md`.

## 1. Diagramme source

```mermaid
flowchart TD
    H[Humain] <--> A[AXIA]
    A --> WT[Système de travail - NOYAU]
    WT --> O[Orchestrateur système + Système de travail]
    WT --> SEC[Secteur]
    WT --> ST[Système de travail]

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

## 2. Nœuds et liens (lecture littérale du diagramme)

| Nœud | Parents | Enfants |
|---|---|---|
| `Humain` | — (lien bidirectionnel avec `AXIA`) | `AXIA` |
| `AXIA` | `Humain` | `Système de travail - NOYAU` |
| `Système de travail - NOYAU` | `AXIA` | `Orchestrateur système + Système de travail`, `Secteur`, `Système de travail` |
| `Orchestrateur système + Système de travail` | `Système de travail - NOYAU` ; reçoit les pointillés de `PLAT`, `APP`, `SYS`, `F1`, `OUT1`, `CONN` | `AXIA Filiale - Entité - NOYAU` |
| `Secteur` | `Système de travail - NOYAU` | `AXIA Filiale - Entité - NOYAU` |
| `Système de travail` | `Système de travail - NOYAU` | `AXIA Filiale - Entité - NOYAU` |
| `AXIA Filiale - Entité - NOYAU` | `Orchestrateur`, `Secteur`, `Système de travail` | `Filiale 1 - NOYAU`, `Filiale 2`, `Filiale 3`, `Filiale 4...` |
| `Filiale 1 - NOYAU` | `AXIA Filiale - Entité - NOYAU` | `Sous-noyau` ; pointillé vers `O` |
| `Filiale 2`, `Filiale 3`, `Filiale 4...` | `AXIA Filiale - Entité - NOYAU` | — |
| `Sous-noyau` | `Filiale 1 - NOYAU` | `Système exploitation` |
| `Système exploitation` | `Sous-noyau` | `Système` |
| `Système` | `Système exploitation` | `Sous-système` (SS1), `Sous-système` (SS2), `Système d'IA et agents` ; pointillé vers `O` |
| `Sous-système` (SS1) | `Système` | `Plateforme MP01-MP20` |
| `Sous-système` (SS2) | `Système` | `App - apps/` |
| `Système d'IA et agents` | `Système` | `Service / Outil` |
| `Plateforme MP01-MP20` | `Sous-système` (SS1) | `Sortie pour particulier` ; pointillé vers `O` |
| `App - apps/` | `Sous-système` (SS2) | `Sortie pour particulier`, `Connecteur avec App et service partenaire` ; pointillé vers `O` |
| `Service / Outil` | `Système d'IA et agents` | `Connecteur avec App et service partenaire` |
| `Sortie pour particulier` | `Plateforme MP01-MP20`, `App - apps/` | pointillé vers `O` |
| `Connecteur avec App et service partenaire` | `App - apps/`, `Service / Outil` | pointillé vers `O` |

## 3. Points à préciser (`[À FOURNIR]`)

1. `Filiale 1` à `Filiale 4...` : statut (filiale, marque, unité interne).
2. `Secteur` / `Système de travail` : rôle de chacun.
3. `Sortie pour particulier` et `Connecteur avec App et service partenaire` : définition.
4. Les pointillés `.-> O` : nature du retour (événement, remontée).

## 4. Statut

`SPECIFIED` — transcription du diagramme du propriétaire. Aucune implémentation logicielle liée.
