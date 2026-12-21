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

settings = Settings()
