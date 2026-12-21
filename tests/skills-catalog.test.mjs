import test from "node:test";
import assert from "node:assert/strict";
import {readdirSync, readFileSync} from "node:fs";
import {fileURLToPath} from "node:url";
import path from "node:path";

const testDir = path.dirname(fileURLToPath(import.meta.url));
const skillsDir = path.resolve(testDir, "../.github/skills/u-arch-uos");
const skills = readdirSync(skillsDir, {withFileTypes:true})
  .filter((entry) => entry.isDirectory())
  .filter((entry) => {
    try {
      readFileSync(path.join(skillsDir, entry.name, "SKILL.md"), "utf8");
      return true;
    } catch {
      return false;
    }
  });

test("U-ARCH/UOS catalog contains exactly 82 skill modules", () => {
  assert.equal(skills.length, 82, `${skills.length} modules found`);
});

test("catalog declares exactly 20 platforms and no public UI/API", () => {
  const catalog = JSON.parse(readFileSync(path.join(skillsDir, "catalog.json"), "utf8"));
  assert.equal(catalog.platform_count, 20);
  assert.equal(catalog.public_api, false);
  assert.equal(catalog.frontend, false);
  assert.deepEqual(catalog.inter_platform_dependencies, []);
});

test("catalog entries are unique and match discovered modules", () => {
  const catalog = JSON.parse(readFileSync(path.join(skillsDir, "catalog.json"), "utf8"));
  const names = catalog.skills.map((entry) => entry.name);
  assert.equal(names.length, 82);
  assert.equal(new Set(names).size, 82);
  assert.deepEqual([...names].sort(), skills.map((entry) => entry.name).sort());
});
