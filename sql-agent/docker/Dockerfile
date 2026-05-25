FROM python:3.11-slim
WORKDIR /app
RUN apt-get update && apt-get install -y --no-install-recommends gcc libpq-dev && rm -rf /var/lib/apt/lists/*
RUN pip install --no-cache-dir \
    langchain==0.1.5 \
    langchain-openai==0.0.5 \
    langchain-community==0.0.17 \
    openai==1.10.0 \
    sqlalchemy==2.0.25 \
    psycopg2-binary==2.9.9 \
    fastapi==0.109.0 \
    uvicorn==0.27.0 \
    gradio==4.16.0 \
    python-dotenv==1.0.0 \
    pandas==2.1.4
ENV PYTHONPATH=/app
ENV PYTHONUNBUFFERED=1
EXPOSE 8000 7860
