import test from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";
import {platformSpecifications} from "../src/backend/platform-specifications.js";

test("all 20 platform manifests use canonical identities and remain non-operational", () => {
  for (const specification of platformSpecifications) {
    const file = path.join("platforms", specification.code, "PLATFORM_COMPLETION.yaml");
    const content = fs.readFileSync(file, "utf8");

    assert.match(content, new RegExp(`platform_id: "${specification.platformId}"`));
    assert.match(content, new RegExp(`platform_code: "${specification.code}"`));
    assert.match(content, new RegExp(`canonical_name: "${specification.name}"`));
    assert.match(content, /status: SCAFFOLD_ONLY/);
    assert.match(content, /provider_contracts_verified: false/);
    assert.match(content, /real_world_operations_enabled: false/);
    assert.doesNotMatch(content, /SEE_MPXX_DIRECTORY|SEE_PLATFORM_COMPLETION_REGISTER|platforms\/MPXX/);
  }
});
