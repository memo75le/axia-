export const platformSuites = [
  {
    id:"finance-protection", name:"AXIA Finance & Protection", description:"Services financiers et assurance, avec des espaces métier séparés pour préserver leurs règles et leurs obligations.", icon:"◇",
    domains:["mp01-finance","mp02-assurance"], modules:["Banque","Marchés","Crédit","Investissement","Crypto-actifs","Fintech","Comptabilité","Économie","Assurance vie","Assurance non-vie","Réassurance","Courtage"],
    connections:["Identité AXIA","KYC / AML","Paiements et transactions","Contrats et documents","Notifications","Audit et conformité"], boundary:"Finance et assurance partagent certains services techniques, mais conservent des périmètres de données, contrats, habilitations et contrôles distincts."
  },
  {
    id:"sante", name:"AXIA Santé", description:"Parcours de santé, soins, pharmacie et services médicaux dans un espace à protection renforcée.", icon:"✚",
    domains:["mp03-sante"], modules:["Hôpitaux","Médecine","Pharmacie","Imagerie","Laboratoires","Télémédecine","Psychologie","Vétérinaire"], connections:["Identité et consentement","Documents sécurisés","Rendez-vous et notifications","Recherche contrôlée","Audit"], boundary:"Les données de santé restent isolées avec des droits d'accès spécialisés."
  },
  {
    id:"savoirs-recherche", name:"AXIA Savoirs & Recherche", description:"Apprentissage, enseignement, recherche scientifique et diffusion des connaissances.", icon:"⌘",
    domains:["mp04-science","mp05-education","mp20-exploration"], modules:["Drug design","Génomique","Biotechnologie","Recherche clinique","Recherche fondamentale","Humanités","Scolaire","Enseignement supérieur","Formation","EdTech","Inclusion","Petite enfance","Physique","Espace","Océans","Archéologie","Sociétés et éthique"], connections:["Identité et rôles","Catalogue de contenus","Recherche transverse","IA Studio","Gestion documentaire"], boundary:"Les données pédagogiques, de recherche et les projets sensibles sont compartimentés par rôle et par institution."
  },
  {
    id:"tech-intelligence", name:"AXIA Tech & Intelligence", description:"Socle numérique, cloud, cybersécurité, données, intelligence artificielle et outils pour développeurs.", icon:"⌘",
    domains:["mp07-tech","mp08-intelligence"], modules:["IT et réseaux","Cloud souverain","Cybersécurité","DevTools","Open source","Quantique","Data","IA et AI Studio","3D","Ingénierie","Neurotech"], connections:["API Gateway","Identité technique","Observabilité","Catalogue de données","Registre des agents"], boundary:"Plateforme transverse interne : ses composants sont consommés par les autres suites sans absorber leurs responsabilités métier."
  },
  {
    id:"connect-social", name:"AXIA Connect & Social", description:"Communication, télécommunications, communautés et services sociaux.", icon:"◎",
    domains:["mp09-connect","mp18-social"], modules:["Télécommunications","Super-app","XR et spatial","Ressources humaines","Retraite","Famille","Handicap","Seniors","Logement","Insertion","Associations"], connections:["Identité AXIA","Messagerie","Notifications","Annuaire","Paiements autorisés"], boundary:"Les espaces sociaux et les données RH bénéficient de rôles distincts et de cloisonnement."
  },
  {
    id:"territoire", name:"AXIA Territoire", description:"Construction, immobilier, architecture, urbanisme et métiers du territoire.", icon:"▦",
    domains:["mp06-territoire"], modules:["BTP","Génie civil","Immobilier","Urbanisme","Architecture","Artisanat","Matériaux"], connections:["Cartographie","Documents et contrats","Gestion de projets","Commerce B2B"], boundary:"Les dossiers fonciers, contrats et données territoriales sont soumis à des permissions dédiées."
  },
  {
    id:"industrie-energie", name:"AXIA Industrie & Énergie", description:"Production, industrie, robotique, ressources énergétiques et infrastructures.", icon:"⚙",
    domains:["mp10-industrie","mp11-energie"], modules:["Usines 4.0","Naval","Automobile","Ferroviaire industriel","Textile","Agro-industrie","Robotique","Énergie","Réseaux","Oil & Gas","E-fuels","Mines","Chimie","Matériaux"], connections:["IoT et edge","Maintenance","Supply chain","Données industrielles","Cybersécurité OT"], boundary:"Les environnements industriels et systèmes de contrôle restent segmentés des applications publiques."
  },
  {
    id:"defense", name:"AXIA Défense & Souveraineté", description:"Espace spécialisé pour les activités de défense, aérospatiales et de souveraineté.", icon:"⬡",
    domains:["mp12-defense"], modules:["Aérospatial","Défense","Renseignement","Souveraineté"], connections:["Identité renforcée","Journalisation protégée","Infrastructure dédiée","Gestion des habilitations"], boundary:"Domaine autonome. Aucun raccordement automatique aux espaces grand public ou sociaux."
  },
  {
    id:"planete", name:"AXIA Planète & Ressources", description:"Agriculture, alimentation, eau, environnement, climat et gestion des ressources.", icon:"❋",
    domains:["mp13-planete"], modules:["Agriculture","Pêche","Forêt","Alimentation","Environnement","Climat","Eau","Déchets"], connections:["Cartographie et géodonnées","IoT et capteurs","Logistique","Commerce B2B","Analytique"], boundary:"Les données terrain et capteurs sont gouvernées selon leur origine, leur sensibilité et leur usage."
  },
  {
    id:"mobilite", name:"AXIA Mobilité & Logistique", description:"Transport de personnes et de marchandises, mobilité urbaine et logistique.", icon:"⇄",
    domains:["mp14-mobilite"], modules:["Route","Rail","Air","Mer","Transport urbain","Logistique","Mobilité autonome"], connections:["Cartographie","Paiements autorisés","Notifications","Commerce","IoT"], boundary:"Les opérations critiques et données de mobilité sont séparées selon les opérateurs et les juridictions."
  },
  {
    id:"media", name:"AXIA Média & Création", description:"Presse, édition, cinéma, streaming, audio, jeu vidéo et création.", icon:"▶",
    domains:["mp15-media"], modules:["Presse","Édition","Cinéma","Streaming","Audio","Gaming","Culture","Créateurs","Publicité","Film Factory"], connections:["CMS","Stockage média","Recherche","Distribution","Registre de transparence"], boundary:"Les droits d'auteur, licences, contenus et données d'audience ont leurs propres règles."
  },
  {
    id:"commerce", name:"AXIA Commerce & Services", description:"Commerce physique et numérique, mode, restauration, hôtellerie et services professionnels.", icon:"▤",
    domains:["mp16-commerce"], modules:["Retail","E-commerce","Mode","Restauration","Hôtellerie","Artisanat","Services professionnels","B2B"], connections:["Catalogue produits","Commandes","Paiements autorisés","Livraison","CRM","Comptabilité"], boundary:"Le commerce partage des composants de paiement avec Finance, sans posséder ni dupliquer le cœur financier."
  },
  {
    id:"etat", name:"AXIA État & Gouvernance", description:"Services administratifs, justice, diplomatie et services publics.", icon:"▥",
    domains:["mp17-etat"], modules:["Administration","Élections","Diplomatie","Police","Justice","Relations internationales"], connections:["Identité institutionnelle","Gestion documentaire","Signature","Audit","Interopérabilité"], boundary:"Domaine institutionnel indépendant avec séparation des données, des autorités et des accès."
  },
  {
    id:"loisirs", name:"AXIA Loisirs & Sport", description:"Tourisme, sport, forme, loisirs et expériences de services.", icon:"✦",
    domains:["mp19-loisirs"], modules:["Tourisme","Loisirs","Sport","Fitness","Services"], connections:["Réservation","Commerce","Paiements autorisés","Mobilité","Média"], boundary:"Les services peuvent partager les parcours de réservation et de commerce sans créer de systèmes de paiement parallèles."
  }
];

