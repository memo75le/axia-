import test from "node:test";
import { readFileSync } from "node:fs";
import { Script } from "node:vm";
import assert from "node:assert/strict";
import { randomBytes } from "node:crypto";
import { businessEntities, businessEntityIds } from "../src/business-entities.js";
import { decryptAes256Gcm, decodeAes256Key, encryptAes256Gcm } from "../src/security/crypto.js";

test("the 12 AXIA business entities retain their official names and unique IDs", () => {
  assert.equal(businessEntities.length, 12);
  assert.equal(new Set(businessEntityIds).size, 12);
  assert.deepEqual(businessEntityIds, ["banques","imna","solar","ia","asj","invest","dev","adt","shop","agri","btp","media"]);
  for (const entity of businessEntities) {
    assert.ok(entity.name && entity.description && entity.modules.length > 0);
    assert.equal(entity.id, entity.id.toLowerCase());
  }
});

test("AES-256-GCM encrypts and decrypts with authenticated additional data", () => {
  const key = randomBytes(32);
  const aad = Buffer.from("entity_id=banques");
  const envelope = encryptAes256Gcm("AXIA secret", key, { aad });
  assert.equal(decryptAes256Gcm(envelope, key, { aad }).toString(), "AXIA secret");
});

test("AES-256-GCM rejects ciphertext or associated-data tampering", () => {
  const key = randomBytes(32);
  const envelope = encryptAes256Gcm("private record", key, { aad: "entity_id=imna" });
  assert.throws(() => decryptAes256Gcm(envelope, key, { aad: "entity_id=solar" }));
  const parts = envelope.split(".");
  parts[3] = Buffer.from("tampered").toString("base64url");
  assert.throws(() => decryptAes256Gcm(parts.join("."), key, { aad: "entity_id=imna" }));
});

test("AES-GCM uses a fresh random nonce for each encryption", () => {
  const key = randomBytes(32);
  const nonces = new Set(Array.from({length: 100}, () => encryptAes256Gcm("same", key).split(".")[1]));
  assert.equal(nonces.size, 100);
});

test("key decoder rejects missing or incorrectly sized key material", () => {
  assert.throws(() => decodeAes256Key(""));
  assert.throws(() => decodeAes256Key(Buffer.from("short").toString("base64")));
  assert.equal(decodeAes256Key(randomBytes(32).toString("base64")).length, 32);
});

test("inline JavaScript in the AXIA console, entity portal and Nolva parses cleanly", () => {
  for (const file of ["../apps/axia-console/index.html","../apps/axia-entities/index.html","../apps/axia-nolva/index.html"]) {
    const html = readFileSync(new URL(file, import.meta.url), "utf8");
    const scripts = [...html.matchAll(/<script(?:\s[^>]*)?>([\s\S]*?)<\/script>/gi)];
    assert.ok(scripts.length > 0, file + " must contain an inline script");
    for (const script of scripts) new Script(script[1], { filename: file });
  }
});
