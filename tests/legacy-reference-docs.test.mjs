import test from "node:test";
import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
const root = new URL("../AXIA_IMPERIUM_KIMIA_GLOBAL/12_DOCUMENTATION/", import.meta.url);
const names = ["architecture.md","api.md","monetisation.md","neurones.md","roadmap.md","securite.md"];
test("les six références historiques AXIA ne sont plus vides", async () => {
  for (const name of names) {
    const content = await readFile(new URL(name, root), "utf8");
    assert.ok(content.trim().length > 200, name);
  }
});
