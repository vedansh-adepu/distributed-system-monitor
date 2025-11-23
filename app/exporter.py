import time
import random
import psutil
from prometheus_client import start_http_server, Gauge

# Define Metrics (Gauges allow values to go up and down)
CPU_USAGE = Gauge('system_cpu_usage_percent', 'Current CPU usage percentage')
MEMORY_USAGE = Gauge('system_memory_usage_percent', 'Current RAM usage percentage')
REQUEST_LATENCY = Gauge('network_request_latency_ms', 'Simulated network latency')

def collect_metrics():
    """
    Loop to gather system metrics and update Prometheus Gauges.
    """
    print("Starting Metric Collection...")
    while True:
        # 1. Get Real System Metrics
        cpu = psutil.cpu_percent(interval=1)
        memory = psutil.virtual_memory().percent
        
        # 2. Simulate Network Latency (Random jitter)
        latency = random.uniform(10, 150)

        # 3. Update Prometheus Gauges
        CPU_USAGE.set(cpu)
        MEMORY_USAGE.set(memory)
        REQUEST_LATENCY.set(latency)

        print(f"Metrics Updated - CPU: {cpu}%, Mem: {memory}%, Latency: {latency:.2f}ms")
        time.sleep(2)

if __name__ == "__main__":
    # Start Prometheus metrics server on port 8000
    start_http_server(8000)
    print("System Monitor Exporter running on port 8000...")
    collect_metrics()