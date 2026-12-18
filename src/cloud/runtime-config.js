const ALLOWED_MODES = new Set(["local", "development", "production"]);

function readBoolean(value, fallback = false) {
  if (value === undefined || value === null || value === "") return fallback;
  if (value === "true") return true;
  if (value === "false") return false;
  throw new Error("Expected a boolean environment value: true or false.");
}

function readPositiveInteger(value, fallback, name) {
  if (value === undefined || value === null || value === "") return fallback;
  const parsed = Number(value);
  if (!Number.isSafeInteger(parsed) || parsed <= 0) throw new Error(name + " must be a positive integer.");
  return parsed;
}

/** Safe, provider-neutral AXIA cloud configuration. Secret values are never returned. */
export function loadCloudConfig(env = {}) {
  const mode = env.AXIA_CLOUD_MODE ?? "local";
  if (!ALLOWED_MODES.has(mode)) throw new Error("AXIA_CLOUD_MODE must be local, development, or production.");

  const aiProviderEnabled = readBoolean(env.AXIA_AI_PROVIDER_ENABLED, false);
  const billingEnabled = readBoolean(env.AXIA_BILLING_ENABLED, false);
  const deploymentEnabled = readBoolean(env.AXIA_DEPLOYMENT_ENABLED, false);

  if (mode === "local" && (aiProviderEnabled || billingEnabled || deploymentEnabled)) {
    throw new Error("Local mode cannot enable external providers, billing, or deployment.");
  }

  return Object.freeze({
    mode,
    host: env.AXIA_CLOUD_HOST ?? "127.0.0.1",
    port: readPositiveInteger(env.AXIA_CLOUD_PORT, 8080, "AXIA_CLOUD_PORT"),
    maxConcurrentTasks: readPositiveInteger(env.AXIA_MAX_CONCURRENT_TASKS, 1, "AXIA_MAX_CONCURRENT_TASKS"),
    aiProviderEnabled,
    billingEnabled,
    deploymentEnabled,
    provider: env.AXIA_AI_PROVIDER ?? "none",
    databaseConfigured: Boolean(env.DATABASE_URL),
    queueConfigured: Boolean(env.REDIS_URL)
  });
}
