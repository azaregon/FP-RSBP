FROM python:3.12-slim

WORKDIR /app

# Install native SWI-Prolog for Layer 2 FOL inference (`rules.pl`)
RUN apt-get update && apt-get install -y --no-install-recommends swi-prolog-nox \
    && rm -rf /var/lib/apt/lists/*

COPY backend/requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt

COPY backend/app /app/app
COPY v2/import /app/import

ENV PYTHONUNBUFFERED=1
ENV DATA_DIR=/app/import
ENV REASONING_MODE=live

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
