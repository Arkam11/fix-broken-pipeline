#!/bin/bash
set -e

echo "Starting fix for broken Flask pipeline..."

# Fix 1: Update requirements.txt with compatible versions
cat > /app/requirements.txt << 'REQ'
flask==2.3.3
Werkzeug==2.3.7
redis==4.6.0
requests==2.28.0
REQ

echo "Fixed requirements.txt with compatible package versions"

# Fix 2: Update the Dockerfile with correct configuration
cat > /app/Dockerfile << 'DOCKER'
FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .

ENV APP_PORT=5000
ENV REDIS_HOST=redis
ENV REDIS_PORT=6379

EXPOSE 5000

CMD ["python", "app.py"]
DOCKER

echo "Fixed Dockerfile with correct port, Python version and startup command"

# Fix 3: Install the fixed dependencies into the current environment
pip install --no-cache-dir flask==2.3.3 Werkzeug==2.3.7 redis==4.6.0 requests==2.28.0 -q

echo "Installed fixed dependencies successfully"
echo "All fixes applied successfully!"
