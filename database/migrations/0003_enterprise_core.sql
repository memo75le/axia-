-- AXIA Enterprise Core Schema v1 (PostgreSQL 16)
-- Apply after 0001_core.sql and 0002_runtime.sql.
-- Covers: Identity & Sessions, KYC, Double-Entry Ledger (XAF integer units),
-- Transfers & Disputes, Payment Requests, Mobile Money (PawaPay sandbox),
-- AFRI-K Shop (listings, orders, escrow, delivery), AXIA Enterprise (orgs,
-- memberships, channels, messages, employees), AXIA IA, Subsidiaries (IMNA,
-- Solar/BTP, Agri-Tech, ASJ Legal, Education, ADT Health/Research, Dev Tech),
-- AXIA OS Pilot, AXIA Nolva, and append-only Audit Log.

BEGIN;

-- ── 1. Identity, OTP & Sessions ────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS axia.users (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  phone TEXT NOT NULL UNIQUE,
  handle TEXT UNIQUE,
  full_name TEXT NOT NULL DEFAULT '',
  password_hash TEXT NOT NULL,
  pin_hash TEXT,
  role TEXT NOT NULL DEFAULT 'client'
    CHECK (role IN ('client', 'agent', 'controller', 'admin', 'high_authority')),
  status TEXT NOT NULL DEFAULT 'pending_verification'
    CHECK (status IN ('pending_verification', 'active', 'locked', 'suspended', 'closed')),
  failed_login_attempts INTEGER NOT NULL DEFAULT 0 CHECK (failed_login_attempts >= 0),
  locked_until TIMESTAMPTZ,
  kyc_level INTEGER NOT NULL DEFAULT 0 CHECK (kyc_level BETWEEN 0 AND 3),
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS axia.otp_codes (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  phone TEXT NOT NULL,
  code_hash TEXT NOT NULL,
  purpose TEXT NOT NULL DEFAULT 'register' CHECK (purpose IN ('register', 'login', 'reset', 'sensitive')),
  expires_at TIMESTAMPTZ NOT NULL,
  tries INTEGER NOT NULL DEFAULT 0 CHECK (tries >= 0),
  consumed_at TIMESTAMPTZ,
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
CREATE INDEX IF NOT EXISTS idx_otp_codes_phone_created ON axia.otp_codes (phone, created_at DESC);

CREATE TABLE IF NOT EXISTS axia.user_sessions (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID NOT NULL REFERENCES axia.users(id) ON DELETE CASCADE,
  device TEXT NOT NULL,
  refresh_hash TEXT NOT NULL UNIQUE,
  expires_at TIMESTAMPTZ NOT NULL,
  revoked_at TIMESTAMPTZ,
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
CREATE INDEX IF NOT EXISTS idx_user_sessions_user ON axia.user_sessions (user_id, created_at DESC);

-- ── 2. KYC Cases ───────────────────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS axia.kyc_cases (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID NOT NULL REFERENCES axia.users(id) ON DELETE CASCADE,
  level INTEGER NOT NULL CHECK (level BETWEEN 1 AND 3),
  status TEXT NOT NULL DEFAULT 'submitted'
    CHECK (status IN ('submitted', 'under_review', 'approved', 'rejected')),
  document_type TEXT NOT NULL,
  document_number_encrypted TEXT NOT NULL,
  documents JSONB NOT NULL DEFAULT '[]'::jsonb,
  decision_reason TEXT,
  reviewed_by UUID REFERENCES axia.users(id) ON DELETE SET NULL,
  reviewed_at TIMESTAMPTZ,
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
CREATE INDEX IF NOT EXISTS idx_kyc_cases_user ON axia.kyc_cases (user_id, created_at DESC);

-- ── 3. Double-Entry Ledger (strict integer XAF units, append-only) ─────────
CREATE TABLE IF NOT EXISTS axia.ledger_accounts (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  code TEXT NOT NULL UNIQUE,
  owner_id UUID REFERENCES axia.users(id) ON DELETE RESTRICT,
  account_type TEXT NOT NULL
    CHECK (account_type IN ('wallet', 'escrow', 'fees', 'momo_clearing', 'reserve', 'treasury')),
  currency CHAR(3) NOT NULL DEFAULT 'XAF' CHECK (currency ~ '^[A-Z]{3}$'),
  status TEXT NOT NULL DEFAULT 'active' CHECK (status IN ('active', 'frozen', 'closed')),
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
CREATE INDEX IF NOT EXISTS idx_ledger_accounts_owner ON axia.ledger_accounts (owner_id);

CREATE TABLE IF NOT EXISTS axia.journals (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  reference TEXT NOT NULL UNIQUE,
  description TEXT NOT NULL DEFAULT '',
  idempotency_key TEXT UNIQUE,
  reversed_journal_id UUID REFERENCES axia.journals(id) ON DELETE RESTRICT,
  created_by UUID REFERENCES axia.users(id) ON DELETE SET NULL,
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS axia.ledger_entries (
  id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  journal_id UUID NOT NULL REFERENCES axia.journals(id) ON DELETE RESTRICT,
  account_id UUID NOT NULL REFERENCES axia.ledger_accounts(id) ON DELETE RESTRICT,
  debit BIGINT NOT NULL DEFAULT 0 CHECK (debit >= 0),
  credit BIGINT NOT NULL DEFAULT 0 CHECK (credit >= 0),
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  CHECK ((debit > 0 AND credit = 0) OR (credit > 0 AND debit = 0))
);
CREATE INDEX IF NOT EXISTS idx_ledger_entries_journal ON axia.ledger_entries (journal_id);
CREATE INDEX IF NOT EXISTS idx_ledger_entries_account ON axia.ledger_entries (account_id, created_at DESC);

-- Protect append-only ledger_entries and journals at DB level
CREATE OR REPLACE FUNCTION axia.prevent_ledger_mutation()
RETURNS TRIGGER AS $$
BEGIN
  RAISE EXCEPTION 'AXIA ledger tables are append-only; post a reversing journal instead';
END;
$$ LANGUAGE plpgsql;

DROP TRIGGER IF EXISTS trg_journals_no_update ON axia.journals;
CREATE TRIGGER trg_journals_no_update
  BEFORE UPDATE OR DELETE ON axia.journals
  FOR EACH ROW EXECUTE FUNCTION axia.prevent_ledger_mutation();

DROP TRIGGER IF EXISTS trg_ledger_entries_no_update ON axia.ledger_entries;
CREATE TRIGGER trg_ledger_entries_no_update
  BEFORE UPDATE OR DELETE ON axia.ledger_entries
  FOR EACH ROW EXECUTE FUNCTION axia.prevent_ledger_mutation();

-- ── 4. Transfers, Payment Requests, Disputes & Mobile Money (PawaPay) ──────
CREATE TABLE IF NOT EXISTS axia.transfers (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  sender_account_id UUID NOT NULL REFERENCES axia.ledger_accounts(id) ON DELETE RESTRICT,
  recipient_account_id UUID NOT NULL REFERENCES axia.ledger_accounts(id) ON DELETE RESTRICT,
  amount_xaf BIGINT NOT NULL CHECK (amount_xaf > 0),
  fee_xaf BIGINT NOT NULL CHECK (fee_xaf >= 0),
  currency CHAR(3) NOT NULL DEFAULT 'XAF',
  note TEXT NOT NULL DEFAULT '',
  status TEXT NOT NULL DEFAULT 'completed' CHECK (status IN ('completed', 'reversed')),
  idempotency_key TEXT NOT NULL UNIQUE,
  journal_id UUID NOT NULL REFERENCES axia.journals(id) ON DELETE RESTRICT,
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS axia.payment_requests (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  requester_id UUID NOT NULL REFERENCES axia.users(id) ON DELETE RESTRICT,
  payer_id UUID NOT NULL REFERENCES axia.users(id) ON DELETE RESTRICT,
  amount_xaf BIGINT NOT NULL CHECK (amount_xaf > 0),
  reason TEXT NOT NULL DEFAULT '',
  status TEXT NOT NULL DEFAULT 'pending' CHECK (status IN ('pending', 'paid', 'expired', 'cancelled')),
  transfer_id UUID REFERENCES axia.transfers(id) ON DELETE RESTRICT,
  expires_at TIMESTAMPTZ NOT NULL,
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS axia.transfer_disputes (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  transfer_id UUID NOT NULL REFERENCES axia.transfers(id) ON DELETE RESTRICT,
  opened_by UUID NOT NULL REFERENCES axia.users(id) ON DELETE RESTRICT,
  reason TEXT NOT NULL,
  status TEXT NOT NULL DEFAULT 'open' CHECK (status IN ('open', 'reversed', 'rejected')),
  reversal_journal_id UUID REFERENCES axia.journals(id) ON DELETE RESTRICT,
  resolved_by UUID REFERENCES axia.users(id) ON DELETE SET NULL,
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  resolved_at TIMESTAMPTZ
);

CREATE TABLE IF NOT EXISTS axia.momo_operations (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID NOT NULL REFERENCES axia.users(id) ON DELETE RESTRICT,
  direction TEXT NOT NULL CHECK (direction IN ('deposit', 'withdrawal')),
  provider TEXT NOT NULL CHECK (provider IN ('MTN_MOMO_COG', 'AIRTEL_COG')),
  phone TEXT NOT NULL,
  amount_xaf BIGINT NOT NULL CHECK (amount_xaf > 0),
  external_id TEXT NOT NULL UNIQUE,
  idempotency_key TEXT NOT NULL UNIQUE,
  status TEXT NOT NULL DEFAULT 'pending'
    CHECK (status IN ('pending', 'reserved', 'completed', 'failed', 'expired')),
  journal_id UUID REFERENCES axia.journals(id) ON DELETE RESTRICT,
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

-- ── 5. AFRI-K Shop (Listings, Orders, Escrow, Delivery) ────────────────────
CREATE TABLE IF NOT EXISTS axia.shop_listings (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  seller_id UUID NOT NULL REFERENCES axia.users(id) ON DELETE RESTRICT,
  title TEXT NOT NULL,
  description TEXT NOT NULL DEFAULT '',
  price_xaf BIGINT NOT NULL CHECK (price_xaf > 0),
  stock INTEGER NOT NULL CHECK (stock >= 0),
  city TEXT NOT NULL,
  photos JSONB NOT NULL DEFAULT '[]'::jsonb,
  status TEXT NOT NULL DEFAULT 'pending_review'
    CHECK (status IN ('pending_review', 'published', 'rejected', 'sold_out')),
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS axia.shop_orders (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  buyer_id UUID NOT NULL REFERENCES axia.users(id) ON DELETE RESTRICT,
  seller_id UUID NOT NULL REFERENCES axia.users(id) ON DELETE RESTRICT,
  listing_id UUID NOT NULL REFERENCES axia.shop_listings(id) ON DELETE RESTRICT,
  quantity INTEGER NOT NULL CHECK (quantity > 0),
  total_xaf BIGINT NOT NULL CHECK (total_xaf > 0),
  delivery_address TEXT NOT NULL,
  delivery_code_hash TEXT NOT NULL,
  status TEXT NOT NULL DEFAULT 'escrowed'
    CHECK (status IN ('escrowed', 'delivered', 'disputed', 'refunded')),
  escrow_journal_id UUID REFERENCES axia.journals(id) ON DELETE RESTRICT,
  release_journal_id UUID REFERENCES axia.journals(id) ON DELETE RESTRICT,
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  delivered_at TIMESTAMPTZ
);

-- ── 6. AXIA Entreprise (Multi-tenant Orgs, Channels, Messages, Employees) ──
CREATE TABLE IF NOT EXISTS axia.enterprise_orgs (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  name TEXT NOT NULL,
  country TEXT NOT NULL DEFAULT 'CG',
  owner_id UUID NOT NULL REFERENCES axia.users(id) ON DELETE RESTRICT,
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS axia.enterprise_memberships (
  org_id UUID NOT NULL REFERENCES axia.enterprise_orgs(id) ON DELETE CASCADE,
  user_id UUID NOT NULL REFERENCES axia.users(id) ON DELETE CASCADE,
  role TEXT NOT NULL CHECK (role IN ('owner', 'admin', 'hr', 'member')),
  status TEXT NOT NULL DEFAULT 'active' CHECK (status IN ('active', 'revoked')),
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  PRIMARY KEY (org_id, user_id)
);

CREATE TABLE IF NOT EXISTS axia.enterprise_channels (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  org_id UUID NOT NULL REFERENCES axia.enterprise_orgs(id) ON DELETE CASCADE,
  name TEXT NOT NULL,
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  UNIQUE (org_id, name)
);

CREATE TABLE IF NOT EXISTS axia.enterprise_messages (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  org_id UUID NOT NULL REFERENCES axia.enterprise_orgs(id) ON DELETE CASCADE,
  channel_id UUID NOT NULL REFERENCES axia.enterprise_channels(id) ON DELETE CASCADE,
  sender_id UUID NOT NULL REFERENCES axia.users(id) ON DELETE RESTRICT,
  body TEXT NOT NULL,
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS axia.enterprise_employees (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  org_id UUID NOT NULL REFERENCES axia.enterprise_orgs(id) ON DELETE CASCADE,
  user_id UUID NOT NULL REFERENCES axia.users(id) ON DELETE RESTRICT,
  full_name TEXT NOT NULL,
  job_title TEXT NOT NULL,
  role TEXT NOT NULL DEFAULT 'member',
  status TEXT NOT NULL DEFAULT 'active' CHECK (status IN ('active', 'offboarded')),
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  offboarded_at TIMESTAMPTZ,
  UNIQUE (org_id, user_id)
);

-- ── 7. Subsidiary Domain Records (IMNA, Solar, Agri, Legal, Edu, Health, Dev, Nolva) ──
CREATE TABLE IF NOT EXISTS axia.subsidiary_records (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  domain TEXT NOT NULL
    CHECK (domain IN (
      'imna_property', 'imna_booking', 'imna_lease', 'imna_furniture',
      'solar_estimate', 'solar_intervention', 'btp_site',
      'agri_farm', 'agri_harvest',
      'asj_case', 'asj_draft',
      'edu_course', 'edu_progress', 'edu_quiz', 'edu_coaching',
      'adt_appointment', 'adt_pharmacy', 'adt_research',
      'dev_request', 'os_launch', 'nolva_design', 'ai_document', 'ai_eval'
    )),
  owner_id UUID NOT NULL REFERENCES axia.users(id) ON DELETE RESTRICT,
  org_id UUID REFERENCES axia.enterprise_orgs(id) ON DELETE SET NULL,
  version INTEGER NOT NULL DEFAULT 1 CHECK (version >= 1),
  status TEXT NOT NULL DEFAULT 'active',
  payload JSONB NOT NULL DEFAULT '{}'::jsonb,
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
CREATE INDEX IF NOT EXISTS idx_subsidiary_records_domain_owner
  ON axia.subsidiary_records (domain, owner_id, created_at DESC);

-- ── 8. Append-only Enterprise Audit Log ────────────────────────────────────
CREATE TABLE IF NOT EXISTS axia.enterprise_audit_log (
  id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  actor_id TEXT NOT NULL,
  action TEXT NOT NULL,
  object_type TEXT NOT NULL,
  object_id TEXT NOT NULL,
  before_state JSONB,
  after_state JSONB,
  occurred_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

DROP TRIGGER IF EXISTS trg_enterprise_audit_no_update ON axia.enterprise_audit_log;
CREATE TRIGGER trg_enterprise_audit_no_update
  BEFORE UPDATE OR DELETE ON axia.enterprise_audit_log
  FOR EACH ROW EXECUTE FUNCTION axia.prevent_ledger_mutation();

COMMIT;
