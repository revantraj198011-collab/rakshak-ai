CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

CREATE TABLE IF NOT EXISTS users (
  id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
  phone_number TEXT UNIQUE NOT NULL,
  preferred_language TEXT DEFAULT 'en',
  region TEXT,
  elder_protection_enabled BOOLEAN NOT NULL DEFAULT FALSE,
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS analysis_records (
  id UUID PRIMARY KEY,
  user_id UUID REFERENCES users(id) ON DELETE SET NULL,
  source TEXT NOT NULL,
  sender TEXT,
  message_text TEXT NOT NULL,
  is_scam BOOLEAN NOT NULL,
  scam_type TEXT NOT NULL,
  risk_score DOUBLE PRECISION NOT NULL,
  risk_level TEXT NOT NULL,
  payload JSONB NOT NULL,
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS report_approvals (
  id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
  analysis_id UUID REFERENCES analysis_records(id) ON DELETE CASCADE,
  approved_by_user BOOLEAN NOT NULL DEFAULT FALSE,
  approved_at TIMESTAMPTZ,
  submission_reference TEXT
);

CREATE INDEX IF NOT EXISTS idx_analysis_created_at ON analysis_records(created_at DESC);
CREATE INDEX IF NOT EXISTS idx_analysis_risk_score ON analysis_records(risk_score DESC);
