import test from "node:test";
import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";

const manifest = JSON.parse(await readFile(new URL("../agents/business/empty-files-manifest.json", import.meta.url), "utf8"));

test("empty-file audit manifest is internally consistent", () => {
  assert.equal(manifest.counts.zero_byte_blobs, 686);
  assert.equal(manifest.counts.intentional_gitkeep, 138);
  assert.equal(manifest.counts.intentional_python_package_markers, 2);
  assert.equal(manifest.entries.length, 546);
  assert.ok(manifest.entries.every((entry) => entry.size === 0 && !entry.path.endsWith(".gitkeep") && !entry.path.endsWith("__init__.py")));
});
