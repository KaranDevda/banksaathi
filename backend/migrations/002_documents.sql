CREATE TABLE IF NOT EXISTS documents (
  id BIGSERIAL PRIMARY KEY,
  title TEXT NOT NULL,
  source_url TEXT NOT NULL UNIQUE,
  doc_type TEXT NOT NULL,
  language TEXT NOT NULL,
  category TEXT,
  source TEXT,
  published_date TEXT,
  fetched_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  content_hash TEXT NOT NULL UNIQUE,
  text TEXT NOT NULL
);
