import test from "node:test";
import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";

test("AXIA world taxonomy reserves 40 global sector agent shells", async () => {
  const registry = JSON.parse(await readFile(new URL("../agents/world-taxonomy/registry.json", import.meta.url), "utf8"));
  assert.equal(registry.status, "EMPTY_SCAFFOLD");
  assert.equal(registry.sector_families.length, 40);
  assert.equal(registry.isco_08_major_groups.length, 10);
  for (const group of registry.isco_08_major_groups) {
    const profile = await readFile(new URL("../" + group.agent_file, import.meta.url), "utf8");
    assert.match(profile, /status: SCAFFOLD_ONLY/);
    assert.match(profile, /runtime_connected: false/);
  }

  for (const sector of registry.sector_families) {
    const profile = await readFile(new URL("../" + sector.agent_file, import.meta.url), "utf8");
    assert.match(profile, /status: SCAFFOLD_ONLY/);
    assert.match(profile, /runtime_connected: false/);
  }
});
