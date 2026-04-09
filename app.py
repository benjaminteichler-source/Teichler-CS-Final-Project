from flask import Flask, render_template, request, jsonify
import psutil
from ping3 import ping
import json
import os
from datetime import datetime
import threading
import time

try:
    import nvidia_ml_py as nvml
    nvml.nvmlInit()
    GPU_AVAILABLE = True
except ImportError:
    GPU_AVAILABLE = False

app = Flask(__name__)

LOG_FILE = "logs/system_stats.json"

# Ensure logs directory exists
os.makedirs("logs", exist_ok=True)

def log_stats(cpu, memory, disk, gpu=None):
    entry = {
        "timestamp": datetime.now().isoformat(),
        "cpu": cpu,
        "memory": memory,
        "disk": disk,
        "gpu": gpu
    }

    # If file doesn't exist or is empty, start with empty list
    if not os.path.exists(LOG_FILE) or os.stat(LOG_FILE).st_size == 0:
        data = []
    else:
        with open(LOG_FILE, "r") as f:
            try:
                data = json.load(f)
            except json.JSONDecodeError:
                data = []

    data.append(entry)

    MAX_ENTRIES = 100
    data = data[-MAX_ENTRIES:]

    with open(LOG_FILE, "w") as f:
        json.dump(data, f, indent=4)

def background_stats_logger():
    while True:
        cpu = psutil.cpu_percent(interval=1)
        memory = psutil.virtual_memory().percent
        disk = psutil.disk_usage('/').percent
        # GPU usage (handle no GPU case)
        gpu = None
        if GPU_AVAILABLE:
            try:
                handle = nvml.nvmlDeviceGetHandleByIndex(0)
                util = nvml.nvmlDeviceGetUtilizationRates(handle)
                gpu = util.gpu
            except:
                gpu = None
        log_stats(cpu, memory, disk, gpu)
        time.sleep(3)  # Log every 3 seconds to match your JS interval

# Start the background thread
stats_thread = threading.Thread(target=background_stats_logger, daemon=True)
stats_thread.start()

@app.route("/", methods=["GET", "POST"])
def dashboard():
    # System stats
    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory().percent
    disk = psutil.disk_usage('/').percent
    # GPU usage (handle no GPU case)
    gpu = None
    if GPU_AVAILABLE:
        try:
            handle = nvml.nvmlDeviceGetHandleByIndex(0)
            util = nvml.nvmlDeviceGetUtilizationRates(handle)
            gpu = util.gpu
        except:
            gpu = None

    log_stats(cpu, memory, disk, gpu)  # Log for history

    # Network ping
    ping_result = None
    host = None
    if request.method == "POST":
        host = request.form.get("host")
        if host:
            ping_result = ping(host)

    return render_template("dashboard.html",
                           cpu=cpu,
                           memory=memory,
                           disk=disk,
                           ping_result=ping_result,
                           host=host)

@app.route("/stats", methods=["GET"])
def get_stats():
    """API route to get JSON stats for charts"""
    if os.path.exists(LOG_FILE):
        with open(LOG_FILE, "r") as f:
            data = json.load(f)
    else:
        data = []
    return jsonify(data)

if __name__ == "__main__":
    app.run(debug=True)