import test from "node:test";
import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";

const doc = await readFile(new URL("../docs/security/AXIA-PRODUCTS-THREAT-MODEL-v1.md", import.meta.url), "utf8");

test("product threat model covers every requested AXIA product surface", () => {
  for (const surface of ["Site public et Hub", "AXIA Console", "KimiaPay", "AFRI-K Shop", "AXIA Pilot", "AXIA Assistant", "AXIA Console-Dev", "Backend AXIA Core"]) {
    assert.ok(doc.includes(surface), surface);
  }
});

test("product threat model records the unauthenticated navigation issue and correction", () => {
  assert.match(doc, /GET \/api\/v1\/platforms\/\{code\}\/navigation/);
  assert.match(doc, /menu privé authentifié et filtré/);
  assert.match(doc, /filtre les éléments selon les permissions du principal/);
});

test("product threat model distinguishes documentation from production security evidence", () => {
  assert.match(doc, /ni un audit indépendant/);
  assert.match(doc, /\[À FOURNIR\]/);
  assert.match(doc, /Aucune surface ne passe en production/i);
});