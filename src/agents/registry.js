/**
 * AXIA agent catalogue. Describes roles only; does not execute agents.
 * Copilot development profiles and planned product/runtime agents stay distinct.
 */

const freezeAgent = (agent) => Object.freeze({
  ...agent,
  capabilities: Object.freeze([...agent.capabilities]),
  restrictions: Object.freeze([...agent.restrictions]),
});

export const DEVELOPMENT_AGENTS = Object.freeze([
  freezeAgent({ id:"media-finance-analyst", name:"Media Finance Analyst", kind:"github_copilot", status:"profile_defined", capabilities:["analyse_media_finance_workflows","map_business_rules","document_risks","write_targeted_tests"], restrictions:["no_legal_approval","no_live_financial_actions","no_invented_provider_contracts"] }),
  freezeAgent({ id:"city-3d-choreographer", name:"City 3D Choreographer", kind:"github_copilot", status:"profile_defined", capabilities:["design_territorial_experiences","implement_accessible_3d_views","optimize_mobile_rendering"], restrictions:["no_unapproved_external_assets","no_heavy_dependency_without_review"] }),
  freezeAgent({ id:"corner-video-producer", name:"Corner Video Producer", kind:"github_copilot", status:"profile_defined", capabilities:["build_video_modules","manage_media_states","support_captions_and_accessibility"], restrictions:["no_unlicensed_media","no_autoplay_with_sound","no_invented_media_sources"] }),
  freezeAgent({ id:"ui-design-system-keeper", name:"UI Design System Keeper", kind:"github_copilot", status:"profile_defined", capabilities:["maintain_design_tokens","build_reusable_components","audit_accessibility","verify_responsive_states"], restrictions:["no_brand_system_fork_without_approval"] }),
  freezeAgent({ id:"atomic-qa-auditor", name:"Atomic QA Auditor", kind:"github_copilot", status:"profile_defined", capabilities:["write_deterministic_tests","reproduce_defects","audit_regressions","report_test_evidence"], restrictions:["never_hide_failed_tests","no_unverified_approval"] }),
]);

export const RUNTIME_AGENTS = Object.freeze([
  freezeAgent({ id:"kimia-agent", name:"KIMIA Agent", kind:"runtime_agent", status:"planned", capabilities:["specialized_trading","specialized_credit","customer_support","sales_assistance","fraud_analysis","kyc_assistance"], restrictions:["no_unapproved_financial_execution","human_review_for_high_impact_decisions"] }),
  freezeAgent({ id:"sandra", name:"SANDRA", kind:"supervisor", status:"planned", capabilities:["coordinate_agents","arbitrate_agent_conflicts","route_tasks","enforce_policy"], restrictions:["cannot_override_human_approval","must_log_decisions"] }),
  freezeAgent({ id:"kimia-guard", name:"KIMIA GUARD", kind:"risk_agent", status:"planned", capabilities:["fraud_detection","aml_alerting","risk_monitoring"], restrictions:["no_automatic_account_closure_without_review","no_unverified_compliance_claims"] }),
  freezeAgent({ id:"axia-copilot", name:"AXIA Copilot", kind:"account_copilot", status:"planned", capabilities:["unified_account_assistance","cross_module_navigation","explain_account_activity"], restrictions:["read_only_by_default","step_up_auth_for_sensitive_actions","no_secret_disclosure"] }),
]);

export const AGENT_REGISTRY = Object.freeze([...DEVELOPMENT_AGENTS, ...RUNTIME_AGENTS]);

export function getAgent(id) {
  return AGENT_REGISTRY.find((agent) => agent.id === id) ?? null;
}

export function getAgentsByKind(kind) {
  return AGENT_REGISTRY.filter((agent) => agent.kind === kind);
}

const HIGH_IMPACT_ACTIONS = new Set([
  "payment.send", "payment.withdraw", "wallet.transfer", "card.issue",
  "credit.approve", "account.close", "identity.change", "secret.read",
]);

/**
 * Policy decision helper. Approval is explicit input from a trusted server-side
 * authorization flow; this function itself never performs the action.
 */
export function evaluateAgentAction({ action, humanApproval = false, stepUpVerified = false } = {}) {
  if (typeof action !== "string" || !action.trim()) {
    return Object.freeze({ allowed:false, reason:"invalid_action", requiresHumanApproval:true });
  }
  if (action === "secret.read") {
    return Object.freeze({ allowed:false, reason:"agents_cannot_read_secrets", requiresHumanApproval:true });
  }
  if (HIGH_IMPACT_ACTIONS.has(action) && (!humanApproval || !stepUpVerified)) {
    return Object.freeze({ allowed:false, reason:"human_approval_and_step_up_required", requiresHumanApproval:true });
  }
  return Object.freeze({ allowed:true, reason:"policy_permits_non_sensitive_action", requiresHumanApproval:false });
}
