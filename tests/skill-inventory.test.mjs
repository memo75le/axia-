import test from "node:test";
import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { readFile } from "node:fs/promises";

test("the complete AXIA Skills inventory is structurally verified", () => {
  const result = spawnSync(process.execPath, ["scripts/verify-skill-inventory.mjs"], {
    cwd: process.cwd(),
    encoding: "utf8",
  });
  assert.equal(result.status, 0, result.stderr || result.stdout);
  assert.match(result.stdout, /Skill inventory verified/);
});

test("the Skills catalogue declares the reconciled 186-file inventory", async () => {
  const catalogue = JSON.parse(await readFile("docs/skills/catalog.json", "utf8"));
  assert.equal(catalogue.counts.total, 186);
  assert.equal(catalogue.counts.existing_uarch_uos, 82);
  assert.equal(catalogue.counts.notion_agent_skills, 54);
  assert.equal(catalogue.counts.adapted_workflow_skills, 15);
  assert.equal(catalogue.counts.existing_copilot, 5);
  assert.equal(catalogue.counts.existing_axia_project_skills, 30);
});