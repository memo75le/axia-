# AXIA — Extrait de contexte projet

> Source : AXIA_INTEGRAL.txt fourni par la fondatrice.
> Extrait des notes AXIA utiles au développement. L'export brut des conversations et les données personnelles sans utilité technique ne sont pas copiés dans le dépôt.
> En cas de divergence entre notes historiques et décisions techniques, appliquer le dossier technique daté du 14 décembre 2026 et documenter toute divergence.

PARTIE 3 — NOTES DE MÉMOIRE SUR AXIA (telles quelles)
------------------------------------------------------------------------------
=== NOTE : axia (projet Axia) ===
name: axia
description: Projet Axia (AXIA IMPERIUM KIMIA GLOBAL) — pays d'ancrage Congo-Brazzaville, remplissage des scripts d'arborescence V5
aliases: [AXIA, KIMIA, axia imperium]

- Le projet est basé au Congo (Brazzaville) : « on est au Congo »
- Arborescence V5.1 reçue : 4 blocs (A imports, B backend 43 domaines, C frontend, D infrastructure) ; a répondu « Pas donné » (ne pas présenter les fichiers pendant le travail)
- Veut un environnement de travail type « AXIA Lab » : services réels (MTN, Orange, Wave, banque, cartes Visa, GPU) préparés et accessibles ici via simulateurs, avec bascule vers le réel
- Veut aussi : documents Word d'installation HSM Thales / seL4 / datacenters, dossier certification EAL6+ (financement en cours), planning IA open source avec poids du modèle et agents IA
- Dit que le service bancaire est déjà ok en totalité (déjà en place de son côté)
- Objectif : tout en réel et fonctionnel pour janvier 2027
- Au début AXIA n'est pas une banque ; gamme de produits : KimiaPay (app de paiement), Kimia Pro Trading, carte bancaire, Axia, Kimia Bizness, Kimia Trad, et autres services
- Décision : découper les services de l'application unique pour les répartir sur 5 applications ; a envoyé un index.html « AXIA ULTRA PRO » (menu Investir, Micro Finance, Bourse, Trading, Community ; tiroir Compte, Finance, Outils, Sécurité)
- Ajoute une application « Kimia Bank virtuel » (banque virtuelle) à la gamme
- Travail en cours avec Claude : remplir les fichiers vides générés par les scripts d'arborescence V5 (setup_part_01 à 12), livraison à la fin seulement
- Demande le prototype « AXIA OS Pilot » (PC + téléphone) : bureau, menu Démarrer, module Pilotage, comptes créés par les RH, zones de travail, bouton LANCER réservé à la haute autorité, « pas de simulation » ; pilote prévu en janvier 2027
- Cadre du pilote : 2026 = année de préparation, enveloppe 600 M FCFA (≈1 M USD), surplus max 30 % (pilote 780 M FCFA) réparti en contrats 20 %, publicité 15 %, fonds de secours 20 %, fonds 15 %, salaires 3 mois 20 %, marketing 10 % ; pas de lancement avant janvier 2027 ; hors pilote = siège pays en ligne
- Structure cible : 1 holding + 6 filiales principales + 1-2 sous-filiales (8-9 entités), 1 agrément par filiale ; statuts visés EME / Établissement de Paiement (BEAC + COBAC, capital minimum 500 M FCFA), micro-assurance CIMA (capital 500 M FCFA), partenaires en modèle distributeur ; licences = dossier par service et par pays (600-900 documents)
- Fiscalité et règles : IS 30 %, TVA 18 %, taxes mobile money 0,2-5 %, charge fiscale globale 30-50 % du CA ; matrice fiscale par pays client à constituer (B2C/B2B) ; consigne « pas de simulation », LANCER étape par étape réservé à la haute autorité
- Autres chantiers : AXIA Collab (MVP 6 semaines, React/Node.js/PostgreSQL/Socket.IO/Docker), plan Figma (12 pages, 50+ écrans, 200+ icônes), APK à recompiler (Capacitor/Cordova/PWABuilder), ideas_bank.json de 200 idées
- A écrit « Kimiapay — Sous projet » (KimiaPay désigné comme sous-projet d'Axia, sans autre détail pour l'instant)
- KimiaPay : l'illustration encre/portefeuille (signature « APG ») est faite pour les écrans d'erreur (erreur de connexion, compte bloqué, autres problèmes), pas pour l'icône de l'app ; a envoyé ~45 maquettes (clair, noir et or) et 5 variantes de logo (globe doré, « APG »)
- KimiaPay « by AXIA UI » : a envoyé 5 fiches techniques (moteur de taux AXIA en XAF, Canal AXIA à 3 niveaux, registre Mobile Money panafricain, code React Native / Node) ; design system noir/bleu/or (#0E0E10, #1B2230, #D4A62A ; pour les sites web, pas de fond noir : fond clair) ; frais de transfert 1 % (min 100, max 5 000 XAF) ; 20 cartes virtuelles et 300 fonds d'écran dessinés
- KimiaPay : veut du réel (pas de simulation), PawaPay et autres opérateurs branchés ; un seul dossier « arborescence spécial KimiaPay » rangé aux chemins de l'arborescence entreprise (sans livrer l'arborescence entreprise) ; a aussi envoyé « Patrol Mesh » et « Value Engine » (capture de fuites de valeur, breakage, spread FX)
- A envoyé les specs d'AFRI-K Shop (marketplace vente/revente, 3 apps : Simple, Pro, Admin ; V2 cross-border Afrique ↔ Monde avec flux local, export et diaspora ; schéma d'écrans atomique et navigation) et cite « KimiaPay » et « AFRI-K Shop » comme les deux apps à designer avec Canva
- Documents entreprise Axia : périmètre pas seulement le Congo (multi-pays) ; fera valider les documents par un avocat plus tard ; veut avancer sur les contrats et autres documents ; a demandé l'arborescence des documents entreprise
- Organisation voulue pour Axia, sur le modèle d'Anthropic (anthropic.com, support, docs/dev, plateforme, app) : pour chaque produit (ex. Kimia Bank virtuel) = apps + sites (vitrine, support, etc.) + plateforme + filiale ; l'arborescence à 55 blocs ne contient pas les plateformes ni les filiales, elle est à compléter
- Norme de sites choisie : modèle « N Services » à 5 sites par service (vitrine, boutique, app, support, média) avec sélecteur commun en en-tête ; à appliquer à Axia banque, KimiaPay et aux autres services
- Les filiales, les applications et les services (trad, investissement, autres) doivent être complétés dans l'arborescence : il trouve que le travail n'avait pas été terminé
- Liste des filiales : IMNA Services (services mobilier et immobilier) ; A-I Kimia Solar ; AXIA IA ; Africa Services Juridiques (ASJ) ; AXIA Investissements ; Africa Développement AXIA (éducation, formation, copilotage de projets, aide) ; AXIA Dev Technologie (ADT : intermédiaire/courtier le temps de développer les secteurs médical et pharmacie, avec une sous-branche recherche en biologie et nouvelles sources de carburant)
- Liste des départements / domaines métier voulus : recherche et développement ; RH ; assistance et secrétariat ; business, stratégie, économie et autres ; commercial et achats ; communication ; droit ; opération, exploitation et recherche et autres ; finance ; banque ; investissement ; Kimia Science (domaine) ; qualité, hygiène, sécurité, environnement et laboratoire ; information et documentation ; inspection et maintenance ; logistique ; Kimia Technologie (IA et autres) ; projet ; AXIA Investissement
- « Kimia IA » et « AXIA IA » désignent la même filiale ; AXIA IA est conçue comme l'équivalent d'Anthropic pour Axia
- Les IA d'Axia sont des modèles pour ses propres services et filiales, pas vendues comme apps/services IA (pas de concurrence) ; principe : coder simple et limiter les multiples ; s'inspirer des géants mondiaux sans copier
- Vision IA d'Axia : l'Afrique (PME, médias, institutions financières, entreprises africaines), sans concurrence avec les géants mondiaux de l'IA ; le reste d'Axia vise le monde
- Stratégie IA : se concentrer sur l'Afrique pendant 5 ans, puis ouvrir au monde ; veut rattraper Google, Anthropic, GPT et la Chine
- Idée : étudier les logiciels IA open source (bibliothèques libres), les comprendre et en refaire des parties propres à Axia
- Objectif IA : être le meilleur d'Afrique dès l'ouverture, au niveau au moins égal aux modèles précédents de Claude
- Méthode IA (FMV) : réécrire et améliorer le code libre ligne par ligne, l'injecter dans son Noyau, créer de nouvelles IA inspirées des autres, fusionner les parties communes dans un nouveau Noyau, puis améliorer pour obtenir « son IA »
- Plan IA : l'IA finale sert à générer 4 IA temporaires utilisées pendant 2 ans ; en parallèle, étudier l'IA finale pour créer sa propre IA
- L'IA étudiée sera la méga-fusion des IA open source, pour synthétiser de nouvelles IA ; elle évoluera avec des chercheurs à recruter qui créeront de nouvelles choses et techniques
- L'IA méga-fusion (mélange de plusieurs licences) reste à usage interne, pas publique : c'est le sujet d'étude, le « point zéro »
- Plan Sandra : Zéro (multi-licences, inexploitable commercialement) est étudié, puis Sandra 1 est créée à partir de cette étude, « le nectar », qui porte sa propre licence ; les IA suivantes sont des améliorations de Sandra
- Méthode d'étude de Zéro : le décomposer en fragments, 1 mois par fragment pour étudier, décortiquer et comprendre, puis créer avec les technologies et techniques, sans copier-coller
- Contrôle qualité des fragments : comparer l'original et leur texte ; un inspecteur vérifie et commente, les développeurs retravaillent jusqu'à leur barème de 100 points ; des machines évaluent aussi
- Référentiel de l'entreprise à rédiger dans le style papier d'un grand groupe industriel, en 2 parties : (1) entités et outils du Groupe (entreprise mère, filiales, sites web, apps, plateformes), (2) une fiche par domaine : présentation (titre, slogan, 2-3 paragraphes), sites, métiers, emplois
- Des fichiers Axia ont disparu (environ 1 an de travail) ; elle garde des copies papier (IMNA Immobilier, IMNA Stay, statuts IMNA Services, Axia Immobilier, Agri-Tech, Énergie & BTP) et en a envoyé des photos pour les récupérer
- Demande de créer d'autres filiales en plus des 7 actuelles (ses papiers montrent déjà Agri-Tech, Énergie & BTP, IMNA Stay)
- Précise que les plateformes sont des filiales, des branches et des services (ex. KimiaPay dans la plateforme Kimia Bank virtuel ; plateforme Kimia Investissement = trading, crypto) ; accepte que des éléments soient regroupés ; demande de vérifier « Axia total » (pas seulement le site) avec le skill ecosystem_platform_architect
- A fourni AXIA_SITES_NORME_5.zip (34 sites statiques : 6 services × 5 sites + groupe, plateforme, b2b, académie) ; estime que le projet n'avait pas été assez étudié ; demande d'étudier la « version norme 1 » et les sites web du monde (style et autres)
- Sur la question « que je construis en premier ? » : veut tout construire (sites, plateformes, apps, documentation, fichiers, plan, arborescence, systèmes), « en un mot tous »
- Décision : regrouper institution, finance et économie en une seule plateforme (ex. « AXIA Banques » contenant trad, wallet, investissement et autres) ; appliquer la même logique de regroupement aux autres plateformes
- Documentation entreprise : à la question du type de documentation (présentation Lui-logick, technique, guide client, administratif/juridique), répond « tous les documents imaginables pour Axia »
- Documents entreprise Axia : veut le régime mondial (socle Groupe), pas le régime CEMAC seul
- Documents entreprise Axia : les licences sont à organiser par région (pas par pays)
- Documents entreprise Axia : veut aussi une documentation pour chaque filiale, site, plateforme et autres (apps, services)
- Documents entreprise Axia : veut qu'ils soient rédigés directement dans Drive (dossiers par famille)
- Demande d'analyser Axia et de créer un skill Axia contenant tous les scripts et le reste (2026-12-13)
- Plus d'argent pour un développeur ; décision : une seule application, une plateforme généralisée avec création de compte et le reste (2026-12-13)
- A demandé les détails techniques sur Axia (2026-12-14)
- Veut un fichier txt unique avec tout le côté codage, technique et développement, car les développeurs travaillent seuls sans elle ; ne veut pas revenir ajouter des détails (2026-12-14)
- Les développeurs vont créer ce qui n'existe pas encore : ne pas lui rappeler ce qui n'a pas été fait (2026-12-14)
- Sites par plateforme : l'espace « boutique » devient « catalogue de services » ; veut de vraies plateformes inspirées d'Anthropic et de GPT (a demandé de copier à l'identique) (2026-12-14)
- Veut que le codage se fasse avec des agents IA et des développeurs, tous sur GitHub ; veut des skills pour du vrai travail et retrouver la maîtrise des détails du projet (2026-12-15)

=== NOTE : préférences sur le projet Axia ===
- Sur Axia : ne pas présenter ni donner les fichiers pendant le travail ; les livrer seulement à la fin, quand le travail est terminé
- Sur Axia : « le travail, c'est de remplir » les fichiers vides des scripts d'arborescence, ensemble avec Claude
- Sur Axia / KimiaPay / AFRI-K Shop : demande à Claude de faire des illustrations « cool et pro » (avec Canva) ; remplace la consigne précédente de n'utiliser que ses propres illustrations
- Sur Axia : veut travailler avec Canva pour les designs, les plateformes et les apps
- Sur Axia : les sites web se codent en architecture 3 tiers, avec un design sérieux sans emoji, inspiré des grands groupes mondiaux
- Pour les designs : style professionnel, minimal et haut de gamme, 1 couleur dominante + 1 accent, 2 typographies maximum, plusieurs directions artistiques au choix ; en montrer d'abord une seule quand elle le demande
- Sur Axia, pour les livrables d'architecture d'écosystème : a défini le skill « ecosystem_platform_architect » v1.0 — sortie en texte structuré sans tableaux Markdown, marqueurs [HYPOTHÈSE] / [À FOURNIR] / [ALERTE], chiffres d'abord, étape suivante proposée, validation humaine sur l'architecture cible, les fusions ou suppressions de canaux et les budgets
- Sur Axia : pas de fond noir pour les sites web (fond clair), car aucun site web courant n'a un fond noir
- Sur Axia, pour les sites web : les liens doivent être intégrés dans le texte des paragraphes, sous forme de texte ancré (liens dans les phrases), pas en boutons ni en URL nues ; demande de vérifier tout le travail (arborescences, code, étapes, exemples IA, sites) par rapport aux normes et aux détails qu'elle a donnés
- Sur Axia : veut que les designs s'inspirent du savoir-faire design d'Apple (principes des Human Interface Guidelines, site apple.com, méthodes de travail) et demande de l'appliquer à Axia
- Sur Axia : demande de vérifier le Drive, de finir l'entreprise, d'utiliser Canva et un terminal de code dans la conversation, avec un niveau de travail très élevé (doctorat / grande équipe)

=== NOTE : apps-copilote-ia (copie du projet Axia) ===
- A créé 74 apps (banque, trad, bourse, investissement, paiement, etc.)
- Veut un IA copilote qui dirige son compte sur les 74 apps en un seul
- Mentionne 700k chemins d'API
- Prévoit trois types d'app : app simple, pro, admin
- Les apps incluent aussi les catégories B2B, marketing, vente, revente et autres
- Doit livrer les applications chez les clients ; veut un système de réparation automatique des tâches sur les machines
- Problèmes : apps trop lourdes et complexes (les clients suppriment celles qui prennent trop de mémoire) ; dépense trop élevée sur le serveur pour l'IA
- Les IA des clients auront des restrictions : 33 messages par jour et des limites selon l'abonnement (il voulait d'abord une IA illimitée sans quotas)
- Les IA aident les clients en finance, investissement, trad, etc. (rôle d'aide et de copilote, elles parlent avec les clients)
- Prévoit de créer son propre serveur MCP (code sur GitHub) pour l'ajouter à Claude comme connecteur personnalisé
- Écosystème décrit : 5 plateformes reliées à une plateforme centrale, 74 apps, 22 sites, le tout connecté à GitHub ; trouve Cloudflare trop compliqué (débutant), veut que l'IA fasse le travail technique et lui s'occupe des démarches administratives
- Veut bâtir l'IA d'Axia « comme Anthropic » et commencer à fusionner les IA
- Veut fusionner 700 IA en accès libre pour obtenir trois modèles ; logiciels, modules, briques et autres : 70k
- Schéma « vue microscopique de l'écosystème digital » (L0 à L6) : 1 plateforme principale + 22 plateformes secondaires (filiales 1..11 / branches 1..11, 21 pages chacune = 462 pages), 98 sites web, 74 apps (22 clients B2C, 18 collaborateurs, 13 terrain, 11 partenaires, 10 filiales/pays), total 195 canaux ; au-dessus : API Gateway + SSO, microservices transverses et métier, données et infrastructure

=== NOTE : apps-copilote-ia (copie du compte, 12/12/2026) ===
- A créé 74 apps (banque, trad, bourse, investissement, paiement, etc.)
- Veut un IA copilote qui dirige son compte sur les 74 apps en un seul
- Mentionne 700k chemins d'API
- Prévoit trois types d'app : app simple, app pro, app admin
- Les apps incluent aussi les catégories B2B, marketing, vente, revente et autres
- Doit livrer les applications chez les clients ; veut un système de réparation automatique des tâches sur les machines
- Problèmes : apps trop lourdes et complexes (les clients suppriment celles qui prennent trop de mémoire) ; dépense trop élevée sur le serveur pour l'IA
- Veut une IA illimitée pour les clients (refuse les quotas)
- Prévoit de créer son propre serveur MCP (code sur GitHub) pour l'ajouter à Claude comme connecteur personnalisé
- Écosystème décrit : 5 plateformes reliées à une plateforme centrale, 74 apps, 22 sites, le tout connecté à GitHub ; trouve Cloudflare trop compliqué (débutant), veut que l'IA fasse le travail technique et lui s'occupe des démarches administratives
- Veut bâtir l'IA d'Axia « comme Anthropic » et commencer à fusionner les IA
- Veut une clé API / une URL auto-hébergée qui parle à Claude sans clé (n'arrive pas à obtenir une clé, message de restriction) ; a accepté une page hébergée avec lien (2026-12-12)

=== NOTE : axia-nolva ===
- Veut son propre « Canva » appelé AXIA Nolva, construit sans outil externe (Claude crée ce qui manque)
- A demandé des animations et de la génération vidéo

=== NOTE : capafy ===
- Veut créer un agent nommé « Capafy »
- Se demande ce que recherchent les jeunes entrepreneurs (public cible de l'agent)
- Capafy = la plateforme qui héberge l'agent (l'agent n'est pas Capafy lui-même)
- L'agent = agent de création d'entreprise numérique, avec site web et connecteurs ; il crée le site de l'entreprise
- Modèle de courtier : client → intermédiaire → fournisseur / entreprise qui fournit le service
- Les entreprises créées par l'agent sont des intermédiaires qui prélèvent une taxe sur le produit : c'est le moyen de gagner de l'argent que l'agent propose
- Demande de créer les skills de cet agent
- Demande 500 skills pour l'agent Capafy

