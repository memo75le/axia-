import test from "node:test";
import assert from "node:assert/strict";
import { parseUtm, buildTrackedUrl, UTM_TRACKER_SERVICE } from "../src/growth/utm-tracker.js";

test("parses only recognized UTM parameters", () => {
  assert.deepEqual(parseUtm("https://example.org/?utm_source=mail&utm_medium=email&utm_campaign=winter&x=1"), {
    utm_source: "mail",
    utm_medium: "email",
    utm_campaign: "winter",
  });
});

test("parses a query-only string and returns an empty object when no UTM tags exist", () => {
  assert.deepEqual(parseUtm("?utm_source=partner"), { utm_source: "partner" });
  assert.deepEqual(parseUtm("https://example.org/path"), {});
});

test("rejects invalid input, oversized values and control characters", () => {
  assert.equal(parseUtm(null), null);
  assert.equal(parseUtm("x".repeat(4097)), null);
  assert.equal(parseUtm("https://example.org/?utm_source=%00"), null);
  assert.equal(parseUtm("https://example.org/?utm_source=" + "a".repeat(201)), null);
});

test("builds a tracked HTTP URL and preserves unrelated query parameters", () => {
  const result = new URL(buildTrackedUrl("https://example.org/shop?ref=home", {
    utm_source: "newsletter",
    utm_medium: "email",
    utm_campaign: "launch",
  }));
  assert.equal(result.searchParams.get("ref"), "home");
  assert.equal(result.searchParams.get("utm_campaign"), "launch");
});

test("rejects unsupported protocols, unknown keys and invalid values", () => {
  assert.throws(() => buildTrackedUrl("javascript:alert(1)", { utm_source: "x" }), /unsupported_tracking_protocol/);
  assert.throws(() => buildTrackedUrl("https://example.org", { other: "x" }), /unsupported_utm_key/);
  assert.throws(() => buildTrackedUrl("https://example.org", { utm_source: "" }), /invalid_utm_value/);
});

test("links the implementation to the source catalogue without claiming a live integration", () => {
  assert.equal(UTM_TRACKER_SERVICE.sourceServiceId, "SVC-0010");
  assert.equal(UTM_TRACKER_SERVICE.microservice, "growth-service");
  assert.equal(UTM_TRACKER_SERVICE.implementationStatus, "implemented_local_library");
});
