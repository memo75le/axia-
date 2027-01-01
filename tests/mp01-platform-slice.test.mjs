import test from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";

const platformDir = path.join("platforms", "MP01");
const webFile = path.join(platformDir, "web", "index.html");

test("MP01 provides an accessible local information interface", () => {
  const content = fs.readFileSync(webFile, "utf8");

  assert.match(content, /<html lang="fr">/);
  assert.match(content, /<h1>AXIA Finance<\/h1>/);
  assert.match(content, /prototype sandbox local/);
  assert.match(content, /Aucun paiement, transfert réel/);
  assert.doesNotMatch(content, /\bfetch\s*\(/);
  assert.doesNotMatch(content, /\bXMLHttpRequest\b/);
});

test("MP01 documentation exposes domain, API and test boundaries", () => {
  for (const relativePath of ["README.md", "domain/README.md", "api/README.md", "tests/README.md"]) {
    assert.ok(fs.statSync(path.join(platformDir, relativePath)).isFile());
  }

  const manifest = fs.readFileSync(path.join(platformDir, "PLATFORM_COMPLETION.yaml"), "utf8");
  assert.match(manifest, /platform_code: "MP01"/);
  assert.match(manifest, /platform_id: "mp01-finance"/);
  assert.match(manifest, /canonical_name: "AXIA Finance"/);
  assert.match(manifest, /provider_contracts_verified: false/);
  assert.match(manifest, /real_world_operations_enabled: false/);
});
