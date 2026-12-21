import {platformRegistry} from "./platform-registry.js";

const definitions = [
  ["MP01","Finance","Banque, marchés, crédit, investissement, crypto-actifs, fintech, comptabilité et économie.",["banking","payments","ledger","credit","investment","markets","accounting","treasury"],["financial"],["AXIA ID","AXIA Gateway","AXIA Data","AXIA Documents","AXIA Notify","AXIA Audit & Security"],"AXIA Finance est l'autorité unique des paiements, du ledger, des remboursements et des règlements."],
  ["MP02","Assurance","Assurance vie et non-vie, réassurance et courtage.",["life-insurance","non-life-insurance","reinsurance","brokerage"],["identity","contracts","financial"],["AXIA ID","AXIA Gateway","AXIA Documents","AXIA Notify","AXIA Audit & Security"],"Les polices, garanties, primes et sinistres restent dans le domaine Assurance ; les règlements passent par AXIA Finance."],
  ["MP03","Santé","Établissements, médecine, pharmacie, imagerie, laboratoires, télémédecine, psychologie et vétérinaire.",["care-facilities","medicine","pharmacy","imaging","laboratories","telemedicine","psychology","veterinary"],["health","identity","consent"],["AXIA ID","AXIA Documents","AXIA Search","AXIA AI Studio","AXIA Notify","AXIA Audit & Security"],"Les dossiers de santé sont compartimentés par institution, finalité, rôle et consentement."],
  ["MP04","Science","Drug design, génomique, biotechnologie, recherche clinique et fondamentale, humanités.",["drug-design","genomics","biotechnology","clinical-research","fundamental-research","humanities"],["research","health","sensitive"],["AXIA ID","AXIA Data","AXIA Documents","AXIA Search","AXIA AI Studio","AXIA Audit & Security"],"Les données de recherche sont gouvernées par projet, protocole, consentement et autorisation."],
  ["MP05","Éducation","Scolaire, enseignement supérieur, formation professionnelle, EdTech, inclusion et petite enfance.",["schools","higher-education","vocational-training","edtech","inclusion","early-childhood"],["education","identity","minor"],["AXIA ID","AXIA Documents","AXIA Search","AXIA Notify","AXIA Audit & Security"],"Les dossiers éducatifs et les données des mineurs sont protégés par des rôles et finalités dédiés."],
  ["MP06","Territoire","BTP, génie civil, immobilier, urbanisme, architecture, artisanat et matériaux.",["construction","civil-engineering","real-estate","urban-planning","architecture","crafts","materials"],["location","property","commercial"],["AXIA ID","AXIA Gateway","AXIA Data","AXIA Documents","AXIA Search","AXIA Audit & Security"],"Les données foncières, de propriété et de chantier restent séparées selon leurs propriétaires et autorisations."],
  ["MP07","Tech","IT, cloud, cybersécurité, DevTools, réseaux, open source et quantique.",["it","cloud","cybersecurity","developer-tools","networks","open-source","quantum"],["infrastructure","security","technical"],["AXIA ID","AXIA Gateway","AXIA Data","AXIA AI Studio","AXIA Search","AXIA Audit & Security"],"Les identifiants techniques, secrets et environnements sont isolés ; aucun secret n'est exposé aux clients."],
  ["MP08","Intelligence","Données, intelligence artificielle, AI Studio, agents, 3D, ingénierie et neurotech.",["data","artificial-intelligence","agents","3d","engineering","neurotechnology","observability"],["data","model","technical"],["AXIA ID","AXIA Gateway","AXIA Data","AXIA AI Studio","AXIA Search","AXIA Audit & Security"],"Les modèles et agents disposent de permissions minimales, d'évaluations, de traçabilité et de supervision."],
  ["MP09","Connect","Télécommunications, messagerie, communautés, super-app, XR et spatial.",["telecommunications","messaging","communities","super-app","xr","spatial"],["identity","communications","personal"],["AXIA ID","AXIA Gateway","AXIA Notify","AXIA Documents","AXIA Audit & Security"],"Les espaces privés, publics et institutionnels sont isolés ; les communications ne donnent pas accès aux autres domaines."],
  ["MP10","Industrie","Usines 4.0, naval, automobile, ferroviaire, textile, agro-industrie et robotique.",["smart-factories","naval","automotive","rail-industry","textile","agro-industry","robotics"],["industrial","iot","operational"],["AXIA ID","AXIA Gateway","AXIA Data","AXIA Notify","AXIA Audit & Security"],"Les réseaux OT et systèmes industriels sont segmentés des environnements IT et des services publics."],
  ["MP11","Énergie","Énergie, réseaux, oil & gas, e-fuels, mines, chimie et matériaux.",["energy","grids","oil-gas","e-fuels","mining","chemistry","materials"],["critical-infrastructure","industrial","environmental"],["AXIA ID","AXIA Gateway","AXIA Data","AXIA Notify","AXIA Audit & Security"],"Les infrastructures critiques et systèmes de contrôle sont isolés ; aucun pilotage opérationnel n'est activé par le catalogue."],
  ["MP12","Défense","Aérospatial, défense, renseignement et souveraineté.",["aerospace","defence","intelligence","sovereignty"],["restricted","national-security"],["AXIA ID","AXIA Gateway","AXIA Documents","AXIA Audit & Security"],"Domaine hautement cloisonné ; aucune interconnexion ou capacité sensible n'est présumée autorisée."],
  ["MP13","Planète","Agriculture, pêche, forêt, alimentation, environnement, climat, eau et déchets.",["agriculture","fisheries","forestry","food","environment","climate","water","waste"],["environmental","location","commercial"],["AXIA ID","AXIA Data","AXIA Search","AXIA Notify","AXIA Audit & Security"],"Les données environnementales et de localisation conservent leur provenance, leur précision et leurs règles d'accès."],
  ["MP14","Mobilité","Route, rail, air, mer, transport urbain, logistique, mobilité autonome et flottes.",["road","rail","air","maritime","urban-transport","logistics","autonomous-mobility","fleet"],["location","transport","operational"],["AXIA ID","AXIA Gateway","AXIA Data","AXIA Notify","AXIA Audit & Security"],"Les données de position et de flotte sont limitées à la finalité, à la durée et aux rôles autorisés."],
  ["MP15","Média","Presse, édition, cinéma, Film Factory, streaming, audio, gaming, culture, créateurs et publicité.",["press","publishing","cinema","film-factory","streaming","audio","gaming","culture","creators","advertising"],["content","personal","commercial"],["AXIA ID","AXIA Gateway","AXIA Data","AXIA Search","AXIA Documents","AXIA Notify","AXIA Audit & Security"],"Les droits éditoriaux, licences, contenus et données d'audience restent gouvernés par leurs propriétaires."],
  ["MP16","Commerce","Retail, e-commerce, mode, restauration, hôtellerie, artisanat, services professionnels et B2B.",["retail","ecommerce","fashion","restaurants","hospitality","crafts","professional-services","b2b","catalogue","orders","inventory","delivery"],["commercial","identity","financial-reference"],["AXIA ID","AXIA Gateway","AXIA Data","AXIA Search","AXIA Documents","AXIA Notify","AXIA Audit & Security"],"Commerce gère produits, vendeurs, commandes et stocks ; les paiements et règlements sont exclusivement confiés à AXIA Finance."],
  ["MP17","État","Administration, services aux citoyens, élections, diplomatie, police, justice et relations internationales.",["administration","citizen-services","elections","diplomacy","police","justice","international-relations"],["government","restricted","personal"],["AXIA ID","AXIA Gateway","AXIA Documents","AXIA Notify","AXIA Audit & Security"],"Les données administratives et judiciaires sont isolées selon habilitation, finalité et cadre légal applicable."],
  ["MP18","Social","Ressources humaines, retraite, famille, handicap, seniors, logement, insertion et associations.",["human-resources","retirement","family","disability","seniors","housing","inclusion","associations"],["personal","social","identity"],["AXIA ID","AXIA Documents","AXIA Search","AXIA Notify","AXIA Audit & Security"],"Les données sociales et RH sont compartimentées ; les accès sont limités au besoin légitime."],
  ["MP19","Loisirs","Tourisme, loisirs, sport, forme et services associés.",["tourism","leisure","sports","fitness","activities"],["personal","commercial","location"],["AXIA ID","AXIA Gateway","AXIA Search","AXIA Documents","AXIA Notify","AXIA Audit & Security"],"Les réservations et commandes restent dans leur domaine ; les paiements éventuels passent par AXIA Finance."],
  ["MP20","Exploration","Physique, espace, océans, archéologie, sociétés et éthique.",["physics","space","oceans","archaeology","societies","ethics"],["research","environmental","sensitive"],["AXIA ID","AXIA Data","AXIA Documents","AXIA Search","AXIA AI Studio","AXIA Audit & Security"],"Les données scientifiques, patrimoniales et de terrain sont gouvernées par provenance, protocole et autorisation."]
];

