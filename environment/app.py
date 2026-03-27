from flask import Flask, jsonify
import redis
import os

app = Flask(__name__)

# Connect to Redis
redis_client = redis.Redis(
    host=os.environ.get('REDIS_HOST', 'localhost'),
    port=int(os.environ.get('REDIS_PORT', 6379)),
    decode_responses=True
)

@app.route('/')
def home():
    return jsonify({"status": "ok", "message": "Flask app is running"})

@app.route('/count')
def count():
    redis_client.incr('visits')
    visits = redis_client.get('visits')
    return jsonify({"visits": int(visits)})

@app.route('/health')
def health():
    try:
        redis_client.ping()
        return jsonify({"status": "healthy", "redis": "connected"})
    except Exception as e:
        return jsonify({"status": "unhealthy", "redis": str(e)}), 500

if __name__ == '__main__':
    port = int(os.environ.get('APP_PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
