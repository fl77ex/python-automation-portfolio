# AI Workflow Automation

LLM-powered support-ticket triage: classify requests, assign priority, summarize and draft replies using structured outputs and Pydantic validation. JSONL input and output allow integration with CRM, webhooks or workflow tools.

## Run
Install dependencies with `pip install -r requirements.txt`. Set `OPENAI_API_KEY` in your environment, then run `python app.py sample.jsonl results.jsonl`. Optionally select an available compatible model with `--model`. API usage may incur charges.

## Safety and scope
All successful results are marked `needs_review`; no emails are sent and no external CRM changes are made. Use synthetic or authorized data and review provider privacy terms. CRM integrations are potential extensions, not implemented features. This is a demonstration, not a production service.
