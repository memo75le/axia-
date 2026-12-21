# A — Imports et sources AXIA

Cette zone reçoit les sources originales d'architecture, les archives, les inventaires, les exports de simulations et les documents de référence.

## Règles
- Importer les sources originales sans les réécrire.
- Conserver version, date, provenance, taille et empreinte SHA-256 de chaque archive.
- Ne pas transformer une simulation en spécification validée.
- Les éléments manquants sont marqués **[À FOURNIR]**.
- Ne générer aucune route à partir d'une simulation tant que sa source, son statut et ses règles métier ne sont pas validés.

## Imports reçus

- `Arborescence AXIA_IMPERIUM_KIMIA_GLOBAL(1).txt` — source originale importée sans modification dans `A_IMPORTS/`.
  - Taille : 63 954 octets ; 1 318 lignes.
  - SHA-256 : `2fbcdfcae6ceb5154e83d6d498567e0b20c6d6c6a31fb2728c4a4c4e80bc0874`.
  - Git blob SHA-1 : `c1cc4823ad339facc3525f054065d8ffe7851d5e`.
- `AXIA_DOSSIER_TECHNIQUE_DEV.txt` — source originale importée sans modification dans `A_IMPORTS/`.
  - Taille : 55 716 octets ; 955 lignes.
  - SHA-256 : `463adcdf7f6d9f23777d26ae5a76dd3d927ba603889c5d506c2c7f7eb6e080ca`.
  - Git blob SHA-1 : `42ba57d3773f018212d1942e9010ad17b12945b3`.
  - Une seconde copie nommée `AXIA_DOSSIER_TECHNIQUE_DEV(1).txt` existe dans la bibliothèque avec la même empreinte ; une seule copie canonique est conservée dans Git.
- `AXIA Console — Projet Complet (1).txt` — prototype de console historique importé sans modification dans `A_IMPORTS/` ; il reste une archive de conception, pas le catalogue canonique actuel.
  - Taille : 48 785 octets ; 884 lignes.
  - SHA-256 : `fa99c26034c15ac293d569a87afeaaa9ede71a233259385fc2f06516d9d6df4f`.
  - Git blob SHA-1 : `e510151c8e718346589cfe904c601c38a579cef4`.
  - Le prototype évoque 4 pôles, 22 plateformes et 74 applications ; la référence canonique actuelle reste MP01–MP20 et trois espaces principaux. Il ne remplace pas `apps/axia-console/index.html`.
- `AXIA_MEGA_CODE_NOTION.txt` — source déjà présente dans `AXIA_IMPERIUM_KIMIA_GLOBAL/12_DOCUMENTATION/legacy/source/` sur `main`, vérifiée identique à l'original.
  - Taille : 282 776 octets ; 6 830 lignes.
  - SHA-256 : `bba9d49e9e3a84c4211afe889b2a8cb09c713ef78743185e18f76556dad6c35d`.
  - Git blob SHA-1 : `cdc509c6eafd72765b0d177a792191d93d932a91`.

Voir [SOURCE_MANIFEST.md](./SOURCE_MANIFEST.md) pour les détails de provenance et de contrôle d'intégrité.

## Imports encore attendus

- **[À FOURNIR]** Exports des quelque 300 simulations d'arborescence.
- **[À FOURNIR]** Inventaire brut et vérifiable des quelque 7 000 chemins API annoncés.
- **[À FOURNIR]** Archives `setup_part_01` à `setup_part_12` V5.
- **[À FOURNIR]** `AXIA_SITES_NORME_5.zip`.
- **[À VALIDER]** Inventaire canonique des services et domaines, en rapprochant le registre Notion, les documents historiques et les branches GitHub.

La présence d'une arborescence ne prouve pas que tous les fichiers listés existent, que les modules sont codés, que les API fonctionnent ou que les services sont déployés. Les fichiers générés avec TODO ou placeholders restent des squelettes à remplir et à tester.
