import test from "node:test";
import assert from "node:assert/strict";
import { publicPlatforms, internalPoles, validatePlatformRegistry } from "../src/platforms.js";

test("AXIA exposes exactly twenty uniquely identified public platforms", () => {
  assert.equal(publicPlatforms.length, 20);
  assert.equal(new Set(publicPlatforms.map(p => p.code)).size, 20);
  assert.deepEqual(publicPlatforms.map(p => p.code), Array.from({length:20}, (_,i) => "MP" + String(i+1).padStart(2,"0")));
});

test("the four poles are internal groupings and cover each public platform once", () => {
  assert.equal(internalPoles.length, 4);
  const assigned = internalPoles.flatMap(p => p.platformIds);
  assert.equal(assigned.length, 20);
  assert.equal(new Set(assigned).size, 20);
  assert.deepEqual(validatePlatformRegistry(), {
    valid: true, platformCount: 20, poleCount: 4, unassigned: [], unknownAssignments: []
  });
});

test("official platform names and pole assignments are preserved", () => {
  const byCode = Object.fromEntries(publicPlatforms.map(p => [p.code, p]));
  assert.equal(byCode.MP01.name, "AXIA Finance");
  assert.equal(byCode.MP09.name, "AXIA Connect");
  assert.equal(byCode.MP10.name, "AXIA Industrie");
  assert.equal(byCode.MP12.name, "AXIA Défense");
  assert.equal(byCode.MP16.name, "AXIA Commerce");
  assert.equal(byCode.MP17.name, "AXIA État");
  assert.equal(byCode.MP01.poleId, "pole-a");
  assert.equal(byCode.MP20.poleId, "pole-b");
  assert.equal(byCode.MP10.poleId, "pole-c");
  assert.equal(byCode.MP15.poleId, "pole-d");
});

test("the public catalogue is rendered separately from internal governance poles", async () => {
  const { readFile } = await import("node:fs/promises");
  const app = await readFile(new URL("../src/app.js", import.meta.url), "utf8");
  assert.ok(app.includes("publicPlatforms.map(publicPlatformCard)"));
  assert.ok(app.includes("internalPoles.map((p,index)=>poleSummary(p,index))"));
  assert.ok(app.includes("20 plateformes publiques"));
  assert.ok(app.includes("4 pôles internes"));
});
