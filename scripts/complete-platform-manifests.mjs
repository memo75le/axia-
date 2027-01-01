import fs from "node:fs";
import path from "node:path";
import {platformSpecifications} from "../src/backend/platform-specifications.js";

const platformsDir = path.resolve("platforms");

function yamlList(values) {
  if (values.length === 0) return "[]";
  return `[${values.map((value) => JSON.stringify(value)).join(", ")}]`;
}

for (const specification of platformSpecifications) {
  const directory = path.join(platformsDir, specification.code);
  fs.mkdirSync(directory, {recursive: true});

  const content = `# AXIA PLATFORM COMPLETION SPEC
platform_id: "${specification.platformId}"
platform_code: "${specification.code}"
canonical_name: "${specification.name}"
status: SCAFFOLD_ONLY
implementation_status: NOT_STARTED
product_owner: null
business_scope: ${yamlList(specification.capabilities)}
user_roles: []
user_journeys: []
web_application: "platforms/${specification.code}/web"
api_contracts: "À FOURNIR — source API originale requise"
domain_model: "platforms/${specification.code}/domain"
tests: "platforms/${specification.code}/tests"
required_transversal_services: ${yamlList(specification.sharedDependencies)}
data_classification: ${yamlList(specification.dataClasses)}
jurisdictions: []
external_providers: []
provider_contracts_verified: false
real_world_operations_enabled: false
acceptance_gates:
  - business_requirements_approved
  - api_and_data_contracts_reviewed
  - identity_and_authorization_verified
  - persistence_and_migrations_tested
  - unit_integration_contract_security_and_e2e_tests_pass
  - monitoring_backup_restore_and_rollback_verified
  - legal_regulatory_and_owner_approvals_recorded
  - end_to_end_user_acceptance_signed
`;

  fs.writeFileSync(path.join(directory, "PLATFORM_COMPLETION.yaml"), content);
}

console.log(`AXIA platform manifests reconciled: ${platformSpecifications.length}`);