export const domains = [
  ["mp01-finance","MP01","AXIA Finance","Finance & Protection","Banque, marchés, crédit, investissement, crypto, fintech, comptabilité et économie.","Catalogue détaillé disponible : 8 sous-plateformes."],
  ["mp02-assurance","MP02","AXIA Assurance","Finance & Protection","Assurance vie, non-vie, réassurance et courtage.","4 sous-plateformes annoncées ; détail à importer."],
  ["mp03-sante","MP03","AXIA Santé","Santé","Hôpitaux, médecine, pharmacie, imagerie, laboratoires, télémédecine, psychologie et vétérinaire.","10 sous-plateformes annoncées ; détail à importer."],
  ["mp04-science","MP04","AXIA Science","Savoirs & Recherche","Drug design, génomique, biotechnologie, clinique, recherche et humanités.","7 sous-plateformes annoncées ; détail à importer."],
  ["mp05-education","MP05","AXIA Éducation","Savoirs & Recherche","Scolaire, supérieur, formation, EdTech, inclusion et petite enfance.","6 sous-plateformes annoncées ; détail à importer."],
  ["mp06-territoire","MP06","AXIA Territoire","Territoire","BTP, génie civil, immobilier, urbanisme, architecture, artisanat et matériaux.","7 sous-plateformes annoncées ; détail à importer."],
  ["mp07-tech","MP07","AXIA Tech","Tech & Intelligence","IT, cloud, cybersécurité, DevTools, réseaux, open source et quantique.","7 sous-plateformes annoncées ; détail à importer."],
  ["mp08-intelligence","MP08","AXIA Intelligence","Tech & Intelligence","Data, IA, AI Studio, 3D, ingénierie et neurotech.","6 sous-plateformes annoncées ; détail à importer."],
  ["mp09-connect","MP09","AXIA Connect","Connect & Social","Télécommunications, super-app, XR et spatial.","4 sous-plateformes annoncées ; détail à importer."],
  ["mp10-industrie","MP10","AXIA Industrie","Industrie & Énergie","Usines 4.0, naval, automobile, ferroviaire, textile, agro-industrie et robotique.","7 sous-plateformes annoncées ; détail à importer."],
  ["mp11-energie","MP11","AXIA Énergie","Industrie & Énergie","Énergie, réseaux, oil & gas, e-fuels, mines, chimie et matériaux.","7 sous-plateformes annoncées ; détail à importer."],
  ["mp12-defense","MP12","AXIA Défense","Défense & Souveraineté","Aérospatial, défense, renseignement et souveraineté.","4 sous-plateformes annoncées ; détail à importer."],
  ["mp13-planete","MP13","AXIA Planète","Planète & Ressources","Agriculture, pêche, forêt, alimentation, environnement, climat, eau et déchets.","9 sous-plateformes annoncées ; détail à importer."],
  ["mp14-mobilite","MP14","AXIA Mobilité","Mobilité & Logistique","Route, rail, air, mer, urbain, logistique et mobilité autonome.","7 sous-plateformes annoncées ; détail à importer."],
  ["mp15-media","MP15","AXIA Média","Média & Création","Presse, édition, cinéma, streaming, audio, gaming, culture, créateurs et publicité.","11 sous-plateformes annoncées ; détail à importer."],
  ["mp16-commerce","MP16","AXIA Commerce","Commerce & Services","Retail, e-commerce, mode, restauration, hôtel, artisanat, services pro et B2B.","8 sous-plateformes annoncées ; détail à importer."],
  ["mp17-etat","MP17","AXIA État","État & Gouvernance","Administration, élections, diplomatie, police, justice et international.","6 sous-plateformes annoncées ; détail à importer."],
  ["mp18-social","MP18","AXIA Social","Connect & Social","RH, retraite, famille, handicap, seniors, logement, insertion et associations.","11 sous-plateformes annoncées ; détail à importer."],
  ["mp19-loisirs","MP19","AXIA Loisirs","Loisirs & Sport","Tourisme, loisirs, sport, forme et services.","5 sous-plateformes annoncées ; détail à importer."],
  ["mp20-exploration","MP20","AXIA Exploration","Savoirs & Recherche","Physique, espace, océans, archéologie, sociétés et éthique.","6 sous-plateformes annoncées ; détail à importer."]
].map(([id,code,name,suite,description,inventory])=>({id,code,name,suite,description,inventory}));

