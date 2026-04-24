<div align="center">

<!-- BANNER -->
<img src="https://capsule-render.vercel.app/api?type=waving&color=0:1F3864,100:2E75B6&height=200&section=header&text=⚡%20Cost%20Monitoring%20Dashboard&fontSize=36&fontColor=ffffff&animation=fadeIn&fontAlignY=38&desc=Flask%20·%20Prometheus%20·%20Grafana%20·%20Docker%20·%20AWS%20EC2&descAlignY=55&descAlign=50" width="100%"/>

<!-- BADGES -->
![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.0-000000?style=for-the-badge&logo=flask&logoColor=white)
![Prometheus](https://img.shields.io/badge/Prometheus-v2.51-E6522C?style=for-the-badge&logo=prometheus&logoColor=white)
![Grafana](https://img.shields.io/badge/Grafana-10.4-F46800?style=for-the-badge&logo=grafana&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Compose-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![AWS](https://img.shields.io/badge/AWS-EC2-FF9900?style=for-the-badge&logo=amazonaws&logoColor=white)

<br/>

> **A production-ready system monitoring stack** that tracks CPU usage, memory usage, and estimated compute cost — displayed live via a custom web dashboard and Grafana, scraped by Prometheus, fully containerised with Docker, and deployable on AWS EC2 in under 10 minutes.

<br/>

[🚀 Quick Start](#-quick-start) · [🏗 Architecture](#-architecture) · [📸 Screenshots](#-screenshots) · [☁️ AWS EC2 Deploy](#%EF%B8%8F-aws-ec2-deployment) · [🔬 How It Works](#-how-it-works) · [🛠 Commands](#-useful-commands)

</div>

---

## 📸 Screenshots

### Custom Flask Dashboard
```
┌─────────────────────────────────────────────────────────────────┐
│  ⚡ Cost Monitor                              ● LIVE            │
│  System Resource & Cost Tracking · Live Feed                    │
├──────────────────┬──────────────────┬──────────────────────────┤
│  🖥️  CPU USAGE   │  💾 MEMORY USAGE  │  💰 EST. COST            │
│                  │                  │                          │
│   23.4%          │   61.2%          │   $1.08                  │
│   ████░░░░░░     │   ██████░░░░     │                          │
├──────────────────┴──────────────────┴──────────────────────────┤
│  ▶ Activity Log                                                 │
│  02:33:41   CPU 23.4%   MEM 61.2%   $1.08                      │
│  02:33:39   CPU 21.0%   MEM 60.8%   $1.03                      │
│  02:33:37   CPU 19.5%   MEM 61.0%   $1.00                      │
└─────────────────────────────────────────────────────────────────┘
```
> 🌐 Live at: `http://YOUR_EC2_IP:5000`

---

### Grafana Dashboard
```
┌─────────────────────────────────────────────────────────────────┐
│  Cost Monitoring Dashboard          🔄 Refreshing every 5s      │
├────────────────┬────────────────┬───────────────────────────────┤
│  CPU Usage     │  Memory Usage  │  Estimated Cost               │
│  [GAUGE: 23%]  │  [GAUGE: 61%]  │  $1.08  ↑ trend              │
├────────────────┴────────────────┴───────────────────────────────┤
│  CPU Usage Over Time                                            │
│  100% ┤                                                         │
│   50% ┤   ╭──╮  ╭─╮    ╭──╮                                    │
│    0% ┤───╯  ╰──╯ ╰────╯  ╰─────────────────────────           │
│       └────────────────────────────────────────────── time      │
├─────────────────────────────────────────────────────────────────┤
│  Memory Usage Over Time          │  Estimated Cost Over Time    │
│  ████████████████████            │  ─────────────────────────   │
└──────────────────────────────────┴─────────────────────────────┘
```
> 🌐 Live at: `http://YOUR_EC2_IP:3000` — Login: `admin` / `admin`

---

### Prometheus Targets
```
┌─────────────────────────────────────────────────────────────────┐
│  Prometheus Targets                      http://IP:9090/targets │
├────────────────────┬───────┬──────────┬────────────────────────┤
│  Endpoint          │ State │ Last     │ Labels                  │
├────────────────────┼───────┼──────────┼────────────────────────┤
│  flask_app:5000    │ ● UP  │ 1.23ms   │ job="flask_app"        │
│  localhost:9090    │ ● UP  │ 0.54ms   │ job="prometheus"       │
└────────────────────┴───────┴──────────┴────────────────────────┘
```

---

## 🏗 Architecture

```
                        ┌─────────────────────────────────────────┐
                        │           AWS EC2 Instance               │
                        │         (Ubuntu 22.04 / t2.micro)        │
                        │                                          │
  Your Browser          │   ┌─────────────────────────────────┐   │
  ┌──────────┐          │   │       Docker Compose Network     │   │
  │          │─:5000───►│   │                                  │   │
  │  Chrome  │◄─HTML────│   │  ┌───────────┐   GET /metrics   │   │
  │  Firefox │          │   │  │           │◄────────────────┐ │   │
  │          │─:3000───►│   │  │  Flask    │                 │ │   │
  │          │◄─Grafana─│   │  │  :5000    │─/api/metrics──► │ │   │
  └──────────┘          │   │  │           │                 │ │   │
                        │   │  └─────┬─────┘            ┌────┴─┴──┐│
  Your Browser          │   │        │ exposes           │Prometheus││
  ┌──────────┐          │   │        │ /metrics          │  :9090  ││
  │          │─:9090───►│   │        │ (Prometheus fmt)  └────┬────┘│
  │ Prom UI  │◄─data────│   │                                 │     │
  └──────────┘          │   │                           query │     │
                        │   │                          ┌──────▼───┐ │
                        │   │                          │ Grafana  │ │
                        │   │                          │  :3000   │ │
                        │   │                          └──────────┘ │
                        │   └─────────────────────────────────────┘ │
                        └─────────────────────────────────────────────┘
```

### Data Flow
```
psutil (OS)
    │
    ▼
Flask app.py  ──── /api/metrics ────► Browser Dashboard (JS polls every 2s)
    │
    └──── /metrics (Prometheus format) ────► Prometheus (scrapes every 5s)
                                                  │
                                                  └──── PromQL queries ────► Grafana panels
```

---

## 📁 Project Structure

```
cost_monitoring_dashboard/
│
├── 📄 app.py                          # Flask backend — serves UI + /api/metrics + /metrics
├── 📄 requirements.txt                # Python deps: flask, psutil, prometheus_client
├── 🐳 Dockerfile                      # Builds Flask into a container image
├── 🐳 docker-compose.yml              # Orchestrates Flask + Prometheus + Grafana
├── 📄 .dockerignore                   # Excludes __pycache__, venv, .git from build
│
├── 📁 prometheus/
│   └── prometheus.yml                 # Scrape config — targets flask_app:5000
│
├── 📁 grafana/
│   ├── provisioning/
│   │   ├── datasources/
│   │   │   └── prometheus.yml        # Auto-wires Prometheus as default datasource
│   │   └── dashboards/
│   │       └── dashboard.yml         # Tells Grafana where to load dashboards from
│   └── dashboards/
│       └── cost_monitor.json         # Pre-built dashboard (6 panels, auto-loaded)
│
├── 📁 templates/
│   └── index.html                    # Custom HTML dashboard with JS live polling
│
└── 📁 static/
    └── style.css                     # Dark card-based dashboard styling
```

---

## ⚙️ How It Works

### 1. Metrics Collection (`app.py`)
```python
import psutil
from prometheus_client import Gauge, generate_latest

CPU_GAUGE    = Gauge('app_cpu_usage_percent',    'CPU usage %')
MEMORY_GAUGE = Gauge('app_memory_usage_percent', 'Memory usage %')
COST_GAUGE   = Gauge('app_estimated_cost',       'Estimated cost')

@app.route("/metrics")          # Prometheus scrapes this every 5 seconds
def prometheus_metrics():
    cpu    = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory().percent
    cost   = round((cpu * 0.02) + (memory * 0.01), 4)

    CPU_GAUGE.set(cpu)
    MEMORY_GAUGE.set(memory)
    COST_GAUGE.set(cost)
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)
```

### 2. Cost Formula
```
Estimated Cost = (CPU Usage × 0.02) + (Memory Usage × 0.01)

Example:
  CPU   = 25%   → 25 × 0.02 = 0.50
  Memory = 60%  → 60 × 0.01 = 0.60
  ─────────────────────────────────
  Total Cost     = $1.10
```

### 3. Prometheus Scrape Config (`prometheus/prometheus.yml`)
```yaml
scrape_configs:
  - job_name: "flask_app"
    static_configs:
      - targets: ["flask_app:5000"]   # Docker DNS resolves service name
```
> Prometheus visits `http://flask_app:5000/metrics` every **5 seconds** and stores the time-series data in its local TSDB (Time Series Database).

### 4. Frontend Live Polling (`templates/index.html`)
```javascript
async function fetchMetrics() {
    const response = await fetch('/api/metrics');      // calls Flask JSON endpoint
    const data     = await response.json();            // { cpu, memory, cost }

    document.getElementById('cpu-value').innerHTML  = `${data.cpu}%`;
    document.getElementById('mem-value').innerHTML  = `${data.memory}%`;
    document.getElementById('cost-value').textContent = `$${data.cost}`;

    document.getElementById('cpu-bar').style.width = `${data.cpu}%`;
    document.getElementById('mem-bar').style.width = `${data.memory}%`;
}
setInterval(fetchMetrics, 2000);    // refresh every 2 seconds
```

---

## 🚀 Quick Start

### Prerequisites
- Docker & Docker Compose installed
- Ports 5000, 9090, 3000 available

### Run Locally
```bash
# 1. Clone the repo
git clone https://github.com/YOUR_USERNAME/cost-monitoring-dashboard.git
cd cost-monitoring-dashboard

# 2. Start everything
docker compose up --build

# 3. Open in browser
open http://localhost:5000      # Flask dashboard
open http://localhost:3000      # Grafana  (admin/admin)
open http://localhost:9090      # Prometheus UI
```

> That's it. All three services start automatically.

---

## ☁️ AWS EC2 Deployment

### Step 1 — Launch EC2 Instance

| Setting | Value |
|---|---|
| AMI | Ubuntu Server 22.04 LTS |
| Instance Type | t2.micro (Free Tier) |
| Storage | 20 GB gp3 |
| Key Pair | Create new → save `.pem` file |

### Step 2 — Security Group Inbound Rules

| Port | Protocol | Source | Purpose |
|------|----------|--------|---------|
| 22   | TCP | My IP | SSH access |
| 5000 | TCP | 0.0.0.0/0 | Flask dashboard |
| 9090 | TCP | 0.0.0.0/0 | Prometheus UI |
| 3000 | TCP | 0.0.0.0/0 | Grafana UI |

### Step 3 — SSH Into Instance
```bash
chmod 400 your-key.pem
ssh -i your-key.pem ubuntu@YOUR_EC2_IP
```

### Step 4 — Install Docker
```bash
sudo apt update && sudo apt upgrade -y
sudo apt install -y docker.io docker-compose-plugin
sudo systemctl start docker && sudo systemctl enable docker
sudo usermod -aG docker $USER && newgrp docker
```

### Step 5 — Upload & Extract Project
```bash
# From your LOCAL machine:
scp -i your-key.pem cost_monitoring_dashboard.zip ubuntu@YOUR_EC2_IP:~/

# On EC2:
sudo apt install -y unzip
unzip cost_monitoring_dashboard.zip
cd cost_monitoring_dashboard
```

### Step 6 — Launch
```bash
docker compose up --build -d
```

### Step 7 — Verify
```bash
docker compose ps
# NAME         STATUS    PORTS
# flask_app    Up        0.0.0.0:5000->5000/tcp
# prometheus   Up        0.0.0.0:9090->9090/tcp
# grafana      Up        0.0.0.0:3000->3000/tcp
```

### Step 8 — Open in Browser

| Service | URL |
|---|---|
| Flask Dashboard | `http://YOUR_EC2_IP:5000` |
| Grafana | `http://YOUR_EC2_IP:3000` → admin/admin |
| Prometheus | `http://YOUR_EC2_IP:9090` |
| Metrics endpoint | `http://YOUR_EC2_IP:5000/metrics` |

---

## 🔬 How It Works — Deep Dive

### How Prometheus Scrapes Metrics

Prometheus is a **pull-based monitoring system**. Rather than your app pushing data to it, Prometheus actively calls your app's `/metrics` endpoint on a schedule.

```
Every 5 seconds:

Prometheus ──── GET http://flask_app:5000/metrics ────► Flask app
                                                              │
Flask app reads psutil → updates Gauges → returns:           │
                                                              ▼
# HELP app_cpu_usage_percent Current CPU usage in percent
# TYPE app_cpu_usage_percent gauge
app_cpu_usage_percent 23.4

# HELP app_memory_usage_percent Current memory usage in percent
# TYPE app_memory_usage_percent gauge
app_memory_usage_percent 61.2

# HELP app_estimated_cost Estimated compute cost (USD)
# TYPE app_estimated_cost gauge
app_estimated_cost 1.08

Prometheus stores all this as time-series data in its local TSDB.
```

You can then query it with **PromQL**:
```promql
app_cpu_usage_percent                          # current value
rate(app_cpu_usage_percent[5m])                # rate of change
avg_over_time(app_estimated_cost[1h])          # average cost over 1 hour
```

---

### Why Grafana is Used

Prometheus stores data but its built-in UI is basic — no colour, no flexible panel types, no alerting UI. **Grafana connects to Prometheus as a datasource** and turns raw time-series numbers into rich visual dashboards.

```
Prometheus TSDB                Grafana
(raw numbers) ──── PromQL ────► (beautiful panels)
                  query

This dashboard uses 6 panels:
  ┌──────────┬──────────┬──────────────────┐
  │ CPU Gauge│ Mem Gauge│ Cost Stat (number)│
  ├──────────┴──────────┴──────────────────┤
  │ CPU Timeseries    │ Memory Timeseries  │
  ├───────────────────┴────────────────────┤
  │ Estimated Cost Timeseries (full width) │
  └────────────────────────────────────────┘

Why not just use the Flask dashboard?
  ✅ Flask dashboard = great for quick live view
  ✅ Grafana = historical trends, alerting, team sharing,
               annotation, multiple datasources
```

This project provisions Grafana **automatically** via:
- `grafana/provisioning/datasources/prometheus.yml` — wires Prometheus in on first boot
- `grafana/dashboards/cost_monitor.json` — loads the pre-built dashboard, no manual clicks needed

---

### Why a Kubernetes Deployment Would Be Needed

This project currently runs on a **single EC2 instance with Docker Compose**. That's fine for learning — but in production, you'd move to Kubernetes for these reasons:

```
Docker Compose (now)          Kubernetes (production)
─────────────────────         ────────────────────────
1 server                  →   Many servers (nodes)
Manual scaling            →   Auto-scaling (HPA)
No self-healing           →   Pod restarts automatically
1 point of failure        →   High availability
Manual updates            →   Rolling deployments (zero downtime)
No resource limits        →   CPU/memory limits per container
```

A Kubernetes deployment for this project would look like:

```yaml
# flask-deployment.yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: flask-app
spec:
  replicas: 3                    # 3 copies for high availability
  selector:
    matchLabels:
      app: flask-app
  template:
    spec:
      containers:
      - name: flask-app
        image: your-registry/flask-app:latest
        ports:
        - containerPort: 5000
        resources:
          requests:
            cpu: "100m"          # guaranteed minimum
            memory: "128Mi"
          limits:
            cpu: "500m"          # hard ceiling
            memory: "256Mi"
---
# Prometheus would use the kube-prometheus-stack Helm chart
# Grafana would be deployed via the grafana Helm chart
```

**In Kubernetes, Prometheus discovers pods automatically** using ServiceMonitor CRDs — no need to hardcode `targets` in prometheus.yml:
```yaml
apiVersion: monitoring.coreos.com/v1
kind: ServiceMonitor
metadata:
  name: flask-app-monitor
spec:
  selector:
    matchLabels:
      app: flask-app       # auto-discovers any pod with this label
  endpoints:
  - port: http
    path: /metrics
    interval: 5s
```

---

## 🛠 Useful Commands

### Container Management
```bash
docker compose up -d              # Start all services (background)
docker compose down               # Stop all services
docker compose up --build -d      # Rebuild images and start
docker compose logs -f            # Live logs from all containers
docker compose logs -f flask_app  # Logs from Flask only
docker compose ps                 # Container status
docker compose restart            # Restart all containers
```

### Debugging
```bash
# Shell into Flask container
docker exec -it flask_app bash

# Check if metrics endpoint is working
curl http://localhost:5000/metrics

# Check JSON API
curl http://localhost:5000/api/metrics

# Check Prometheus targets
curl http://localhost:9090/api/v1/targets
```

### Auto-Start on EC2 Reboot
```bash
# Create systemd service
sudo nano /etc/systemd/system/cost-monitor.service
```
```ini
[Unit]
Description=Cost Monitoring Dashboard
Requires=docker.service
After=docker.service

[Service]
WorkingDirectory=/home/ubuntu/cost_monitoring_dashboard
ExecStart=/usr/bin/docker compose up
ExecStop=/usr/bin/docker compose down
Restart=always
User=ubuntu

[Install]
WantedBy=multi-user.target
```
```bash
sudo systemctl daemon-reload
sudo systemctl enable cost-monitor
sudo systemctl start cost-monitor
```

---

## 🔧 Configuration

### Change Scrape Interval
Edit `prometheus/prometheus.yml`:
```yaml
global:
  scrape_interval: 5s    # change to 15s for lower load
```

### Change Cost Weights
Edit `app.py`:
```python
cost = round((cpu_usage * 0.02) + (memory_usage * 0.01), 4)
#                         ^^^^                    ^^^^
#                    CPU weight            Memory weight
```

### Change Grafana Password
Edit `docker-compose.yml`:
```yaml
environment:
  - GF_SECURITY_ADMIN_PASSWORD=your_strong_password
```

---

## 🚨 Troubleshooting

| Problem | Fix |
|---|---|
| Port already in use | `sudo lsof -i :5000` → `sudo kill -9 <PID>` |
| Permission denied (Docker) | `sudo usermod -aG docker $USER` then `newgrp docker` |
| Grafana shows "No data" | Wait 30s — Prometheus needs to collect first points |
| EC2 connection refused | Check Security Group — add inbound rules for ports 5000, 3000, 9090 |
| Container won't start | `docker compose logs flask_app` — check for Python errors |
| Prometheus targets DOWN | Make sure Flask container started: `docker compose ps` |

---

## 📊 Exposed Metrics

| Metric Name | Type | Description |
|---|---|---|
| `app_cpu_usage_percent` | Gauge | Current CPU utilisation (0–100) |
| `app_memory_usage_percent` | Gauge | Current RAM utilisation (0–100) |
| `app_estimated_cost` | Gauge | Estimated cost: `(cpu×0.02)+(mem×0.01)` |

Query in Prometheus:
```promql
app_cpu_usage_percent
app_memory_usage_percent
app_estimated_cost
avg_over_time(app_estimated_cost[10m])
```

---

## 🛣 Roadmap

- [ ] Add disk I/O metrics (`psutil.disk_io_counters()`)
- [ ] Add network bandwidth metrics
- [ ] Add Prometheus alerting rules (AlertManager)
- [ ] Kubernetes manifests (Deployment, Service, ServiceMonitor)
- [ ] Helm chart for one-command K8s deploy
- [ ] HTTPS with Let's Encrypt (Certbot + Nginx)
- [ ] Grafana alerting → Slack / email notifications

---

## 📄 License

MIT License — free to use, modify, and distribute.

---

<div align="center">

**Built with ⚡ Flask · 🔥 Prometheus · 📊 Grafana · 🐳 Docker · ☁️ AWS**

If this helped you, give it a ⭐ on GitHub!

</div>
