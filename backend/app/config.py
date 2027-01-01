"""Runtime configuration for the AXIA core."""
from dataclasses import dataclass
import os

@dataclass(frozen=True)
class Settings:
    app_name: str = os.getenv("AXIA_APP_NAME", "AXIA Core")
    environment: str = os.getenv("AXIA_ENV", "development")
    database_url: str = os.getenv("DATABASE_URL", "")
    api_prefix: str = os.getenv("AXIA_API_PREFIX", "/api/v1")
    jwt_public_key: str = os.getenv("AXIA_JWT_PUBLIC_KEY", "").replace("\\n", "\n")
    jwt_issuer: str = os.getenv("AXIA_JWT_ISSUER", "")
    jwt_audience: str = os.getenv("AXIA_JWT_AUDIENCE", "")
    oidc_issuer: str = os.getenv("AXIA_OIDC_ISSUER", "").rstrip("/")
    oidc_client_id: str = os.getenv("AXIA_OIDC_CLIENT_ID", "")
    oidc_client_secret: str = os.getenv("AXIA_OIDC_CLIENT_SECRET", "")
    oidc_redirect_uri: str = os.getenv("AXIA_OIDC_REDIRECT_URI", "")
    session_secret: str = os.getenv("AXIA_SESSION_SECRET", "")
    session_ttl_seconds: int = int(os.getenv("AXIA_SESSION_TTL_SECONDS", "43200"))
    allow_registration: bool = os.getenv("AXIA_ALLOW_REGISTRATION", "false").lower() == "true"
    require_verified_email: bool = os.getenv("AXIA_REQUIRE_VERIFIED_EMAIL", "true").lower() == "true"
    console_url: str = os.getenv("AXIA_CONSOLE_URL", "/console/")

settings = Settings()
