# AXIA — Manifeste des sources importées

**Version :** 0.3 — 21 décembre 2026

## Source 001 — Arborescence historique

| Champ | Valeur |
|---|---|
| Nom original | `Arborescence AXIA_IMPERIUM_KIMIA_GLOBAL(1).txt` |
| Emplacement source | Bibliothèque de fichiers de l'utilisateur |
| Date de création source | 13 décembre 2026 |
| Taille | 63 954 octets ; 1 318 lignes |
| Chemin GitHub | `A_IMPORTS/Arborescence AXIA_IMPERIUM_KIMIA_GLOBAL(1).txt` |
| SHA-256 source | `2fbcdfcae6ceb5154e83d6d498567e0b20c6d6c6a31fb2728c4a4c4e80bc0874` |
| Git blob SHA-1 | `c1cc4823ad339facc3525f054065d8ffe7851d5e` |
| État | Importée ; empreinte Git blob identique à la source matérialisée. |

## Source 002 — Dossier technique de développement

| Champ | Valeur |
|---|---|
| Nom original | `AXIA_DOSSIER_TECHNIQUE_DEV.txt` |
| Emplacement source | Bibliothèque de fichiers de l'utilisateur |
| Date de création source | 14 décembre 2026 |
| Taille | 55 716 octets ; 955 lignes |
| Chemin GitHub | `A_IMPORTS/AXIA_DOSSIER_TECHNIQUE_DEV.txt` |
| SHA-256 source | `463adcdf7f6d9f23777d26ae5a76dd3d927ba603889c5d506c2c7f7eb6e080ca` |
| Git blob SHA-1 | `42ba57d3773f018212d1942e9010ad17b12945b3` |
| État | Importée ; empreinte Git blob identique à la source matérialisée. |

Une seconde copie de même taille, `AXIA_DOSSIER_TECHNIQUE_DEV(1).txt`, a la même empreinte SHA-256 et le même Git blob SHA-1. Une seule copie canonique est conservée dans `A_IMPORTS/`. Le document `docs/source-of-truth/AXIA_DOSSIER_TECHNIQUE_DEV.md` sur `main` contient le même texte extrait, mais l'original brut a une fin de fichier distincte ; le `.txt` est conservé séparément pour préserver l'archive exacte.

## Source 003 — Prototype historique AXIA Console

| Champ | Valeur |
|---|---|
| Nom original | `AXIA Console — Projet Complet (1).txt` |
| Emplacement source | Bibliothèque de fichiers de l'utilisateur |
| Date de création source | 18 décembre 2026 |
| Taille | 48 785 octets ; 884 lignes |
| Chemin GitHub | `A_IMPORTS/AXIA Console — Projet Complet (1).txt` |
| SHA-256 source | `fa99c26034c15ac293d569a87afeaaa9ede71a233259385fc2f06516d9d6df4f` |
| Git blob SHA-1 | `e510151c8e718346589cfe904c601c38a579cef4` |
| État | Importée ; empreinte Git blob identique à la source matérialisée. |

Ce fichier est conservé comme prototype historique. Il contient des références à 22 plateformes et 74 applications ; il ne doit pas remplacer la nomenclature canonique actuelle de 20 plateformes MP01–MP20. Il est distinct du fichier actif `apps/axia-console/index.html` sur `main`.

## Source 004 — Méga fichier code et plateformes

| Champ | Valeur |
|---|---|
| Nom original | `AXIA_MEGA_CODE_NOTION.txt` |
| Emplacement source | Bibliothèque de fichiers de l'utilisateur |
| Date de création source | 18 décembre 2026 |
| Taille | 282 776 octets ; 6 830 lignes |
| Chemin GitHub | `AXIA_IMPERIUM_KIMIA_GLOBAL/12_DOCUMENTATION/legacy/source/AXIA_MEGA_CODE_NOTION.txt` sur `main` |
| SHA-256 source | `bba9d49e9e3a84c4211afe889b2a8cb09c713ef78743185e18f76556dad6c35d` |
| Git blob SHA-1 | `cdc509c6eafd72765b0d177a792191d93d932a91` |
| État | Déjà présent sur `main` ; empreinte Git blob identique à la source matérialisée. |

## Méthode de contrôle

- Les fichiers sources ont été matérialisés sous forme d'octets bruts.
- SHA-256 calculé sur les octets d'origine.
- Git blob SHA-1 calculé sur l'enveloppe Git `blob {taille}\0{contenu}`.
- Les empreintes Git blob retournées par GitHub correspondent aux empreintes calculées sur les sources brutes.
- Les originaux restent conservés dans la bibliothèque ; les imports GitHub sont des copies versionnées, pas des remplacements des originaux.

## Limites et sources suivantes attendues

Ces archives décrivent des structures et des propositions ; elles ne prouvent pas que tous les fichiers, API ou modules sont implémentés, testés ou déployés.

- Exports des quelque 300 simulations.
- Inventaire des quelque 7 000 chemins API.
- Archives `setup_part_01` à `setup_part_12` V5.
- `AXIA_SITES_NORME_5.zip`.
