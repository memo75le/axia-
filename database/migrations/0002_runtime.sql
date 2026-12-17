-- AXIA runtime metadata and event journal. Apply after 0001_core.sql.
BEGIN;
CREATE TABLE IF NOT EXISTS axia.runtime_components (
  component_key TEXT PRIMARY KEY,
  component_type TEXT NOT NULL CHECK (component_type IN ('kernel','agent','service','platform')),
  display_name TEXT NOT NULL,
  lifecycle_status TEXT NOT NULL DEFAULT 'planned' CHECK (lifecycle_status IN ('planned','development','beta','operational','disabled')),
  metadata JSONB NOT NULL DEFAULT '{}'::jsonb,
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
CREATE TABLE IF NOT EXISTS axia.system_events (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  event_type TEXT NOT NULL,
  source TEXT NOT NULL,
  payload JSONB NOT NULL DEFAULT '{}'::jsonb,
  occurred_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
CREATE INDEX IF NOT EXISTS idx_system_events_type_time ON axia.system_events (event_type, occurred_at DESC);
COMMIT;