export const platformSpecifications = Object.freeze(definitions.map(([code, label, mission, capabilities, dataClasses, sharedDependencies, boundary]) => {
  const platform = platformRegistry.find((item) => item.code === code);
  return Object.freeze({
    platformId: platform?.id ?? null,
    code,
    name: platform?.name ?? `AXIA ${label}`,
    suiteId: platform?.suiteId ?? null,
    mission,
    capabilities: Object.freeze(capabilities),
    dataClasses: Object.freeze(dataClasses),
    sharedDependencies: Object.freeze(sharedDependencies),
    boundary,
    businessOwner: "À désigner",
    technicalOwner: "À désigner",
    implementationStatus: "specification",
    apiContracts: "À FOURNIR — source API originale requise"
  });
}));

export function validatePlatformSpecifications() {
  const errors = [];
  const codes = platformSpecifications.map((item) => item.code);
  if (platformSpecifications.length !== 20) errors.push(`Expected 20 platform specifications; found ${platformSpecifications.length}.`);
  if (new Set(codes).size !== 20) errors.push("Platform specification codes must be unique.");
  for (const item of platformSpecifications) {
    if (!platformRegistry.some((platform) => platform.code === item.code && platform.id === item.platformId)) errors.push(`Unknown platform mapping: ${item.code}.`);
    if (!item.mission || item.capabilities.length === 0) errors.push(`Missing mission or capabilities: ${item.code}.`);
    if (!item.suiteId) errors.push(`Missing suite mapping: ${item.code}.`);
    if (!item.businessOwner || !item.technicalOwner) errors.push(`Missing ownership state: ${item.code}.`);
  }
  return Object.freeze({valid: errors.length === 0, errors: Object.freeze(errors)});
}
