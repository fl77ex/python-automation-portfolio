# Automated Data Pipeline

Streaming JSONL ingestion with field validation, transactional SQLite upserts, rejected-row diagnostics, persistent run metrics and normalized JSONL export. Run `python app.py sample.jsonl --export clean.jsonl`. Accepted counts include updates. Inspect the runs table for import statistics. Input, database and rejects paths must differ. Standard library only.
