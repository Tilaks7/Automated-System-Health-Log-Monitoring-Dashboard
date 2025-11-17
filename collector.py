
# collector.py
# Collect system metrics periodically and store into SQLite DB.

import time, sqlite3, json, argparse, os
from datetime import datetime
try:
    import psutil
except ImportError:
    raise

CONFIG_PATH = "config.json"

def load_config():
    if not os.path.exists(CONFIG_PATH):
        with open("config.example.json") as f:
            return json.load(f)
    with open(CONFIG_PATH) as f:
        return json.load(f)

def write_metrics(db_path):
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    ts = datetime.utcnow().isoformat()
    cpu = psutil.cpu_percent(interval=1)
    mem = psutil.virtual_memory()._asdict()
    disk = psutil.disk_usage("/")._asdict()
    net = psutil.net_io_counters()._asdict()

    cur.execute(
        "INSERT INTO metrics(timestamp, cpu_percent, mem_total, mem_used, mem_percent, disk_total, disk_used, disk_percent, bytes_sent, bytes_recv) VALUES (?,?,?,?,?,?,?,?,?,?)",
        (ts, cpu, mem['total'], mem['used'], mem['percent'], disk['total'], disk['used'], disk['percent'], net['bytes_sent'], net['bytes_recv'])
    )
    conn.commit()
    conn.close()

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--interval", type=int, help="collection interval in seconds", default=None)
    args = parser.parse_args()
    cfg = load_config()
    interval = args.interval or cfg.get("collection_interval_seconds", 60)
    db_path = cfg.get("db_path", "monitor.db")
    print(f"Starting collector: interval={interval}s, db={db_path}")
    try:
        while True:
            write_metrics(db_path)
            time.sleep(interval)
    except KeyboardInterrupt:
        print("Collector stopped by user")

if __name__ == "__main__":
    main()
