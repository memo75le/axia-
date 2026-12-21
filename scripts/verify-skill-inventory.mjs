import fs from "node:fs";
import path from "node:path";

const root = process.cwd();
const skillsRoot = path.join(root, ".github", "skills");
function walk(dir) {
  return fs.readdirSync(dir, { withFileTypes: true }).flatMap((entry) => {
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) return walk(full);
    return entry.isFile() && entry.name === "SKILL.md" ? [full] : [];
  });
}
const files = walk(skillsRoot);
const relative = files.map((file) => path.relative(root, file).replaceAll(path.sep, "/"));
const count = (prefix) => relative.filter((file) => file.startsWith(prefix)).length;
const expected = {
  total: 156,
  uarch: 82,
  agents: 54,
  workflows: 15,
  copilot: 5,
};
const actual = {
  total: files.length,
  uarch: count(".github/skills/u-arch-uos/"),
  agents: count(".github/skills/axia-agents/"),
  workflows: count(".github/skills/axia-workflows/"),
  copilot: count(".github/skills/") - count(".github/skills/u-arch-uos/") - count(".github/skills/axia-agents/") - count(".github/skills/axia-workflows/"),
};
const names = [];
for (const file of files) {
  const text = fs.readFileSync(file, "utf8");
  const match = text.match(/^name:\s*([a-z0-9][a-z0-9-]*)\s*$/m);
  if (!match) throw new Error(`Missing valid frontmatter name: ${path.relative(root, file)}`);
  names.push(match[1]);
}
const duplicates = names.filter((name, index) => names.indexOf(name) !== index);
if (duplicates.length) throw new Error(`Duplicate skill names: ${[...new Set(duplicates)].join(", ")}`);
for (const [key, value] of Object.entries(expected)) {
  if (actual[key] !== value) throw new Error(`${key}: expected ${value}, found ${actual[key]}`);
}
console.log("Skill inventory verified:", actual);
