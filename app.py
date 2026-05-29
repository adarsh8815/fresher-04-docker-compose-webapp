from flask import Flask, jsonify
import redis, os, datetime

app = Flask(__name__)
redis_client = redis.Redis(host=os.environ.get('REDIS_HOST', 'redis'), port=6379, decode_responses=True)

@app.route('/')
def home():
    visits = redis_client.incr('visit_count')
    return f'''
    <html>
    <head><title>Docker Compose App</title></head>
    <body style="font-family:Arial; text-align:center; padding:50px; background:#e8f5e9">
        <h1>Docker Compose — Multi-Container Application</h1>
        <h2>Total Visits: <b style="color:green">{visits}</b></h2>
        <p>This app runs as 3 containers:</p>
        <ul style="list-style:none">
            <li>Flask App (Python)</li>
            <li>Redis (Cache / Counter)</li>
            <li>Nginx (Reverse Proxy)</li>
        </ul>
        <p><a href="/api/stats">View Stats API</a></p>
    </body>
    </html>
    '''

@app.route('/api/stats')
def stats():
    visits = redis_client.get('visit_count') or 0
    return jsonify({
        "total_visits": int(visits),
        "hostname":     os.environ.get('HOSTNAME', 'unknown'),
        "timestamp":    datetime.datetime.utcnow().isoformat(),
        "redis":        "connected"
    })

@app.route('/health')
def health():
    try:
        redis_client.ping()
        return jsonify({"status": "healthy", "redis": "connected"})
    except Exception:
        return jsonify({"status": "degraded", "redis": "disconnected"}), 503

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
