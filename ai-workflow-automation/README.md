# AI Workflow Automation

LLM support-ticket classification, prioritization, summarization and reply drafting using OpenAI structured outputs and Pydantic. Install requirements, set OPENAI_API_KEY and run `python app.py sample.jsonl results.jsonl`. Then `python review.py import results.jsonl`, `python review.py pending`, and `python review.py decide demo-1 approved`. SQLite stores review decisions; reimports do not overwrite existing decisions. No automatic sending or CRM changes. Use synthetic or authorized data; API calls may incur charges. Human approval is a recorded decision, not an external action.

## Web studio
Run `pip install -r requirements.txt` and `uvicorn web:app` from this directory. Configure OPENAI_API_KEY in the server environment. Open http://localhost:8000. Submit a support request, review the structured response and approve or reject it. The SQLite queue persists decisions. Docker: `docker build -t automation-studio .` then `docker run --rm -e OPENAI_API_KEY -v automation-data:/data -p 127.0.0.1:8000:8000 automation-studio`. Local trusted use only; no authentication. No RAG or external CRM integration implemented.
