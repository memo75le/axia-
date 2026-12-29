/**
 * AXIA IMPERIUM KIMIA GLOBAL - Author: AXIA Global Labs
 * Connector inventory and readiness metadata. No provider is live by default.
 */

export const CONNECTOR_MODES = Object.freeze(["sandbox", "live"]);
export const CONNECTOR_STATES = Object.freeze([
  "planned",
  "credentials_missing",
  "configured",
  "sandbox_ready",
  "verified",
  "live_approved",
]);

const definitions = [
  ["payments.pawapay", "PawaPay", "payment_aggregator", "primary", ["sandbox", "live"], ["PAWAPAY_API_KEY"]],
  ["payments.mtn_momo", "MTN MoMo", "mobile_money", "direct_fallback", ["sandbox", "live"], ["MTN_MOMO_API_KEY", "MTN_MOMO_BASE_URL"]],
  ["payments.wave", "Wave", "mobile_money", "direct_fallback", ["sandbox", "live"], ["WAVE_API_KEY", "WAVE_BASE_URL"]],
  ["payments.orange_money", "Orange Money", "mobile_money", "direct_fallback", ["sandbox", "live"], ["ORANGE_MONEY_API_KEY", "ORANGE_MONEY_BASE_URL"]],
  ["payments.moov", "Moov Money", "mobile_money", "direct_fallback", ["sandbox", "live"], ["MOOV_API_KEY", "MOOV_BASE_URL"]],
  ["payments.wizall", "Wizall", "mobile_money", "direct_fallback", ["sandbox", "live"], ["WIZALL_API_KEY", "WIZALL_BASE_URL"]],
  ["payments.uba_leo", "UBA Leo", "mobile_money", "direct_fallback", ["sandbox", "live"], ["UBA_API_KEY", "UBA_BASE_URL"]],
  ["payments.airtel_money", "Airtel Money", "mobile_money", "future", ["sandbox", "live"], ["AIRTEL_MONEY_API_KEY", "AIRTEL_MONEY_BASE_URL"]],
  ["payments.m_pesa", "M-Pesa", "mobile_money", "future", ["sandbox", "live"], ["MPESA_API_KEY", "MPESA_BASE_URL"]],
  ["banking.rail", "Bank partner rail", "bank_rail", "partner_required", ["sandbox", "live"], ["BANK_RAIL_API_KEY", "BANK_RAIL_BASE_URL"]],
  ["cards.issuer", "Card issuer / BIN sponsor", "card_issuer", "partner_required", ["sandbox", "live"], ["CARD_ISSUER_API_KEY", "CARD_ISSUER_BASE_URL"]],
  ["identity.kyc", "KYC provider", "identity_verification", "optional_provider", ["sandbox", "live"], ["KYC_PROVIDER_API_KEY", "KYC_PROVIDER_BASE_URL"]],
  ["identity.kimia_vision", "KIMIA Vision", "identity_verification", "internal", ["sandbox"], []],
  ["ai.provider", "AI model provider", "ai_inference", "provider_choice_required", ["sandbox", "live"], ["AI_PROVIDER_KEY"]],
  ["notifications.firebase", "Firebase", "push_notifications", "optional_provider", ["sandbox", "live"], ["FIREBASE_PROJECT_ID", "FIREBASE_CLIENT_EMAIL", "FIREBASE_PRIVATE_KEY"]],
  ["notifications.sendgrid", "SendGrid", "email", "optional_provider", ["sandbox", "live"], ["SENDGRID_API_KEY"]],
  ["notifications.twilio", "Twilio", "sms_voice", "optional_provider", ["sandbox", "live"], ["TWILIO_ACCOUNT_SID", "TWILIO_AUTH_TOKEN"]],
  ["market_data.provider", "Market data provider", "market_data", "provider_choice_required", ["sandbox", "live"], ["MARKET_DATA_API_KEY", "MARKET_DATA_BASE_URL"]],
  ["observability.sentry", "Sentry", "error_monitoring", "optional_provider", ["sandbox", "live"], ["SENTRY_DSN"]],
  ["mcp.axia", "AXIA MCP server", "model_context_protocol", "internal_read_only_first", ["sandbox"], ["AXIA_MCP_TOKEN_SECRET"]],
];

export const CONNECTOR_REGISTRY = Object.freeze(definitions.map(
  ([id, name, category, priority, modes, requiredEnv]) => Object.freeze({
    id, name, category, priority, modes: Object.freeze(modes),
    requiredEnv: Object.freeze(requiredEnv),
    defaultMode: "sandbox",
    initialState: "planned",
    liveEnabled: false,
  }),
));

export function getConnector(id) {
  return CONNECTOR_REGISTRY.find((connector) => connector.id === id) ?? null;
}

export function getConnectorsByCategory(category) {
  return CONNECTOR_REGISTRY.filter((connector) => connector.category === category);
}

// Presence of the required environment variables proves configuration only, never readiness:
// a provider still has to be developed or validated against its sandbox before it can be
// reported "sandbox_ready" (see docs/CONNECTORS-REGISTER.md, règle 3).
export function assessConnector(id, env = {}) {
  const connector = getConnector(id);
  if (!connector) throw new Error(`Unknown AXIA connector: ${id}`);
  const missingEnv = connector.requiredEnv.filter((key) => !env[key] || String(env[key]).trim() === "");
  return Object.freeze({
    id: connector.id,
    configured: missingEnv.length === 0,
    missingEnv: Object.freeze(missingEnv),
    mode: "sandbox",
    liveEnabled: false,
    state: missingEnv.length ? "credentials_missing" : "configured",
    ready: false,
  });
}
