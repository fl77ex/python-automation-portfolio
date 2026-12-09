# Alex K — Python, AI & Business Automation

Spain · English / Spanish / Russian · $50/hour · alejoksk@gmail.com

I build Python automation, AI-assisted workflows, data processing tools and Dockerized services. This repository contains eight independent demonstration projects, not paid client case studies.

## Featured applications

### 01 · AI Automation Studio

Document search, customer support triage and human approval workflows. Local rule-based mode requires no API key.

![AI Automation Studio — actual browser screenshot](docs/screenshots/automation.png)

[Source code and setup](ai-workflow-automation/)

---

### 02 · AI Vision Studio

Object detection in images and video tracking with downloadable annotated output and structured reports.

![AI Vision Studio — actual browser screenshot](docs/screenshots/vision.png)

[Source code and setup](ai-vision-inspection/)

---

### 03 · Business Helpdesk

Customer ticket dashboard with statistics, status management and CSV export.

![Business Helpdesk — actual browser screenshot](docs/screenshots/helpdesk.png)

[Source code and setup](business-telegram-bot/)

## Try the applications locally

Requires Docker with Compose. No hosting account is needed.

```bash
git clone https://github.com/fl77ex/python-automation-portfolio.git
cd python-automation-portfolio
export HELPDESK_PASSWORD='replace-with-a-strong-password'
docker compose -f compose.studios.yml up --build
```

On PowerShell, use `$env:HELPDESK_PASSWORD = "replace-with-a-strong-password"` instead of export.

| Demo | Address | Walkthrough |
|---|---|---|
| Vision | http://localhost:8001 | Upload a photo, run detection, download annotated image and JSON. Upload a short MP4 for tracking. |
| Automation | http://localhost:8002 | Upload a TXT file containing a sample refund policy, search for refunds, inspect retrieved passages. |
| Helpdesk | http://localhost:8003 | Log in as admin with your configured password, inspect statistics and export tickets. |

Vision may download model weights on first use. Automation defaults to keyless rule-based ticket classification and extractive document answers. Optional OpenAI generation requires an API key. Live Telegram intake requires BOT_TOKEN and ADMIN_IDS; enable with `docker compose -f compose.studios.yml --profile telegram up --build`. Use synthetic data for demonstrations.

## Additional automation projects

- [Smart Web Scraper](smart-web-scraper/): structured product extraction, CSV/JSON export.
- [Competitor Price Monitor](competitor-price-monitor/): price history and change detection.
- [Excel Report Automation](excel-report-automation/): formatted spreadsheets and charts.
- [Automated Data Pipeline](automated-data-pipeline/): validation, upserts and rejected-record handling.
- [Docker Deployment Kit](docker-deployment-kit/): health, readiness and metrics endpoints.

Run `docker compose up --build` separately to open the [Automation Lab](dashboard/) at http://localhost:8000.

## Engineering and verification

[GitHub Actions test results](https://github.com/fl77ex/python-automation-portfolio/actions) · Automated regression tests, real YOLO inference checks and container startup checks. See individual runs for actual status.

These are local demonstration applications, not audited production systems. Document retrieval is lexical; scanned PDF OCR is not included. Live external API integrations require credentials. No public hosting is required or provided.

## Work with me

Available for Python automation, AI workflow integration, reporting, scraping and containerized API development. Contact: alejoksk@gmail.com.

### Keyless operation
No paid API is required for local image/video detection, document retrieval, rule-based ticket triage or helpdesk administration. Telegram messaging itself requires a bot token. Local generative model integration is not yet verified.

## Verified browser demonstrations

[Download actual application screenshots from the successful GitHub Actions run](https://github.com/fl77ex/python-automation-portfolio/actions/runs/48258145246) (Artifacts → portfolio-screenshots; GitHub sign-in may be required). Screenshots were captured from locally running applications with Chromium, using demonstration data. Artifacts expire; rerun the Portfolio screenshots workflow to regenerate them.

[Successful three-container startup checks](https://github.com/fl77ex/python-automation-portfolio/actions/runs/48257823262).
