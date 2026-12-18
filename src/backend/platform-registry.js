import {domains, platformSuites, sharedServices} from "../ecosystem.js";

const developmentCodes = new Set(["MP01", "MP14", "MP16"]);

export const platformRegistry = Object.freeze(domains.map((domain) => {
  const suite = platformSuites.find((item) => item.name === domain.suite);
  return Object.freeze({
    id: domain.id,
    code: domain.code,
    name: domain.name,
    suite: domain.suite,
    suiteId: suite?.id ?? null,
    status: developmentCodes.has(domain.code) ? "development" : "planned",
    description: domain.description
  });
}));

export const backendSharedServices = Object.freeze(sharedServices.map(([name, responsibility]) =>
  Object.freeze({name, responsibility})
));

export const paymentAuthority = Object.freeze({
  systemOfRecord: "AXIA Finance",
  owner: "MP01",
  liveProviders: 0,
  productionEnabled: false
});

export const registryInvariants = Object.freeze({
  platformCount: 20,
  suiteCount: 4,
  sharedServiceCount: 8,
  allowedStatuses: Object.freeze(["development", "planned"])
});

export function validatePlatformRegistry() {
  const errors = [];
  const ids = platformRegistry.map((platform) => platform.id);
  const codes = platformRegistry.map((platform) => platform.code);

  if (platformRegistry.length !== registryInvariants.platformCount) {
    errors.push(`Expected ${registryInvariants.platformCount} platforms; found ${platformRegistry.length}.`);
  }
  if (new Set(ids).size !== ids.length) errors.push("Platform IDs must be unique.");
  if (new Set(codes).size !== codes.length) errors.push("Platform codes must be unique.");

  for (const platform of platformRegistry) {
    if (!platform.id || !/^MP\d{2}$/.test(platform.code)) {
      errors.push(`Invalid platform identity: ${platform.id || "unknown"}.`);
    }
    if (!platform.suiteId || !platformSuites.some((suite) => suite.id === platform.suiteId && suite.domains.includes(platform.id))) {
      errors.push(`Invalid suite ownership for ${platform.code}.`);
    }
    if (!registryInvariants.allowedStatuses.includes(platform.status)) {
      errors.push(`Invalid status for ${platform.code}: ${platform.status}.`);
    }
  }

  if (platformSuites.length !== registryInvariants.suiteCount) {
    errors.push(`Expected ${registryInvariants.suiteCount} suites; found ${platformSuites.length}.`);
  }
  if (backendSharedServices.length !== registryInvariants.sharedServiceCount) {
    errors.push(`Expected ${registryInvariants.sharedServiceCount} shared services; found ${backendSharedServices.length}.`);
  }
  if (paymentAuthority.owner !== "MP01" || paymentAuthority.systemOfRecord !== "AXIA Finance") {
    errors.push("AXIA Finance must remain the single payment system of record.");
  }
  if (paymentAuthority.productionEnabled !== false || paymentAuthority.liveProviders !== 0) {
    errors.push("Live financial operations must remain disabled in V1.");
  }

  return Object.freeze({valid: errors.length === 0, errors: Object.freeze(errors)});
}
