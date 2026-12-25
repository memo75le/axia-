import test from "node:test";
import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";

const html = await readFile(new URL("../apps/axia-client-portal/index.html", import.meta.url), "utf8");

test("AXIA client portal separates personal, developer and business spaces", () => {
  assert.match(html, /value="personal"/);
  assert.match(html, /value="developer"/);
  assert.match(html, /value="business"/);
  assert.match(html, /AXIA Particulier|Particulier/);
  assert.match(html, /Développeur API/);
  assert.match(html, /Entreprise & partenaire/);
});

test("prototype clearly labels demo data and disables sensitive actions", () => {
  assert.match(html, /MODE DÉMONSTRATION/);
  assert.match(html, /données de démonstration/);
  assert.match(html, /disabled/);
  assert.match(html, /Aucune clé secrète n'est générée/);
});

test("prototype does not invent backend routes or expose API secrets", () => {
  assert.doesNotMatch(html, /fetch\s*\(/);
  assert.doesNotMatch(html, /https?:\/\/[^\s"'<>]+\/api\//i);
  assert.doesNotMatch(html, /sk_live_[A-Za-z0-9]+/);
  assert.doesNotMatch(html, /client_secret\s*[:=]/i);
});

test("prototype includes mobile responsive layout and accessible page landmarks", () => {
  assert.match(html, /@media\(max-width:650px\)/);
  assert.match(html, /<main class="content"/);
  assert.match(html, /aria/);
});
