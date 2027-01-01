import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { stat } from "node:fs/promises";
import { resolve } from "node:path";

const root = resolve(import.meta.dirname, "..");
const allowedEmptyFiles = new Set([
  "AXIA_IMPERIUM_KIMIA_GLOBAL/.env.example",
  "AXIA_IMPERIUM_KIMIA_GLOBAL/.gitignore",
  "orchestration/agents/__init__.py",
  "orchestration/runtime/__init__.py",
]);

const output = execFileSync("git", ["ls-files", "-z"], { cwd: root });
const trackedFiles = output.toString("utf8").split("\0").filter(Boolean);
const emptyFiles = [];

for (const path of trackedFiles) {
  const details = await stat(resolve(root, path));
  if (details.isFile() && details.size === 0) emptyFiles.push(path);
}

const unexpected = emptyFiles.filter((path) => !allowedEmptyFiles.has(path));
const missingAllowlistEntries = [...allowedEmptyFiles].filter(
  (path) => !trackedFiles.includes(path),
);

assert.deepEqual(
  missingAllowlistEntries,
  [],
  `Missing allowlist entries: ${missingAllowlistEntries.join(", ")}`,
);
assert.deepEqual(
  unexpected,
  [],
  `Unexpected tracked empty files: ${unexpected.join(", ")}`,
);

console.log(
  `AXIA empty-file audit: ${emptyFiles.length} allowed empty files, 0 unexpected.`,
);
