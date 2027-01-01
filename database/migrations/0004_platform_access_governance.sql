-- AXIA platform access governance v1.
-- Platform administrators are provisioned by a trusted database operator only.
-- Organization owners/admins are customers and do not become AXIA platform admins.
BEGIN;

CREATE TABLE IF NOT EXISTS axia.platform_admins (
  user_identity_id UUID PRIMARY KEY REFERENCES axia.user_identities(id) ON DELETE CASCADE,
  granted_by UUID REFERENCES axia.user_identities(id) ON DELETE SET NULL,
  granted_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  revoked_at TIMESTAMPTZ,
  note TEXT NOT NULL DEFAULT ''
);

CREATE INDEX IF NOT EXISTS idx_platform_admins_active
  ON axia.platform_admins (user_identity_id) WHERE revoked_at IS NULL;

ALTER TABLE axia.platform_access_requests
  ADD COLUMN IF NOT EXISTS review_note TEXT NOT NULL DEFAULT '';

CREATE INDEX IF NOT EXISTS idx_platform_access_requests_review
  ON axia.platform_access_requests (status, created_at ASC);

COMMIT;
