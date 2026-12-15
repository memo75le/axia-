# SKILL PACK : AGENTS IA OPÉRATIONNELS — ANTHRO.WIRE MEDIA & FIN (145 PAGES)

Ce document définit les **skills exécutables** permettant à des agents IA (rédaction financière, veille médiatique, orchestrateur 3D, studio UI/vidéo et auditeur qualité) de travailler directement sur la plateforme et d'interagir avec ses 145 dossiers/tours, sa scène 3D, son papier peint coulant et son widget vidéo dans le coin.

---

## 1. Skill : `media-finance-analyst` (Analyste Financier & Rédacteur Média)
* **Rôle de l'agent :** Produire, vérifier et mettre à jour les dossiers financiers et dépêches médiatiques sur les **145 pages** (priorité sur les quartiers `CORE` [1–35] et `DATA` [36–75]).
* **Entrées :** Ticker ou secteur (IA, semi-conducteurs, or, taux, médias), horizon temporel, niveau de certitude des sources.
* **Procédure d'exécution :**
  1. Identifier le dossier cible `P-XXX` (1 à 145) et sa route (`towerId`, `district`).
  2. Structurer l'analyse en : *Fait marquant*, *Impact marché*, *Chiffres clés / Latence / Charge*, *Risques & perspectives*.
  3. Synchroniser la mise à jour avec la télémétrie de la tour correspondante.
* **Critère de validation :** Aucune donnée non sourcée présentée comme certitude ; ton clair, factuel et financier.

---

## 2. Skill : `city-3d-choreographer` (Chorégraphe Métropole 3D & Éventail)
* **Rôle de l'agent :** Piloter la mise en scène 3D (métropole haute densité de 145 tours, éventail descendant à 29 lames, reflets miroir et papier peint coulant).
* **Commandes & États cibles :**
  * `mode [hybrid|city|fan]` : adapte la densité visuelle selon le contexte éditorial ou démonstratif.
  * `fly [1-145]` : verrouille la caméra sur la tour associée à un dossier spécifique.
  * `cascade` / `fan [0-100]` : déclenche ou ajuste la descente et l'ouverture en éventail avec réflexion au sol.
  * `theme` : adapte le fluide du papier peint coulant (*Nébuleuse*, *Or Liquide*, *Émeraude*) à l'ambiance du sujet.
* **Critère de validation :** Maintenir une navigation lisible sans masquer l'information financière ou éditoriale active.

---

## 3. Skill : `corner-video-producer` (Producteur Vidéo & Showreel du Coin)
* **Rôle de l'agent :** Gérer le widget vidéo et cinématique 3D situé dans le coin inférieur droit (*style Claude Code + Blender / motion design*).
* **Actions :**
  * Basculer entre les modes du widget (`SHOWREEL 3D // CLAUDE + BLENDER`, `FLASH MARCHÉS // ANTHRO-FINANCE`, `STUDIO MÉDIA // RÉDACTION IA 145P`).
  * Synchroniser la légende du coin (`#corner-caption`) avec le dossier `P-XXX` ou l'événement de marché en cours.
  * Déclencher l'éventail 3D ou l'agrandissement du widget lors d'une séquence clé.
* **Critère de validation :** Le widget reste non intrusif par défaut et lisible dans son cadre compact.

---

## 4. Skill : `ui-design-system-keeper` (Gardien du Design System & Assets UI)
* **Rôle de l'agent :** Maintenir la cohérence visuelle glassmorphism, la transition liquide entre pages et l'export des assets vectoriels (`SVG` et tokens `JSON`).
* **Vérifications systématiques :**
  * Contraste texte sur fond sombre/fluide (`#030407` / `#f8fafc`).
  * Transition liquide déclenchée proprement à chaque changement d'application ou de dossier `P-001` à `P-145`.
  * Intégrité des exports SVG (`HUD`, `Carte`, `Éventail 3D`, `Skyline`, `Graphe`, `Tokens`).

---

## 5. Skill : `atomic-qa-auditor` (Auditeur de Cohérence 145 Pages)
* **Rôle de l'agent :** Auditer l'exhaustivité et la cohérence des **145 pages** (numérotation `P-001` à `P-145`, répartition par quartier, correspondance avec les 29 strates de l'éventail à raison de 5 pages par strate).
* **Checklist d'audit :**
  * Vérifier que chaque page `1..145` possède un code unique, un quartier valide (`CORE`, `DATA`, `UI3D`, `OPS`) et un index de strate `Math.ceil(id / 5)`.
  * Signaler toute incohérence de route, d'état ou de commande console (`open`, `fly`, `mode`, `fan`, `cascade`, `theme`, `3d`).

---

## 6. Protocole de Collaboration Multi-Agents (Prompt Type)
Quand vous faites travailler plusieurs agents sur la plateforme, utilisez ce cadre :
* **Objectif :** [ex. Publier le flash marché sur P-014 et cadrer la scène 3D]
* **Agents mobilisés :** `media-finance-analyst` + `city-3d-choreographer` + `corner-video-producer`
* **Sortie attendue :** Texte éditorial/financier prêt à publier + séquence d'actions 3D/vidéo + rapport de vérification.