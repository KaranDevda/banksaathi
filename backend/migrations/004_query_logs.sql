CREATE TABLE IF NOT EXISTS query_logs (
  id BIGSERIAL PRIMARY KEY,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  question TEXT NOT NULL,
  language TEXT,
  rewrite JSONB,
  stages JSONB,
  timings JSONB,
  answer TEXT,
  cited JSONB,
  not_covered BOOLEAN,
  prompt_version TEXT,
  input_tokens INT,
  output_tokens INT,
  feedback SMALLINT,
  feedback_comment TEXT
);
