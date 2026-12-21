-- AXIA core schema v1 — development foundation only.
BEGIN;
CREATE SCHEMA IF NOT EXISTS axia;
CREATE TABLE IF NOT EXISTS axia.platform_catalog (
  code TEXT PRIMARY KEY CHECK (code ~ '^MP[0-9]{2}$'),
  name TEXT NOT NULL UNIQUE,
  description TEXT NOT NULL DEFAULT '',
  lifecycle_status TEXT NOT NULL DEFAULT 'planned' CHECK (lifecycle_status IN ('planned','design','development','beta','operational','suspended')),
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
CREATE TABLE IF NOT EXISTS axia.organizations (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(), legal_name TEXT NOT NULL, display_name TEXT NOT NULL,
  status TEXT NOT NULL DEFAULT 'pending' CHECK (status IN ('pending','active','suspended','closed')),
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
CREATE TABLE IF NOT EXISTS axia.user_identities (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(), auth_provider TEXT NOT NULL, provider_subject TEXT NOT NULL,
  email_verified BOOLEAN NOT NULL DEFAULT FALSE, created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  UNIQUE (auth_provider, provider_subject)
);
CREATE TABLE IF NOT EXISTS axia.organization_memberships (
  organization_id UUID NOT NULL REFERENCES axia.organizations(id) ON DELETE CASCADE,
  user_identity_id UUID NOT NULL REFERENCES axia.user_identities(id) ON DELETE CASCADE,
  role_code TEXT NOT NULL CHECK (role_code IN ('owner','admin','operator','viewer')),
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(), PRIMARY KEY (organization_id, user_identity_id)
);
CREATE TABLE IF NOT EXISTS axia.audit_events (
  id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  organization_id UUID REFERENCES axia.organizations(id) ON DELETE SET NULL,
  actor_identity_id UUID REFERENCES axia.user_identities(id) ON DELETE SET NULL,
  event_type TEXT NOT NULL, resource_type TEXT NOT NULL, resource_id TEXT,
  occurred_at TIMESTAMPTZ NOT NULL DEFAULT NOW(), metadata JSONB NOT NULL DEFAULT '{}'::jsonb
);
CREATE INDEX IF NOT EXISTS idx_audit_events_org_time ON axia.audit_events (organization_id, occurred_at DESC);
CREATE INDEX IF NOT EXISTS idx_audit_events_type_time ON axia.audit_events (event_type, occurred_at DESC);
COMMIT;
