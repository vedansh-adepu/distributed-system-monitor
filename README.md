# Distributed System Monitor 📊

![Docker](https://img.shields.io/badge/Docker-Enabled-blue)
![Python](https://img.shields.io/badge/Python-3.9-green)
![Grafana](https://img.shields.io/badge/Grafana-Dashboard-orange)

## Overview
A lightweight, containerized monitoring solution that tracks real-time system health metrics (CPU, Memory, Latency) across distributed services.

## Architecture
- **Exporter (Python):** Uses `psutil` to scrape kernel-level metrics.
- **Prometheus:** Time-series database that scrapes the Python exporter every 5 seconds.
- **Grafana:** Visualizes the data in real-time dashboards.
- **Docker Compose:** Orchestrates the multi-container environment.

## Quick Start
```bash
# Start the stack
docker-compose up --build