# system-health-log-monitor

**Automated System Health & Log Monitoring Dashboard**

A lightweight Python-based tool that collects system metrics (CPU, memory, disk, network), scans log files for error patterns, stores findings, and displays them on a simple Flask dashboard. Includes alerting via email or Slack (optional).

## Features
- Periodic collection of system metrics using `psutil`.
- Log scanning for configurable error/warning patterns.
- Stores data in a lightweight SQLite database.
- Real-time dashboard with metric graphs and recent alerts (Flask + Chart.js).
- Configurable alerting via SMTP (email) or Slack webhook.
- Easy to run locally or deploy in a small server/VM.

## Repository structure
```
system-health-log-monitor/
├── app.py                     # Flask dashboard and API
├── collector.py               # Metric collection & DB writer
├── log_monitor.py             # Log scanner & alert generator
├── requirements.txt
├── config.example.json
├── init_db.py                 # Initialize SQLite DB schema + sample data
├── templates/
│   └── dashboard.html
├── static/
│   └── (js/css assets)
├── sample_logs/
│   └── example.log
├── monitor.db                 # optional sample DB (not included by default)
├── README.md
└── LICENSE
```

## Quick start (local)
1. Create a virtual environment and install dependencies:
```bash
python -m venv venv
source venv/bin/activate   # or venv\Scripts\activate on Windows
pip install -r requirements.txt
```

2. Copy `config.example.json` to `config.json` and edit alerting settings.

3. Initialize the database with sample data:
```bash
python init_db.py
```

4. Run the collector (in another terminal or as a background job / scheduled task):
```bash
python collector.py --interval 30
```

5. Run the log scanner (can also be scheduled):
```bash
python log_monitor.py --log sample_logs/example.log
```

6. Start the Flask dashboard:
```bash
python app.py
# then open http://127.0.0.1:5000 in your browser
```

## Deployment notes
- Run `collector.py` and `log_monitor.py` as system services, Docker containers, or scheduled tasks.
- For production, secure your Flask app (reverse proxy, SSL) and restrict access.

## Resume-ready description
Developed an automated **System Health & Log Monitoring Dashboard** using Python (psutil, Flask, SQLite). Implemented metric collection, log parsing, alerting via email/Slack, and a real-time dashboard for visualization. Reduced mean time to detection by enabling proactive alerts and centralized visibility.

---

See the repository files for implementation details and usage instructions.
