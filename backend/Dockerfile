# ---- Backend Dockerfile ----
# Supports both CPU-only and NVIDIA GPU runtimes.
# GPU passthrough is handled by docker-compose (deploy.resources).

FROM python:3.12-slim

# System dependencies
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
        build-essential \
        curl \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Install Python deps first (layer caching)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Create storyboards volume mount point
RUN mkdir -p /app/storyboards

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
