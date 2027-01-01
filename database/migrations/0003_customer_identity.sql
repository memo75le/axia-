-- AXIA customer identity lifecycle v1.
-- Apply after 0001_core.sql using the normal migration process.
BEGIN;
ALTER TABLE axia.user_identities
  ADD COLUMN IF NOT EXISTS email TEXT,
  ADD COLUMN IF NOT EXISTS phone_number TEXT,
  ADD COLUMN IF NOT EXISTS display_name TEXT,
  ADD COLUMN IF NOT EXISTS username TEXT,
  ADD COLUMN IF NOT EXISTS phone_verified BOOLEAN NOT NULL DEFAULT FALSE,
  ADD COLUMN IF NOT EXISTS status TEXT NOT NULL DEFAULT 'active'
    CHECK (status IN ('active','suspended','closed'));
CREATE UNIQUE INDEX IF NOT EXISTS uq_user_identities_username
  ON axia.user_identities (lower(username)) WHERE username IS NOT NULL;
CREATE INDEX IF NOT EXISTS idx_user_identities_email
  ON axia.user_identities (lower(email)) WHERE email IS NOT NULL;

ALTER TABLE axia.organizations
  ADD COLUMN IF NOT EXISTS organization_type TEXT NOT NULL DEFAULT 'company'
    CHECK (organization_type IN ('personal','company','nonprofit','public','partner','seller')),
  ADD COLUMN IF NOT EXISTS slug TEXT;
CREATE UNIQUE INDEX IF NOT EXISTS uq_organizations_slug
  ON axia.organizations (slug) WHERE slug IS NOT NULL;

CREATE TABLE IF NOT EXISTS axia.identity_sessions (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_identity_id UUID NOT NULL REFERENCES axia.user_identities(id) ON DELETE CASCADE,
  organization_id UUID NOT NULL REFERENCES axia.organizations(id) ON DELETE CASCADE,
  token_hash CHAR(64) NOT NULL UNIQUE,
  csrf_hash CHAR(64) NOT NULL,
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  expires_at TIMESTAMPTZ NOT NULL,
  revoked_at TIMESTAMPTZ,
  last_seen_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  user_agent TEXT NOT NULL DEFAULT ''
);
CREATE INDEX IF NOT EXISTS idx_identity_sessions_identity
  ON axia.identity_sessions (user_identity_id, expires_at DESC);

CREATE TABLE IF NOT EXISTS axia.organization_invitations (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  organization_id UUID NOT NULL REFERENCES axia.organizations(id) ON DELETE CASCADE,
  email TEXT NOT NULL,
  role_code TEXT NOT NULL CHECK (role_code IN ('admin','operator','viewer')),
  token_hash CHAR(64) NOT NULL UNIQUE,
  invited_by UUID NOT NULL REFERENCES axia.user_identities(id),
  expires_at TIMESTAMPTZ NOT NULL,
  accepted_at TIMESTAMPTZ,
  revoked_at TIMESTAMPTZ,
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
CREATE INDEX IF NOT EXISTS idx_org_invitations_email
  ON axia.organization_invitations (lower(email), expires_at DESC);

CREATE TABLE IF NOT EXISTS axia.platform_entitlements (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  organization_id UUID NOT NULL REFERENCES axia.organizations(id) ON DELETE CASCADE,
  platform_code TEXT NOT NULL REFERENCES axia.platform_catalog(code),
  plan_code TEXT NOT NULL DEFAULT 'free',
  environment TEXT NOT NULL DEFAULT 'production' CHECK (environment IN ('development','staging','production')),
  status TEXT NOT NULL DEFAULT 'pending' CHECK (status IN ('pending','active','suspended','revoked','expired')),
  approved_by UUID REFERENCES axia.user_identities(id),
  approved_at TIMESTAMPTZ,
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  UNIQUE (organization_id, platform_code, environment)
);

CREATE TABLE IF NOT EXISTS axia.platform_access_requests (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  organization_id UUID NOT NULL REFERENCES axia.organizations(id) ON DELETE CASCADE,
  requested_by UUID NOT NULL REFERENCES axia.user_identities(id),
  platform_code TEXT NOT NULL REFERENCES axia.platform_catalog(code),
  use_case TEXT NOT NULL CHECK (length(use_case) BETWEEN 10 AND 2000),
  status TEXT NOT NULL DEFAULT 'pending' CHECK (status IN ('pending','approved','rejected','withdrawn')),
  reviewed_by UUID REFERENCES axia.user_identities(id),
  reviewed_at TIMESTAMPTZ,
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
CREATE INDEX IF NOT EXISTS idx_platform_access_requests_org
  ON axia.platform_access_requests (organization_id, created_at DESC);
COMMIT;
