import { createCipheriv, createDecipheriv, randomBytes } from "node:crypto";

const ALGORITHM = "aes-256-gcm";
const NONCE_BYTES = 12;
const TAG_BYTES = 16;
const VERSION = "v1";

function assertKey(key) {
  if (!Buffer.isBuffer(key) || key.length !== 32) {
    throw new TypeError("AXIA encryption key must be a 32-byte Buffer supplied by a secret manager.");
  }
}

function asBuffer(value) {
  return Buffer.isBuffer(value) ? value : Buffer.from(value);
}

/**
 * Authenticated encryption for server-side data only.
 * The caller owns key provisioning, rotation, storage and access control.
 */
export function encryptAes256Gcm(plaintext, key, { aad = Buffer.alloc(0) } = {}) {
  assertKey(key);
  const nonce = randomBytes(NONCE_BYTES);
  const cipher = createCipheriv(ALGORITHM, key, nonce, { authTagLength: TAG_BYTES });
  const additionalData = asBuffer(aad);
  if (additionalData.length) cipher.setAAD(additionalData);
  const ciphertext = Buffer.concat([cipher.update(asBuffer(plaintext)), cipher.final()]);
  const tag = cipher.getAuthTag();
  return [VERSION, nonce.toString("base64url"), tag.toString("base64url"), ciphertext.toString("base64url")].join(".");
}

/** Throws if the payload, key, authentication tag or associated data is invalid. */
export function decryptAes256Gcm(envelope, key, { aad = Buffer.alloc(0) } = {}) {
  assertKey(key);
  if (typeof envelope !== "string") throw new TypeError("Encrypted envelope must be a string.");
  const parts = envelope.split(".");
  if (parts.length !== 4 || parts[0] !== VERSION) throw new Error("Unsupported or malformed encrypted envelope.");
  const nonce = Buffer.from(parts[1], "base64url");
  const tag = Buffer.from(parts[2], "base64url");
  const ciphertext = Buffer.from(parts[3], "base64url");
  if (nonce.length !== NONCE_BYTES || tag.length !== TAG_BYTES) throw new Error("Malformed AES-GCM envelope.");
  const decipher = createDecipheriv(ALGORITHM, key, nonce, { authTagLength: TAG_BYTES });
  const additionalData = asBuffer(aad);
  if (additionalData.length) decipher.setAAD(additionalData);
  decipher.setAuthTag(tag);
  return Buffer.concat([decipher.update(ciphertext), decipher.final()]);
}

/** Decode a key delivered by a secret manager/environment; never generate a production key in source. */
export function decodeAes256Key(base64Key) {
  if (typeof base64Key !== "string" || !base64Key.trim()) throw new Error("AXIA_DATA_ENCRYPTION_KEY is not configured.");
  const key = Buffer.from(base64Key, "base64");
  assertKey(key);
  return key;
}
