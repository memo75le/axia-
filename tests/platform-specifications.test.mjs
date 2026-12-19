import test from "node:test";
import assert from "node:assert/strict";
import {platformSpecifications, validatePlatformSpecifications} from "../src/backend/platform-specifications.js";

test("all 20 AXIA platforms have a specification", () => {
  const result = validatePlatformSpecifications();
  assert.equal(result.valid, true, result.errors.join("\n"));
  assert.equal(platformSpecifications.length, 20);
  assert.equal(new Set(platformSpecifications.map((item) => item.code)).size, 20);
});

test("each specification has a suite, mission, capabilities and explicit owners to assign", () => {
  for (const item of platformSpecifications) {
    assert.ok(item.suiteId, item.code);
    assert.ok(item.mission, item.code);
    assert.ok(item.capabilities.length > 0, item.code);
    assert.equal(item.businessOwner, "À désigner");
    assert.equal(item.technicalOwner, "À désigner");
  }
});

test("all platform API contracts remain blocked on original source material", () => {
  for (const item of platformSpecifications) {
    assert.equal(item.apiContracts, "À FOURNIR — source API originale requise");
  }
});

test("sensitive domains declare data classes and boundaries", () => {
  for (const item of platformSpecifications) {
    assert.ok(item.dataClasses.length > 0, item.code);
    assert.ok(item.boundary.length > 20, item.code);
  }
});

test("Commerce and Leisure do not become payment authorities", () => {
  for (const code of ["MP16", "MP19"]) {
    const item = platformSpecifications.find((spec) => spec.code === code);
    assert.match(item.boundary, /AXIA Finance/);
  }
});
