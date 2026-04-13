import sqlite3
import os
from datetime import datetime

DB_PATH = r"C:\Users\Rex\OneDrive\Desktop\social_pill\truck_project\detections.db"
SNAPSHOTS_DIR = r"C:\Users\Rex\OneDrive\Desktop\social_pill\truck_project\snapshots"

os.makedirs(SNAPSHOTS_DIR, exist_ok=True)

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS detections (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            vehicle_class TEXT,
            confidence REAL,
            timestamp TEXT,
            snapshot_path TEXT
        )
    ''')
    conn.commit()
    conn.close()
    print("Database initialized!")

def save_detection(vehicle_class, confidence, snapshot_path):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cursor.execute('''
        INSERT INTO detections (vehicle_class, confidence, timestamp, snapshot_path)
        VALUES (?, ?, ?, ?)
    ''', (vehicle_class, confidence, timestamp, snapshot_path))
    conn.commit()
    conn.close()
    print(f"Saved: {vehicle_class} | {confidence} | {timestamp}")

def get_all_detections():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM detections ORDER BY timestamp DESC")
    rows = cursor.fetchall()
    conn.close()
    return rows

if __name__ == "__main__":
    init_db()
    print("Database ready!")