# ── Build stage ──────────────────────────────────────────────────────────────
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Install dependencies first (layer caching)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy app code and data
COPY app.py .
COPY templates/ templates/
COPY vehicle_maintenance_data.csv .

# Cloud Run injects PORT env variable (default 8080)
ENV PORT=8080

# Use gunicorn for production
CMD exec gunicorn --bind 0.0.0.0:$PORT --workers 2 --threads 4 --timeout 60 app:app
