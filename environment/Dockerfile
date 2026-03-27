FROM python:3.9-slim

WORKDIR /app

# Install system dependencies including tmux (required by agent)
RUN apt-get update && apt-get install -y tmux curl && rm -rf /var/lib/apt/lists/*

# Copy requirements and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY app.py .

# Wrong environment variable - bug #1
ENV APP_PORT=8080
ENV REDIS_HOST=redis
ENV REDIS_PORT=6379

# Wrong port exposed - bug #2
EXPOSE 5000

# Wrong startup command - bug #3
CMD ["python", "app.py", "--port", "8080"]
