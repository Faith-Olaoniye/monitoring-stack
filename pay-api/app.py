import time
import random
from flask import Flask, jsonify, Response
from prometheus_client import Counter, Histogram, Gauge, generate_latest, CONTENT_TYPE_LATEST

app = Flask(__name__)

# Metrics
REQUEST_COUNT = Counter(
    "http_requests_total",
    "Total HTTP requests",
    ["method", "endpoint", "status"],
)

REQUEST_LATENCY = Histogram(
    "http_request_duration_seconds",
    "HTTP request latency in seconds",
    ["method", "endpoint"],
    buckets=[0.01, 0.05, 0.1, 0.25, 0.5, 1.0, 2.5],
)

PAYMENT_SUCCESS = Counter("payment_success_total", "Successful payments")
PAYMENT_FAILURE = Counter("payment_failure_total", "Failed payments")

APP_UP = Gauge("pay_api_up", "Whether pay-api is running")
APP_UP.set(1)

@app.route("/")
def home():
    return jsonify({"status": "Welcome to Pay-API"})

@app.route("/payment")
def payment():
    start = time.time()
    delay = random.uniform(0.05, 0.5)
    time.sleep(delay)
    if random.random() < 0.05:
        PAYMENT_FAILURE.inc()
        REQUEST_COUNT.labels(method="GET", endpoint="/payment", status="500").inc()
        return jsonify({"status": "error"}), 500
    PAYMENT_SUCCESS.inc()
    REQUEST_COUNT.labels(method="GET", endpoint="/payment", status="200").inc()
    REQUEST_LATENCY.labels(method="GET", endpoint="/payment").observe(time.time() - start)
    return jsonify({"status": "success"})

@app.route("/metrics")
def metrics():
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
