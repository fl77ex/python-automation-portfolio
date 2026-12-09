FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt && useradd --create-home appuser && mkdir /data && chown appuser:appuser /data
COPY app.py web.py knowledge.py index.html ./
USER appuser
ENV REVIEW_DB=/data/studio.db KNOWLEDGE_DB=/data/knowledge.db
EXPOSE 8000
CMD ["uvicorn","web:app","--host","0.0.0.0","--port","8000"]
