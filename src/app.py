from flask import Flask, jsonify
import os
import random
import time

app = Flask(__name__)

# Health check endpoint
@app.route('/health')
def health():
    return jsonify({
        "status": "healthy",
        "version": "1.0.0",
        "environment": os.getenv("ENV", "development")
    })

# Main endpoint
@app.route('/')
def home():
    return jsonify({
        "message": "CI/CD Pipeline Demo",
        "timestamp": time.time(),
        "random_number": random.randint(1, 100)
    })

# CPU intensive endpoint (for testing alerts)
@app.route('/cpu-intensive')
def cpu_intensive():
    start = time.time()
    # Simulate CPU load
    for i in range(1000000):
        _ = i * i
    duration = time.time() - start
    return jsonify({
        "message": "CPU intensive task completed",
        "duration_seconds": duration
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)