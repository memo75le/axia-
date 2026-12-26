-- AXIA segmented orchestration core — PostgreSQL
CREATE EXTENSION IF NOT EXISTS pgcrypto;

CREATE TABLE IF NOT EXISTS axia_taxonomy_nodes (
  node_id text PRIMARY KEY,
  level text NOT NULL CHECK (level IN ('Domaine','Métier','Poste','Emploi','Compétence')),
  parent_id text REFERENCES axia_taxonomy_nodes(node_id),
  label text NOT NULL,
  synonyms jsonb NOT NULL DEFAULT '[]'::jsonb,
  language text,
  country_scope text,
  source text NOT NULL,
  code_externe text NOT NULL,
  source_version text NOT NULL,
  source_uri text NOT NULL,
  confidence numeric(4,3) CHECK (confidence BETWEEN 0 AND 1),
  status text NOT NULL CHECK (status IN ('propose','valide','rejete','a_valider')),
  validated_by text,
  created_at timestamptz NOT NULL DEFAULT now(),
  UNIQUE(source, source_version, code_externe)
);

CREATE TABLE IF NOT EXISTS axia_agents (
  agent_id text PRIMARY KEY,
  taxonomy_node_id text REFERENCES axia_taxonomy_nodes(node_id),
  taxonomy_path jsonb NOT NULL,
  scope jsonb NOT NULL,
  system_prompt_template text NOT NULL,
  model_id text,
  allowed_tools jsonb NOT NULL DEFAULT '[]'::jsonb,
  denied_tools jsonb NOT NULL DEFAULT '[]'::jsonb,
  status text NOT NULL DEFAULT 'sleep' CHECK (status IN ('idle','wake','busy','sleep','failed','disabled')),
  lease_owner text,
  lease_until timestamptz,
  heartbeat_at timestamptz,
  idle_timeout_seconds integer NOT NULL DEFAULT 60 CHECK (idle_timeout_seconds > 0),
  created_at timestamptz NOT NULL DEFAULT now(),
  updated_at timestamptz NOT NULL DEFAULT now()
);
CREATE INDEX IF NOT EXISTS axia_agents_status_idx ON axia_agents(status);
CREATE INDEX IF NOT EXISTS axia_agents_lease_idx ON axia_agents(lease_until);

CREATE TABLE IF NOT EXISTS axia_task_runs (
  run_id text PRIMARY KEY,
  trace_id text NOT NULL,
  status text NOT NULL CHECK (status IN ('queued','running','completed','failed','blocked','rolled_back')),
  max_concurrency integer NOT NULL CHECK (max_concurrency BETWEEN 1 AND 256),
  created_at timestamptz NOT NULL DEFAULT now(),
  finished_at timestamptz
);

CREATE TABLE IF NOT EXISTS axia_tasks (
  task_id text PRIMARY KEY,
  run_id text NOT NULL REFERENCES axia_task_runs(run_id),
  parent_task text,
  chunk_id text NOT NULL,
  dependencies text[] NOT NULL DEFAULT '{}',
  priority integer NOT NULL CHECK (priority BETWEEN 0 AND 100),
  source_scope jsonb NOT NULL,
  tools jsonb NOT NULL DEFAULT '[]'::jsonb,
  token_budget integer NOT NULL CHECK (token_budget > 0),
  time_budget_seconds numeric NOT NULL CHECK (time_budget_seconds > 0),
  max_retries integer NOT NULL DEFAULT 0 CHECK (max_retries BETWEEN 0 AND 10),
  idempotency_key text,
  rollback_ref text,
  assigned_agent_id text REFERENCES axia_agents(agent_id),
  status text NOT NULL DEFAULT 'queued' CHECK (status IN ('queued','running','completed','propose','valide','rejete','failed','blocked','rolled_back')),
  attempt integer NOT NULL DEFAULT 0,
  result jsonb,
  created_at timestamptz NOT NULL DEFAULT now(),
  updated_at timestamptz NOT NULL DEFAULT now()
);
CREATE INDEX IF NOT EXISTS axia_tasks_run_status_idx ON axia_tasks(run_id,status,priority DESC);

CREATE TABLE IF NOT EXISTS axia_checkpoints (
  checkpoint_id bigserial PRIMARY KEY,
  run_id text NOT NULL REFERENCES axia_task_runs(run_id),
  task_id text NOT NULL REFERENCES axia_tasks(task_id),
  agent_id text NOT NULL REFERENCES axia_agents(agent_id),
  chunk_id text NOT NULL,
  checkpoint jsonb NOT NULL,
  output_hash text NOT NULL,
  created_at timestamptz NOT NULL DEFAULT now()
);

-- Append-only trace ledger. The hash chain detects alteration/reordering; storage
-- permissions, backups and WORM anchoring are still required for strong immutability.
CREATE TABLE IF NOT EXISTS axia_audit_events (
  event_id bigserial PRIMARY KEY,
  trace_id text NOT NULL,
  sequence_no bigint NOT NULL,
  run_id text NOT NULL,
  task_id text,
  chunk_id text,
  agent_id text,
  event_type text NOT NULL,
  source_refs jsonb NOT NULL DEFAULT '[]'::jsonb,
  prompt_version text,
  model_version text,
  tools_called jsonb NOT NULL DEFAULT '[]'::jsonb,
  input_hash text,
  output_hash text,
  confidence numeric(4,3),
  decision_status text,
  validator text,
  occurred_at timestamptz NOT NULL DEFAULT now(),
  previous_hash text NOT NULL,
  event_hash text NOT NULL,
  UNIQUE(trace_id, sequence_no)
);

CREATE OR REPLACE FUNCTION axia_reject_audit_mutation()
RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
  RAISE EXCEPTION 'axia_audit_events is append-only';
END;
$$;
DROP TRIGGER IF EXISTS axia_audit_no_update ON axia_audit_events;
CREATE TRIGGER axia_audit_no_update
BEFORE UPDATE OR DELETE ON axia_audit_events
FOR EACH ROW EXECUTE FUNCTION axia_reject_audit_mutation();

-- Insert audit rows through a service transaction that locks the trace_id,
-- increments sequence_no and computes event_hash over canonical event JSON.
-- Do not grant UPDATE/DELETE/TRUNCATE on this table to worker roles.
