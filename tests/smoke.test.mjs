import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { products, pillars, principles } from "../src/content.js";

test("product identifiers are unique", () => {
  const ids = products.map(p => p.id);
  assert.equal(new Set(ids).size, ids.length);
  assert.ok(ids.length >= 5);
});

test("product routes are internal", () =>
  products.forEach(p => assert.match(p.route, /^\/[a-z0-9-]+$/)));

test("content pillars and principles exist", () => {
  assert.ok(pillars.length >= 3);
  assert.ok(principles.length >= 3);
});

test("KimiaPay remains a non-transactional preparation interface", () => {
  const html = readFileSync(new URL("../apps/kimia-pay/index.html", import.meta.url), "utf8");
  const js = readFileSync(new URL("../apps/kimia-pay/app.js", import.meta.url), "utf8");
  assert.match(html, /Aucun compte, solde ou prestataire n'est connecté/);
  assert.match(html, /Aucun dépôt, retrait, transfert, ordre de trading ou investissement réel ne peut être effectué/);
  assert.match(html, /Tous ces services relèvent d'AXIA Banques et sont regroupés dans KimiaPay/);
  assert.match(js, /aucun service financier connecté/);
  assert.doesNotMatch(html, /<form\b|type=["']submit["']/i);
});

test("README does not claim production", () => {
  const readme = readFileSync(new URL("../README.md", import.meta.url), "utf8");
  assert.match(readme, /ne prouve pas la mise en production/);
});
