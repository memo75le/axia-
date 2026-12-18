import test from "node:test";
import assert from "node:assert/strict";
import {
  getConnectDirectory,
  searchConnectDirectory,
  getConnectDirectorySummary
} from "../src/connect/catalog.js";

test("Connect directory exposes all 20 registered public platforms", () => {
  const directory = getConnectDirectory();
  assert.equal(directory.length, 20);
  assert.equal(new Set(directory.map(item => item.id)).size, 20);
  assert.ok(directory.every(item => item.name.startsWith("AXIA ")));
});

test("directory search is accent-insensitive and matches code or name", () => {
  assert.equal(searchConnectDirectory({ query: "education" })[0].name, "AXIA Éducation");
  assert.equal(searchConnectDirectory({ query: "MP09" })[0].name, "AXIA Connect");
  assert.equal(searchConnectDirectory({ query: "finance" })[0].id, "mp01-finance");
});

test("pole filter returns only platforms assigned to the selected pole", () => {
  const poleD = searchConnectDirectory({ poleId: "pole-d" });
  assert.equal(poleD.length, 4);
  assert.ok(poleD.every(item => item.poleId === "pole-d"));
});

test("combined search and pole filter can return an empty result", () => {
  assert.deepEqual(searchConnectDirectory({ query: "Finance", poleId: "pole-b" }), []);
});

test("directory summary confirms the expected registry shape", () => {
  assert.deepEqual(getConnectDirectorySummary(), {
    platformCount: 20,
    poleCount: 4,
    assignmentsValid: true
  });
});
