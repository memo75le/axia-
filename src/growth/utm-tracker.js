const UTM_KEYS = Object.freeze(["utm_source", "utm_medium", "utm_campaign", "utm_term", "utm_content", "utm_id"]);
const MAX_VALUE_LENGTH = 200;

function cleanValue(value) {
  if (typeof value !== "string") return null;
  const clean = value.trim();
  if (!clean || clean.length > MAX_VALUE_LENGTH || /[\u0000-\u001f\u007f]/u.test(clean)) return null;
  return clean;
}

export function parseUtm(input) {
  if (typeof input !== "string" || input.length > 4096) return null;
  let url;
  try {
    url = new URL(input, "https://axia.invalid");
  } catch {
    return null;
  }
  const result = {};
  for (const key of UTM_KEYS) {
    const value = url.searchParams.get(key);
    if (value !== null) {
      const clean = cleanValue(value);
      if (clean === null) return null;
      result[key] = clean;
    }
  }
  return Object.freeze(result);
}

export function buildTrackedUrl(input, tags) {
  if (typeof input !== "string" || input.length > 2048 || !tags || typeof tags !== "object" || Array.isArray(tags)) {
    throw new TypeError("invalid_tracking_input");
  }
  let url;
  try {
    url = new URL(input);
  } catch {
    throw new TypeError("invalid_tracking_url");
  }
  if (!["http:", "https:"].includes(url.protocol)) throw new TypeError("unsupported_tracking_protocol");

  for (const [key, rawValue] of Object.entries(tags)) {
    if (!UTM_KEYS.includes(key)) throw new TypeError(`unsupported_utm_key:${key}`);
    const value = cleanValue(rawValue);
    if (value === null) throw new TypeError(`invalid_utm_value:${key}`);
    url.searchParams.set(key, value);
  }
  return url.toString();
}

export const UTM_TRACKER_SERVICE = Object.freeze({
  sourceServiceId: "SVC-0010",
  sourceName: "Utm tracker",
  microservice: "growth-service",
  statusFromSource: "Simulé (prêt à brancher)",
  implementationStatus: "implemented_local_library",
});
