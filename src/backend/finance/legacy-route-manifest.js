const routeDefinitions = [
  ["auth", "POST", "/api/auth/register"],
  ["auth", "POST", "/api/auth/login"],
  ["auth", "POST", "/api/auth/logout"],
  ["auth", "POST", "/api/auth/refresh"],
  ["wallet", "GET", "/api/wallet/balance"],
  ["wallet", "GET", "/api/wallet/qr"],
  ["transfer", "GET", "/api/transfer/history"],
  ["transfer", "POST", "/api/transfer/send"],
  ["wallet", "GET", "/api/user/total-balance"],
  ["mobilemoney", "GET", "/api/mobilemoney/providers"],
  ["mobilemoney", "POST", "/api/mobilemoney/deposit"],
  ["mobilemoney", "POST", "/api/mobilemoney/withdraw"],
  ["mobilemoney", "GET", "/api/mobilemoney/status/{ref}"],
  ["trading", "GET", "/api/trading/prices"],
  ["trading", "POST", "/api/trading/buy"],
  ["trading", "POST", "/api/trading/sell"],
  ["trading", "POST", "/api/trading/swap"],
  ["intelligence", "POST", "/api/ai/chat"],
  ["intelligence", "POST", "/api/ai/analyze-portfolio"],
  ["intelligence", "POST", "/api/ai/investment-advice"],
  ["investment", "GET", "/api/invest/projects"],
  ["investment", "POST", "/api/invest/buy"],
  ["defi", "GET", "/api/defi/pools"],
  ["defi", "POST", "/api/defi/stake"],
  ["cards", "POST", "/api/card/create"],
  ["kyc", "POST", "/api/kyc/submit"],
  ["kyc", "GET", "/api/kyc/status"],
  ["banking", "GET", "/api/banking/iban"],
  ["profile", "GET", "/api/user/profile"],
  ["credit", "GET", "/api/loan/types"],
  ["system", "GET", "/health"]
];

export const legacyFinanceRoutes = Object.freeze(routeDefinitions.map(([domain, method, path]) =>
  Object.freeze({
    domain,
    method,
    path,
    sourceStatus: "legacy-prototype",
    productionEnabled: false
  })
));

export const legacyMobileMoneyProviders = Object.freeze([
  ["mtn", "MTN MoMo", ["CI", "CM", "GH", "NG", "CG", "RDC", "SN"]],
  ["wave", "Wave", ["CI", "SN", "ML", "BF", "GN", "GW"]],
  ["orange", "Orange Money", ["CI", "SN", "CM", "ML", "BF", "GN", "MG"]],
  ["moov", "Moov Money", ["CI", "BJ", "TG", "BF", "ML", "NE", "TD"]],
  ["wizall", "Wizall Money", ["SN", "ML", "BF", "MR"]],
  ["uba", "UBA Leo", ["NG", "GH", "CI", "SN", "CM", "KE"]]
].map(([id, name, countries]) => Object.freeze({
  id,
  name,
  countries: Object.freeze(countries),
  integrationEnabled: false
})));

export function validateLegacyFinanceRoutes() {
  const errors = [];
  const routeKeys = legacyFinanceRoutes.map((route) => `${route.method} ${route.path}`);
  if (legacyFinanceRoutes.length !== 31) errors.push(`Expected 31 source routes; found ${legacyFinanceRoutes.length}.`);
  if (new Set(routeKeys).size !== routeKeys.length) errors.push("Legacy route method/path pairs must be unique.");

  for (const route of legacyFinanceRoutes) {
    if (!["GET", "POST", "PUT", "PATCH", "DELETE"].includes(route.method)) {
      errors.push(`Unsupported method for ${route.path}.`);
    }
    if (!route.path.startsWith("/")) errors.push(`Route path must be absolute: ${route.path}.`);
    if (route.sourceStatus !== "legacy-prototype" || route.productionEnabled !== false) {
      errors.push(`Legacy route cannot be production-enabled: ${route.path}.`);
    }
  }
  if (legacyMobileMoneyProviders.length !== 6) errors.push("Expected six source-listed Mobile Money providers.");
  if (legacyMobileMoneyProviders.some((provider) => provider.integrationEnabled !== false)) {
    errors.push("Legacy Mobile Money providers must remain disabled.");
  }
  return Object.freeze({valid: errors.length === 0, errors: Object.freeze(errors)});
}
