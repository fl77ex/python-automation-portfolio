# Automated Data Pipeline

Validate JSON Lines records and upsert clean data into SQLite; quarantine invalid records.

## Setup
Python 3.11+ recommended. Create a virtual environment and run `pip install -r requirements.txt`.

## Demo
Run `python app.py sample.jsonl`. Inspect records.db and rejects.jsonl. Re-running updates records by ID.

## Scope
Independent demonstration project by Alex K (portfolio owner). Not a claimed client engagement. Review security, privacy, error handling and deployment requirements before production use.
