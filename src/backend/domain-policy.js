const FINANCIAL_ACTIONS = new Set([
  "payment:create",
  "payment:refund",
  "payment:settle",
  "transfer:create",
  "ledger:write",
  "balance:adjust"
]);

const deny = (code) => Object.freeze({allowed: false, code});
const allow = () => Object.freeze({allowed: true, code: "ALLOW"});

/**
 * Evaluates a domain access request. This is a policy guard, not authentication:
 * callers must supply a subject established by a trusted server-side identity layer.
 */
export function authorizeDomainAction(request) {
  if (!request || typeof request !== "object") return deny("INVALID_REQUEST");

  const {subject, resource, action} = request;
  if (
    !subject || typeof subject !== "object" ||
    !resource || typeof resource !== "object" ||
    typeof subject.tenantId !== "string" || !subject.tenantId ||
    typeof resource.tenantId !== "string" || !resource.tenantId ||
    typeof resource.platformCode !== "string" || !/^MP\d{2}$/.test(resource.platformCode) ||
    typeof resource.dataClass !== "string" || !resource.dataClass ||
    typeof action !== "string" || !action ||
    !Array.isArray(subject.permissions) ||
    !Array.isArray(subject.allowedDataClasses)
  ) return deny("INVALID_REQUEST");

  if (subject.tenantId !== resource.tenantId) return deny("TENANT_MISMATCH");

  if (FINANCIAL_ACTIONS.has(action) && resource.platformCode !== "MP01") {
    return deny("FINANCE_AUTHORITY_REQUIRED");
  }

  if (!subject.allowedDataClasses.includes(resource.dataClass)) {
    return deny("DATA_CLASS_DENIED");
  }

  const permission = `${resource.platformCode}:${action}`;
  if (!subject.permissions.includes(permission)) return deny("PERMISSION_REQUIRED");

  return allow();
}

export const financialActions = Object.freeze([...FINANCIAL_ACTIONS]);
