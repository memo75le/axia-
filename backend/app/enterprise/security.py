"""AXIA Enterprise Core — Security & Cryptography primitives.

Enforces section 2.4 of AXIA_DOCUMENTATION_TECHNIQUE_PLATEFORMES.md:
- Passwords & PINs hashed with Argon2id and verified on every login.
- No hardcoded secrets: secret keys must be configured explicitly (>= 32 bytes).
- AES-256-GCM authenticated encryption for KYC document numbers & sensitive PII.
- Short-lived access tokens (15 minutes) + revocable refresh tokens (SHA-256 hashed).
- Standard API error envelope {code, message, request_id}.
"""
from __future__ import annotations

import base64
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
import hashlib
import hmac
import os
import secrets
from typing import Any

from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError, InvalidHashError
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
import jwt

MIN_SECRET_BYTES = 32
ACCESS_TOKEN_TTL_SECONDS = 15 * 60       # 15 minutes
REFRESH_TOKEN_TTL_SECONDS = 7 * 86400    # 7 days

_hasher = PasswordHasher(
    time_cost=2,
    memory_cost=65536,
    parallelism=2,
    hash_len=32,
    salt_len=16,
)


class SecurityConfigError(RuntimeError):
    """Raised when mandatory runtime secrets are absent or weak."""


class CryptoError(ValueError):
    """Raised on decryption or authentication tag failure."""


@dataclass(frozen=True)
class EnterpriseSecrets:
    jwt_signing_key: str
    pii_encryption_key: bytes

    @classmethod
    def from_env(cls, env: dict[str, str] | None = None) -> "EnterpriseSecrets":
        source = env if env is not None else os.environ
        jwt_key = (source.get("AXIA_ENTERPRISE_JWT_SECRET") or "").strip()
        if len(jwt_key.encode("utf-8")) < MIN_SECRET_BYTES:
            raise SecurityConfigError(
                f"AXIA_ENTERPRISE_JWT_SECRET must be set with at least {MIN_SECRET_BYTES} bytes"
            )
        raw_pii = (source.get("AXIA_PII_ENCRYPTION_KEY") or "").strip()
        if len(raw_pii.encode("utf-8")) < MIN_SECRET_BYTES:
            raise SecurityConfigError(
                f"AXIA_PII_ENCRYPTION_KEY must be set with at least {MIN_SECRET_BYTES} bytes"
            )
        if jwt_key == raw_pii:
            raise SecurityConfigError(
                "AXIA_ENTERPRISE_JWT_SECRET and AXIA_PII_ENCRYPTION_KEY must be distinct"
            )
        derived_aes_key = hashlib.sha256(raw_pii.encode("utf-8")).digest()
        return cls(jwt_signing_key=jwt_key, pii_encryption_key=derived_aes_key)


def hash_password(plain: str) -> str:
    if not isinstance(plain, str) or len(plain) < 8:
        raise ValueError("Password must be at least 8 characters")
    return _hasher.hash(plain)


def verify_password(plain: str, password_hash: str) -> bool:
    if not plain or not password_hash:
        return False
    try:
        return _hasher.verify(password_hash, plain)
    except (VerifyMismatchError, InvalidHashError):
        return False


def hash_pin(pin: str) -> str:
    if not isinstance(pin, str) or not pin.isdigit() or not (4 <= len(pin) <= 6):
        raise ValueError("PIN must be 4 to 6 digits")
    return _hasher.hash(pin)


def verify_pin(pin: str, pin_hash: str | None) -> bool:
    if not pin or not pin_hash:
        return False
    try:
        return _hasher.verify(pin_hash, pin)
    except (VerifyMismatchError, InvalidHashError):
        return False


def hash_token(raw_token: str) -> str:
    return hashlib.sha256(raw_token.encode("utf-8")).hexdigest()


def generate_otp_code() -> str:
    return f"{secrets.randbelow(1_000_000):06d}"


def hash_otp(phone: str, code: str, signing_key: str) -> str:
    return hmac.new(
        signing_key.encode("utf-8"),
        f"{phone.strip()}:{code.strip()}".encode("utf-8"),
        hashlib.sha256,
    ).hexdigest()


def verify_otp(phone: str, code: str, expected_hash: str, signing_key: str) -> bool:
    computed = hash_otp(phone, code, signing_key)
    return hmac.compare_digest(computed, expected_hash)


def encrypt_pii(plaintext: str, aes_key: bytes, associated_data: bytes = b"axia-kyc-v1") -> str:
    if len(aes_key) != 32:
        raise CryptoError("AES-256-GCM requires a 32-byte key")
    nonce = secrets.token_bytes(12)
    ciphertext = AESGCM(aes_key).encrypt(nonce, plaintext.encode("utf-8"), associated_data)
    return base64.urlsafe_b64encode(nonce + ciphertext).decode("ascii")


def decrypt_pii(token: str, aes_key: bytes, associated_data: bytes = b"axia-kyc-v1") -> str:
    if len(aes_key) != 32:
        raise CryptoError("AES-256-GCM requires a 32-byte key")
    try:
        # Strict decoding rejects ignored trailing data and non-Base64 characters.
        raw = base64.b64decode(token.encode("ascii"), altchars=b"-_", validate=True)
        if len(raw) < 28:
            raise CryptoError("Encrypted payload too short")
        nonce, ciphertext = raw[:12], raw[12:]
        plain = AESGCM(aes_key).decrypt(nonce, ciphertext, associated_data)
        return plain.decode("utf-8")
    except Exception as exc:
        raise CryptoError("Failed to decrypt PII payload") from exc


def issue_access_token(
    *,
    user_id: str,
    role: str,
    session_id: str,
    signing_key: str,
    now: datetime | None = None,
) -> str:
    ts = now or datetime.now(timezone.utc)
    payload: dict[str, Any] = {
        "sub": user_id,
        "role": role,
        "sid": session_id,
        "typ": "access",
        "iat": int(ts.timestamp()),
        "exp": int((ts + timedelta(seconds=ACCESS_TOKEN_TTL_SECONDS)).timestamp()),
    }
    return jwt.encode(payload, signing_key, algorithm="HS256")


def decode_access_token(token: str, signing_key: str) -> dict[str, Any]:
    claims = jwt.decode(
        token,
        signing_key,
        algorithms=["HS256"],
        options={"require": ["sub", "role", "sid", "typ", "iat", "exp"]},
    )
    if claims.get("typ") != "access":
        raise jwt.InvalidTokenError("Expected access token")
    return claims


def generate_refresh_token() -> tuple[str, str]:
    raw = secrets.token_urlsafe(48)
    return raw, hash_token(raw)
