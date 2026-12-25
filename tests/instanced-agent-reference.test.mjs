import test from "node:test";
import assert from "node:assert/strict";
import { readdir, readFile } from "node:fs/promises";
import { join } from "node:path";

const root = new URL("../agents/instanced/", import.meta.url);
async function files(level) {
  return (await readdir(new URL(level + "/", root))).filter(x => x.endsWith(".agent.md"));
}

test("AXIA instantiated agent shells match the owner N0-N5 reference exactly", async () => {
  assert.equal((await files("N0")).length, 1);
  assert.equal((await files("N2")).length, 27);
  assert.equal((await files("N3")).length, 540);
  assert.equal((await files("N4")).length, 2700);
  assert.equal((await files("N5")).length, 135);
  const registry = JSON.parse(await readFile(new URL("registry.json", root), "utf8"));
  assert.deepEqual(registry.counts, {
    N0: 1, N1: 27, N2: 27, N3: 540, N4: 2700,
    N5_active_slots: 135, instantiated_total: 3430, theoretical_pool_max: 20095
  });
  assert.equal(registry.runtime_connected, false);
});

test("N4 profile shell carries all four mandatory occupation mappings", async () => {
  const content = await readFile(new URL("N4/N4-00001.agent.md", root), "utf8");
  for (const field of ["ISCO-08", "ESCO occupation", "O*NET SOC", "ROME"]) assert.match(content, new RegExp(field));
});

test("N5 profile shell carries the required provenance and escalation rules", async () => {
  const content = await readFile(new URL("N5/N5-0001.agent.md", root), "utf8");
  for (const field of ["ESCO skill", "Provenance", "Date de validation", "standard / rare / critique", "0,70", "50 %"]) assert.ok(content.includes(field), field);
});
