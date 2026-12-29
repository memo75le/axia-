# AXIA — Organisation NOWAU (QG de travail)

**Source :** schéma fourni par le propriétaire le 29/12/2026 (capture « Code | Diagramme »).
**Statut :** `SPECIFIED` — organisation de travail décrite ; aucune fonction opérationnelle n'est
déclarée par ce document.
**Nom de code :** NOWAU (QG de travail AXIA).

Ce document est la transcription fidèle du schéma. Il ne remplace pas l'architecture canonique
(`AXIA_CANONICAL_ARCHITECTURE.md`) ni la carte des 56 systèmes historiques
(`AXIA_SYSTEM_MAP_00_55.md`) : il décrit la chaîne de pilotage Humain → AXIA → NOWAU → filiales.

## 1. Chaîne de pilotage (de haut en bas)

```text
Humain
  └── AXIA
        └── QG de travail - NOWAU
              ├── Secteur
              ├── Système de travail
              └── Orchestrateur système + Système de travail
                    ├── AXIA Filiale - Bénin - NOWAU
                    │     ├── Pilot 2
                    │     ├── Pilot 3
                    │     └── Pilot 4
                    └── Pilot 1 - NOWAU
                          └── Sous-système
                                └── Système exploitation
                                      └── Système
                                            ├── Sous-système
                                            │     ├── App - reparé
                                            │     └── Sortie pour particularité
                                            ├── Sous-système → Plateforme MP01-MP20
                                            └── Système d'IA et agents → Service / Outil
                                                  └── Connecteur vers App et service partenaire
```

## 2. Nœuds et liens du schéma

| Nœud | Parent dans le schéma | Rôle déduit (à confirmer) |
|---|---|---|
| **Humain** | — | Propriétaire / décideur, seule autorité de validation |
| **AXIA** | Humain | Marque et groupe (AXIA Imperium Kimia Global) |
| **QG de travail - NOWAU** | AXIA | Quartier général de travail, point de départ de l'organisation NOWAU |
| **Secteur** | QG de travail - NOWAU | Secteur d'activité rattaché au QG |
| **Système de travail** | QG de travail - NOWAU | Système de travail du QG |
| **Orchestrateur système + Système de travail** | QG de travail - NOWAU | Orchestrateur du système et du travail |
| **AXIA Filiale - Bénin - NOWAU** | Orchestrateur système + Système de travail | Filiale au Bénin du dispositif NOWAU |
| **Pilot 2** | AXIA Filiale - Bénin - NOWAU | Pilot niveau 2 |
| **Pilot 3** | AXIA Filiale - Bénin - NOWAU | Pilot niveau 3 |
| **Pilot 4** | AXIA Filiale - Bénin - NOWAU | Pilot niveau 4 |
| **Pilot 1 - NOWAU** | Orchestrateur système + Système de travail | Pilot niveau 1 (racine de la chaîne technique) |
| **Sous-système** | Pilot 1 - NOWAU | Sous-système interne |
| **Système exploitation** | Sous-système | Système d'exploitation |
| **Système** | Système exploitation | Système applicatif |
| **Sous-système** | Système | Sous-système applicatif |
| **App - reparé** | Sous-système | Application réparée / remise en état |
| **Sortie pour particularité** | Sous-système | Sortie pour un particulier (client individuel) |
| **Sous-système** | Système | Sous-système relié aux plateformes |
| **Plateforme MP01-MP20** | Sous-système | Les 20 plateformes AXIA (voir `platforms/README.md`) |
| **Système d'IA et agents** | Système exploitation / Système | Couche IA et agents |
| **Service / Outil** | Système d'IA et agents | Service ou outil exposé |
| **Connecteur vers App et service partenaire** | Service / Outil | Connecteur vers applications et services partenaires |

## 3. Lecture de la structure

- **Deux branches sous le QG** : le couple `Secteur` / `Système de travail` (niveau organisationnel)
  et l'`Orchestrateur système + Système de travail` (niveau opérationnel).
- **L'orchestrateur porte la filiale Bénin** (`AXIA Filiale - Bénin - NOWAU`) avec ses trois
  pilots `Pilot 2`, `Pilot 3`, `Pilot 4`, et `Pilot 1 - NOWAU` qui ouvre la chaîne technique.
- **La chaîne technique descend jusqu'aux plateformes MP01–MP20**, la couche `Système d'IA et
  agents` et les connecteurs partenaires.
- **`Humain` est la seule autorité** au sommet : aucune décision d'automatisation ne doit
  remonter autrement (aligné sur `AGENTS.md`).

## 4. Correspondance avec les documents existants (à valider)

| Élément NOWAU | Équivalent documenté | Règle |
|---|---|---|
| `Plateforme MP01-MP20` | `platforms/MP01..MP20` | 20 plateformes, 4 pôles, 8 services transverses |
| `Système exploitation` / `Sous-système` | Systèmes historiques 00–55 | ne pas confondre les numérotations |
| `Système d'IA et agents` | `docs/agents/AXIA-AGENT-ROSTER.md`, `docs/agents/data-ai.md` | profils d'instructions, pas des workers |
| `Orchestrateur système` | `orchestration/runtime/engine.py`, `docs/architecture/AXIA-AGENT-HIERARCHY.md` | moteur en mémoire, pas d'actions réelles |
| `AXIA Filiale - Bénin - NOWAU` | 12 entités commerciales (`docs/KIMIA-PLATFORM-WORKSPACES.md`) | à confirmer : filiale ou marque/unité interne `[À FOURNIR]` |

## 5. Questions ouvertes (`[À FOURNIR]`)

1. `NOWAU` est-il le nom officiel du QG de travail (ou un nom de code) ? Faut-il l'ajouter au
   registre des 12 entités commerciales ?
2. `AXIA Filiale - Bénin` : société juridiquement enregistrée au Bénin ou unité interne ?
   Pièces officielles requises (gates §2).
3. `Pilot 1` à `Pilot 4` : rôles humains, agents IA, ou niveaux d'orchestration logicielle ?
4. `App - reparé` et `Sortie pour particularité` : désignent-ils une application réparée par
   AXIA et une sortie pour client particulier ?
5. Faut-il créer une table `NOWAU` dans le registre des systèmes ou l'ajouter à
   `docs/ECOSYSTEM-ARCHITECTURE.md` ?

## 6. Statut

`SPECIFIED` — schéma transcrit, aucune implémentation logicielle associée. Toute création de
modules NOWAU doit suivre `AGENTS.md` : une tâche = une branche = une PR, aucune donnée inventée.
