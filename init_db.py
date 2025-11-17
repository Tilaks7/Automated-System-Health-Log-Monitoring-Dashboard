
# init_db.py
# Initialize SQLite DB (metrics + alerts) and insert sample rows.

import sqlite3, os
from datetime import datetime, timedelta
import json

DB = "monitor.db"
if os.path.exists(DB):
    print("monitor.db already exists - not overwriting")
else:
    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    cur.execute("""CREATE TABLE metrics (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        timestamp TEXT,
        cpu_percent REAL,
        mem_total INTEGER,
        mem_used INTEGER,
        mem_percent REAL,
        disk_total INTEGER,
        disk_used INTEGER,
        disk_percent REAL,
        bytes_sent INTEGER,
        bytes_recv INTEGER
    )""")
    cur.execute("""CREATE TABLE alerts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        timestamp TEXT,
        level TEXT,
        message TEXT
    )""")
    # insert sample data (last 6 minutes)
    now = datetime.utcnow()
    for i in range(6):
        t = (now - timedelta(minutes=5-i)).isoformat()
        cur.execute("""INSERT INTO metrics (timestamp, cpu_percent, mem_total, mem_used, mem_percent, disk_total, disk_used, disk_percent, bytes_sent, bytes_recv)
                       VALUES (?,?,?,?,?,?,?,?,?,?)""",
                    (t, 10+i, 8000000000, 3000000000 + i*10000000, 37+i, 120000000000, 60000000000, 50, 123456+i*1000, 654321+i*500))
    cur.execute("INSERT INTO alerts (timestamp, level, message) VALUES (?,?,?)", (now.isoformat(), "ERROR", "Sample error: failed to connect to 10.0.0.5"))
    conn.commit()
    conn.close()
    print("monitor.db created with sample data")
