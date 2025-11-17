
# log_monitor.py
# Scan a log file for error patterns and insert alerts into DB. Optionally send alerts.

import argparse, sqlite3, json, os, time
from datetime import datetime
try:
    import requests
except ImportError:
    pass

CONFIG_PATH = "config.json"

def load_config():
    if not os.path.exists(CONFIG_PATH):
        with open("config.example.json") as f:
            return json.load(f)
    with open(CONFIG_PATH) as f:
        return json.load(f)

def send_slack(webhook, text):
    payload = { "text": text }
    try:
        requests.post(webhook, json=payload, timeout=5)
    except Exception as e:
        print("Slack send failed:", e)

def scan_log(logfile, db_path, keywords, slack_hook=None):
    # Keep track of last read position in a simple way (pos file)
    posfile = logfile + ".pos"
    last_pos = 0
    if os.path.exists(posfile):
        with open(posfile, "r") as f:
            try:
                last_pos = int(f.read().strip())
            except:
                last_pos = 0
    with open(logfile, "r", encoding='utf-8', errors='ignore') as f:
        f.seek(last_pos)
        lines = f.readlines()
        new_pos = f.tell()
    with open(posfile, "w") as f:
        f.write(str(new_pos))

    matches = []
    for ln in lines:
        for kw in keywords:
            if kw in ln:
                matches.append(ln.strip())
                break

    if not matches:
        return 0

    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    for m in matches:
        ts = datetime.utcnow().isoformat()
        cur.execute("INSERT INTO alerts(timestamp, level, message) VALUES (?,?,?)", (ts, "ERROR", m[:1000]))
        if slack_hook:
            send_slack(slack_hook, f"[ALERT] {m.strip()}")
    conn.commit()
    conn.close()
    return len(matches)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--log", required=True, help="Path to log file")
    args = parser.parse_args()
    cfg = load_config()
    db_path = cfg.get("db_path", "monitor.db")
    keywords = cfg.get("log_monitor", {}).get("error_keywords", ["ERROR","CRITICAL","Exception"])
    slack_hook = cfg.get("alerting", {}).get("slack", {}).get("webhook_url")
    cnt = scan_log(args.log, db_path, keywords, slack_hook)
    print(f"Found {cnt} new alerts")

if __name__ == "__main__":
    main()
