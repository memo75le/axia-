import test from "node:test";
import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";

const root = new URL("../", import.meta.url);
const manifestUrl = new URL("../agents/hierarchy/registry.json", import.meta.url);

test("AXIA hierarchy defines 27 orchestrators and 56 domain agents", async () => {
  const m = JSON.parse(await readFile(manifestUrl, "utf8"));
  assert.equal(m.status, "SCAFFOLD_ONLY");
  assert.equal(m.runtime_connected, false);
  assert.equal(m.orchestrators.length, 27);
  assert.equal(m.domains.length, 56);
  assert.equal(m.hierarchy.orchestrators.platform_count, 20);
  assert.equal(m.hierarchy.orchestrators.transversal_count, 7);
  assert.equal(m.hierarchy.domains.systems, "00-55");
});

test("every scaffolded orchestrator and domain has a matching profile", async () => {
  const m = JSON.parse(await readFile(manifestUrl, "utf8"));
  const paths = [...m.orchestrators.map(x=>x.profile),...m.domains.map(x=>x.profile),m.templates.position_employment,m.templates.rare_competency];
  for (const path of paths) {
    const content = await readFile(new URL(path, root), "utf8");
    assert.match(content, /^---\nname:/);
    assert.match(content, /SCAFFOLD_ONLY/);
  }
});

test("all 20 existing métier profiles remain linked", async () => {
  const m = JSON.parse(await readFile(manifestUrl, "utf8"));
  assert.equal(m.platform_professions.length, 20);
  for (const item of m.platform_professions) {
    assert.ok(item.professions.length > 0, item.platform_code);
    const content = await readFile(new URL("../"+item.agent_file, import.meta.url), "utf8");
    assert.match(content, /^---\nname:/);
  }
});
