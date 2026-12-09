FROM python:3.11-slim
WORKDIR /app
COPY dashboard/requirements.txt /tmp/requirements.txt
RUN pip install --no-cache-dir -r /tmp/requirements.txt && useradd --create-home appuser
COPY dashboard dashboard
COPY smart-web-scraper smart-web-scraper
COPY competitor-price-monitor competitor-price-monitor
COPY excel-report-automation excel-report-automation
COPY automated-data-pipeline automated-data-pipeline
USER appuser
EXPOSE 8000
CMD ["uvicorn","dashboard.app:app","--host","0.0.0.0","--port","8000"]
