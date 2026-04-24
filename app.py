# app.py - Cost Monitoring Dashboard Backend
# Run with: python app.py  OR via Docker Compose

from flask import Flask, jsonify, render_template, Response
import psutil
from prometheus_client import Gauge, generate_latest, CONTENT_TYPE_LATEST

# ── Initialize Flask app ──
app = Flask(__name__)

# ── Prometheus Gauges (metrics that can go up or down) ──
CPU_GAUGE    = Gauge('app_cpu_usage_percent',    'Current CPU usage in percent')
MEMORY_GAUGE = Gauge('app_memory_usage_percent', 'Current memory usage in percent')
COST_GAUGE   = Gauge('app_estimated_cost',       'Estimated compute cost (USD)')

# ── Helper: read system stats ──
def collect_metrics():
    cpu    = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory().percent
    cost   = round((cpu * 0.02) + (memory * 0.01), 4)
    return cpu, memory, cost

# ── Home route — serves the dashboard HTML ──
@app.route("/")
def home():
    return render_template("index.html")

# ── JSON API — used by the frontend JS ──
@app.route("/api/metrics")
def get_metrics():
    cpu, memory, cost = collect_metrics()
    return jsonify({"cpu": cpu, "memory": memory, "cost": cost})

# ── Prometheus scrape endpoint — used by Prometheus server ──
@app.route("/metrics")
def prometheus_metrics():
    cpu, memory, cost = collect_metrics()

    # Update Prometheus gauges with latest readings
    CPU_GAUGE.set(cpu)
    MEMORY_GAUGE.set(memory)
    COST_GAUGE.set(cost)

    # Return Prometheus text format
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)

# ── Run the app ──
if __name__ == "__main__":
    # host=0.0.0.0 makes Flask reachable inside Docker
    app.run(host="0.0.0.0", port=5000, debug=True)
