# Business Telegram Helpdesk

Private-chat ticket intake, persistent ticket IDs, customer ticket history, administrator queue and closing tickets. Set BOT_TOKEN and optional ADMIN_IDS (comma-separated numeric Telegram user IDs). Install requirements and run `python app.py`. Commands: /start, /tickets; administrators: /queue, /close ID. BOT_DB optionally sets the database path. Store the database securely; it contains customer messages. No external CRM integration.
