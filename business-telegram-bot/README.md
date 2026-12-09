# Business Telegram Helpdesk

Private-chat ticket intake, persistent ticket IDs, customer ticket history, administrator queue and closing tickets. Set BOT_TOKEN and optional ADMIN_IDS (comma-separated numeric Telegram user IDs). Install requirements and run `python app.py`. Commands: /start, /tickets; administrators: /queue, /close ID. BOT_DB optionally sets the database path. Store the database securely; it contains customer messages. No external CRM integration.

## Admin dashboard
Set BOT_DB to the same absolute SQLite path for bot and dashboard. Set HELPDESK_PASSWORD to a strong secret, then run `uvicorn web:app` from this directory. Open http://localhost:8000 and log in as admin. Filter and close tickets, view client counts and export CSV. Use only on localhost or behind HTTPS and appropriate access controls. No live Telegram token required to test the dashboard.
