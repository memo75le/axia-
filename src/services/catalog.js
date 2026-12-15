/**
 * AXIA service catalogue transcribed from the technical dossier section 2.3.
 * Names are source-defined; API paths and deployment status are intentionally absent.
 */
const sourceDeclared = [
  ["auth_service","Identity and authentication","cross_cutting"],
  ["user_service","User profiles and account","cross_cutting"],
  ["wallet_service","Wallet and balances","finance"],
  ["payment_service","Payment orchestration","finance"],
  ["notification_service","Notifications","cross_cutting"],
  ["ai_service","AI inference and orchestration","intelligence"],
  ["security_service","Security controls","cross_cutting"],
  ["analytics_service","Analytics and reporting","data"],
  ["document_service","Documents and files","cross_cutting"],
  ["search_service","Search and discovery","cross_cutting"],
  ["ledger_service","Double-entry general ledger","finance"],
  ["kyc_service","Know Your Customer","compliance"],
  ["aml_service","Anti-money laundering","compliance"],
  ["trading_service","Trading","finance"],
  ["invest_service","Investment","finance"],
  ["credit_service","Credit","finance"],
  ["card_service","Cards","finance"],
  ["market_service","Market data and marketplace services","commerce"],
  ["insurance_service","Insurance","business"],
  ["rewards_service","Rewards","business"],
  ["chat_service","Chat and messaging","communication"],
  ["tontine_service","Tontine","finance"],
];

export const SERVICE_CATALOG = Object.freeze(sourceDeclared.map(
  ([id,name,domain],index)=>Object.freeze({
    id,name,domain,
    sourceOrder:index+1,
    sourceDeclared:true,
    deploymentStatus:"not_implemented",
    apiContractStatus:"not_defined",
    databaseBoundary:"to_be_designed",
  }),
));

export function getService(id) {
  return SERVICE_CATALOG.find((service)=>service.id===id) ?? null;
}

export function getServicesByDomain(domain) {
  return SERVICE_CATALOG.filter((service)=>service.domain===domain);
}

export function validateServiceCatalog(services=SERVICE_CATALOG) {
  const errors=[];
  const ids=services.map((service)=>service.id);
  if(new Set(ids).size!==ids.length) errors.push("duplicate_service_id");
  for(const service of services) {
    if(!/^[a-z][a-z0-9_]*_service$/.test(service.id)) errors.push(`invalid_service_id:${service.id}`);
    if(!service.name || !service.domain) errors.push(`incomplete_service:${service.id}`);
  }
  return Object.freeze({valid:errors.length===0,errors:Object.freeze(errors)});
}