export const financeModules = [
  {name:"Banque",items:["Comptes","Virements","Prêts","Épargne"],source:"Arborescence historique AXIA"},
  {name:"Marchés",items:["Trading","Marchés financiers"],source:"Pôle Finance et exemples historiques"},
  {name:"Crédit",items:["Crédit","Prêts","Scoring"],source:"Pôle Finance et arborescence historique"},
  {name:"Investissement",items:["Investissement"],source:"Pôle Finance"},
  {name:"Crypto",items:["Bitcoin","Ethereum","USDT"],source:"Arborescence historique ; actifs et offres à valider"},
  {name:"Fintech",items:["Cartes bancaires","Cartes virtuelles","Mobile Money"],source:"Arborescence historique ; intégrations partenaires non activées"},
  {name:"Comptabilité",items:["Comptabilité","Trésorerie","Fiscalité","Contrôle de gestion"],source:"Arborescence historique AXIA"},
  {name:"Économie",items:["Analyse financière","Études économiques"],source:"Pôle Finance"}
];

export const sharedServices = [
  ["AXIA ID","Identité, authentification, rôles et consentements."],
  ["AXIA Gateway","Routage API, versionnement, quotas et contrôle d'accès."],
  ["AXIA Data","Catalogues, contrats de données, qualité et gouvernance."],
  ["AXIA AI Studio","Agents, modèles, évaluations et garde-fous."],
  ["AXIA Search","Recherche transverse avec filtrage par autorisation."],
  ["AXIA Notify","Notifications multicanales et préférences."],
  ["AXIA Documents","Documents, contrats, signatures et archivage."],
  ["AXIA Audit & Security","Journalisation, surveillance, incidents et sécurité."]
];
