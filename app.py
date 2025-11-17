
# app.py
# Simple Flask dashboard that reads from monitor.db (or sample JSON) and displays metrics and alerts.

from flask import Flask, render_template, jsonify, send_from_directory
import sqlite3, os, json

app = Flask(__name__, static_folder='static', template_folder='templates')
DB = "monitor.db"

def get_db_metrics(limit=50):
    if os.path.exists(DB):
        conn = sqlite3.connect(DB)
        cur = conn.cursor()
        cur.execute("SELECT timestamp, cpu_percent, mem_percent, disk_percent, bytes_sent, bytes_recv FROM metrics ORDER BY id DESC LIMIT ?", (limit,))
        rows = cur.fetchall()
        conn.close()
        return [{"timestamp":r[0],"cpu":r[1],"mem":r[2],"disk":r[3],"sent":r[4],"recv":r[5]} for r in rows][::-1]
    else:
        # fallback sample
        try:
            with open("sample_metrics.json") as f:
                return json.load(f)
        except:
            return []

def get_alerts(limit=50):
    if os.path.exists(DB):
        conn = sqlite3.connect(DB)
        cur = conn.cursor()
        cur.execute("SELECT timestamp, level, message FROM alerts ORDER BY id DESC LIMIT ?", (limit,))
        rows = cur.fetchall()
        conn.close()
        return [{"timestamp":r[0],"level":r[1],"message":r[2]} for r in rows]
    else:
        try:
            with open("sample_alerts.json") as f:
                return json.load(f)
        except:
            return []

@app.route("/")
def index():
    return render_template("dashboard.html")

@app.route("/api/metrics")
def api_metrics():
    return jsonify(get_db_metrics())

@app.route("/api/alerts")
def api_alerts():
    return jsonify(get_alerts())

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
