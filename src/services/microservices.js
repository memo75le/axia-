const sourceRows = [["academy-service",93],["agro-service",55],["ai-assistant-service",1],["analytics-service",40],["auth-service",53],["billing-subscriptions-service",127],["bills-service",118],["bizness-api-service",100],["cards-service",28],["community-chat-service",55],["compliance-service",91],["credit-service",81],["crypto-defi-service",88],["document-service",38],["energy-service",25],["fx-service",31],["growth-service",13],["health-service",38],["insurance-service",90],["kyc-service",60],["ledger-service",8],["loyalty-service",81],["marketplace-service",46],["mobilemoney-adapter",214],["notification-service",57],["payments-gateway",43],["realestate-service",6],["savings-invest-service",29],["security-service",5],["support-service",102],["tontine-service",2],["trading-service",36],["transfer-service",126],["transport-delivery-service",6],["wallet-service",14]];

export const MICROSERVICE_CATALOGUE = Object.freeze(sourceRows.map(([id, catalogueRows]) => Object.freeze({
  id,
  catalogueRows,
  deploymentStatus: "not_implemented",
})));

export function getMicroservice(id) {
  return MICROSERVICE_CATALOGUE.find((service) => service.id === id) ?? null;
}

export function validateMicroserviceCatalogue(catalogue = MICROSERVICE_CATALOGUE) {
  const ids = catalogue.map((service) => service.id);
  const errors = [];
  if (new Set(ids).size !== ids.length) errors.push("duplicate_microservice_id");
  if (catalogue.reduce((sum, service) => sum + service.catalogueRows, 0) !== 2000) errors.push("source_row_total_mismatch");
  return Object.freeze({ valid: errors.length === 0, errors: Object.freeze(errors) });
}
