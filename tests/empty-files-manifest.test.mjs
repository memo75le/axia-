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

test("current empty-file allowlist rejects unknown zero-byte files", async () => {
  const { execFile } = await import("node:child_process");
  const { promisify } = await import("node:util");
  const execFileAsync = promisify(execFile);
  const { stdout } = await execFileAsync(
    process.execPath,
    ["scripts/check-empty-files.mjs"],
    { cwd: new URL("../", import.meta.url) },
  );
  assert.match(stdout, /0 unexpected/);
});
