# System Dashboard

A Flask-based web dashboard for monitoring system stats (CPU, memory, disk, and GPU usage) in real-time.

## Features
- Live charts for CPU, memory, and disk usage
- GPU monitoring (NVIDIA GPUs via nvidia-ml-py)
- Background logging every 3 seconds
- Network ping tool
- Responsive web interface

## Setup
1. Clone the repo and navigate to the directory.
2. Create a virtual environment:
   ```
   python -m venv venv
   ```
3. Activate it:
   - Windows: `venv\Scripts\activate`
   - macOS/Linux: `source venv/bin/activate`
4. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
5. Run the app:
   ```
   python app.py
   ```
6. Open `http://127.0.0.1:5000` in your browser.

## Requirements
- Python 3.8+
- NVIDIA GPU (optional, for GPU stats)
- Flask, psutil, ping3, nvidia-ml-py

## Deployment
See the CI/CD workflow for automated deployment options. For manual deployment, use platforms like Render or Railway.

## Notes
- GPU stats are only collected if an NVIDIA GPU is detected.
- Logs are stored in `logs/system_stats.json` (ignored by Git).