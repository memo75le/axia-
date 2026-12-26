import test from "node:test";
import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";

const registry = JSON.parse(await readFile(new URL("../agents/business/registry.json", import.meta.url), "utf8"));

test("AXIA métier couvre exactement les 20 plateformes canoniques", () => {
  assert.equal(registry.platform_count, 20);
  assert.equal(registry.agent_count, 20);
  assert.equal(registry.domains.length, 20);
  assert.deepEqual(registry.domains.map((d) => d.platform_code), Array.from({length:20}, (_,i) => `MP${String(i+1).padStart(2,"0")}`));
});

test("chaque plateforme possède un agent, un skill et des métiers", async () => {
  for (const domain of registry.domains) {
    assert.ok(domain.professions.length >= 8, domain.platform_code);
    assert.equal(domain.status, "SPECIFICATION_NOT_RUNTIME_CONNECTED");
    const agent = await readFile(new URL("../" + domain.agent_file, import.meta.url), "utf8");
    const skill = await readFile(new URL("../" + domain.skill_file, import.meta.url), "utf8");
    assert.match(agent, /^---\nname: AXIA /);
    assert.match(agent, /Métiers couverts/);
    assert.match(agent, /Limites obligatoires/);
    assert.match(skill, /^---\nname: axia-/);
    assert.match(skill, /Étapes/);
  }
});

test("les domaines à impact élevé déclarent des limites et une validation humaine", async () => {
  for (const slug of ["finance","assurance","sante","defense","industrie","energie","etat"]) {
    const domain = registry.domains.find((item) => item.slug === slug);
    const agent = await readFile(new URL("../" + domain.agent_file, import.meta.url), "utf8");
    assert.match(agent, /validation humaine/i);
  }
});
