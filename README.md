# Alex K | Python, AI & Automation Portfolio

Spain · English / Spanish / Russian · $50/hour

Eight independent demonstration projects, not client case studies.

- [Business Telegram Bot](business-telegram-bot/README.md): A Telegram bot that collects customer inquiries in SQLite.
- [Smart Web Scraper](smart-web-scraper/README.md): Extract product names and prices from HTML into CSV.
- [Competitor Price Monitor](competitor-price-monitor/README.md): Compare price snapshots and report changes using SQLite.
- [Excel Report Automation](excel-report-automation/README.md): Convert sales CSV into a formatted Excel summary by category.
- [Docker Deployment Kit](docker-deployment-kit/README.md): Containerized FastAPI service with health endpoint and non-root runtime.
- [Automated Data Pipeline](automated-data-pipeline/README.md): Validate JSON Lines records and upsert clean data into SQLite; quarantine invalid records.
- [AI Vision Inspection](ai-vision-inspection/README.md): YOLO object detection, annotated images and JSON results.
- [AI Workflow Automation](ai-workflow-automation/README.md): LLM-based ticket triage and structured reply drafts for human review.

## Interactive Automation Lab

Run `docker compose up --build` from the repository root, then open http://localhost:8000. Four projects can be exercised via a local web UI with file uploads. [Dashboard instructions](dashboard/README.md).

## Flagship studios

| Application | Local URL | Features |
|---|---|---|
| [AI Vision Studio](ai-vision-inspection/) | http://localhost:8001 | Image detection, video tracking, downloadable reports |
| [AI Automation Studio](ai-workflow-automation/) | http://localhost:8002 | Ticket triage, human review, document retrieval and grounded answers |
| [Business Helpdesk](business-telegram-bot/) | http://localhost:8003 | Authenticated ticket dashboard, statistics, CSV export |

Start all three with Docker Compose:

```bash
export HELPDESK_PASSWORD='replace-with-a-strong-password'
docker compose -f compose.studios.yml up --build
```

Set OPENAI_API_KEY for AI-generated answers. Document search works without it. To enable the Telegram bot, set BOT_TOKEN and ADMIN_IDS, then add `--profile telegram` before `up`. Helpdesk username: admin. All ports bind to localhost; these are local demos, not public production deployments.

[Automated checks](https://github.com/fl77ex/python-automation-portfolio/actions)
