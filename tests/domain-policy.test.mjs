import test from "node:test";
import assert from "node:assert/strict";
import {authorizeDomainAction} from "../src/backend/domain-policy.js";

const base = {
  subject: {
    tenantId: "tenant-a",
    permissions: ["MP03:record:read"],
    allowedDataClasses: ["health"]
  },
  resource: {
    tenantId: "tenant-a",
    platformCode: "MP03",
    dataClass: "health"
  },
  action: "record:read"
};

test("allows an explicitly granted action inside the same tenant and data class", () => {
  assert.deepEqual(authorizeDomainAction(base), {allowed: true, code: "ALLOW"});
});

test("denies access across tenant boundaries", () => {
  const result = authorizeDomainAction({...base, resource: {...base.resource, tenantId: "tenant-b"}});
  assert.equal(result.allowed, false);
  assert.equal(result.code, "TENANT_MISMATCH");
});

test("denies actions without an explicit platform permission", () => {
  const result = authorizeDomainAction({...base, action: "record:write"});
  assert.equal(result.allowed, false);
  assert.equal(result.code, "PERMISSION_REQUIRED");
});

test("denies data classes not explicitly cleared for the subject", () => {
  const result = authorizeDomainAction({...base, resource: {...base.resource, dataClass: "restricted"}});
  assert.equal(result.allowed, false);
  assert.equal(result.code, "DATA_CLASS_DENIED");
});

test("keeps payment authority exclusive to AXIA Finance", () => {
  const payment = {...base, action: "payment:create", subject: {...base.subject, permissions: ["MP16:payment:create"]}, resource: {...base.resource, platformCode: "MP16", dataClass: "financial-reference"}};
  const result = authorizeDomainAction(payment);
  assert.equal(result.allowed, false);
  assert.equal(result.code, "FINANCE_AUTHORITY_REQUIRED");
});

test("allows a payment action only when MP01 permission and financial clearance are present", () => {
  const payment = {...base, action: "payment:create", subject: {...base.subject, permissions: ["MP01:payment:create"], allowedDataClasses: ["financial"]}, resource: {...base.resource, platformCode: "MP01", dataClass: "financial"}};
  assert.deepEqual(authorizeDomainAction(payment), {allowed: true, code: "ALLOW"});
});

test("fails closed for malformed or incomplete requests", () => {
  for (const request of [null, {}, {...base, subject: null}, {...base, resource: null}, {...base, action: ""}]) {
    const result = authorizeDomainAction(request);
    assert.equal(result.allowed, false);
    assert.equal(result.code, "INVALID_REQUEST");
  }
});
