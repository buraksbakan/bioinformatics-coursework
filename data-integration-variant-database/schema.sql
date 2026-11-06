PRAGMA foreign_keys = ON;

CREATE TABLE samples (
  sample_id   INTEGER PRIMARY KEY AUTOINCREMENT,
  sample_name TEXT UNIQUE NOT NULL
);

CREATE TABLE variants (
  variant_id INTEGER PRIMARY KEY AUTOINCREMENT,
  sample_id  INTEGER NOT NULL,
  chrom      TEXT NOT NULL,
  pos        INTEGER NOT NULL,
  UNIQUE(sample_id, chrom, pos),
  FOREIGN KEY (sample_id) REFERENCES samples(sample_id)
);

CREATE TABLE annotations (
  variant_id INTEGER NOT NULL,
  effect     TEXT,
  impact     TEXT,
  gene       TEXT,
  FOREIGN KEY (variant_id) REFERENCES variants(variant_id)
);
