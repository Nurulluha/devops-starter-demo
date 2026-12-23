# Author: Luha (@Nurulluha)
# Source: https://github.com/Nurulluha/devops-starter-demo

import time
from flask import Flask, Response, g, jsonify, request
from prometheus_client import CONTENT_TYPE_LATEST, Counter, Histogram, generate_latest

app = Flask(__name__)

REQUEST_COUNT = Counter(
    "app_http_requests_total",
    "Total HTTP requests handled by the app",
    ["method", "endpoint", "status"],
)
REQUEST_LATENCY = Histogram(
    "app_http_request_duration_seconds",
    "HTTP request latency in seconds",
    ["method", "endpoint"],
)


@app.before_request
def start_timer():
    if request.path != "/metrics":
        g.start_time = time.perf_counter()


@app.after_request
def record_metrics(response):
    start_time = getattr(g, "start_time", None)
    if start_time is not None:
        endpoint = request.url_rule.rule if request.url_rule else "not_found"
        duration = time.perf_counter() - start_time
        REQUEST_COUNT.labels(
            method=request.method,
            endpoint=endpoint,
            status=str(response.status_code),
        ).inc()
        REQUEST_LATENCY.labels(
            method=request.method,
            endpoint=endpoint,
        ).observe(duration)
    return response


@app.route("/")
def home():
    return "Hello from my first containerized DevOps app!"


@app.route("/health")
def health():
    return jsonify(status="ok"), 200


@app.route("/metrics")
def metrics():
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
