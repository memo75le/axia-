import test from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";
import {platformSpecifications} from "../src/backend/platform-specifications.js";

test("all 20 platform web directories expose a local non-operational page", () => {
  for (const specification of platformSpecifications) {
    const webDir = path.join("platforms", specification.code, "web");
    const indexFile = path.join(webDir, "index.html");
    const readmeFile = path.join(webDir, "README.md");
    const content = fs.readFileSync(indexFile, "utf8");

    assert.match(content, /<html lang="fr">/);
    assert.match(content, new RegExp(specification.name.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")));
    assert.match(content, /Aucun .*réel|Aucun fournisseur|prototype sandbox|prototype sandbox local/);
    assert.doesNotMatch(content, /\bfetch\s*\(|XMLHttpRequest|<form\b/);
    assert.ok(fs.statSync(readmeFile).isFile());
  }
});
