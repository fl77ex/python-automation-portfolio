# Competitor Price Monitor

Persistent SQLite price tracking with validated CSV imports, change history, configurable absolute alert threshold and CSV history export. All prices must use a common currency. No automatic website fetching; pair with an authorized data collection workflow.

Run `python app.py day1.csv` then `python app.py day2.csv --threshold 1 --history history.csv`. The database retains previous prices and timestamped changes. Schedule the CLI externally for recurring imports.
