import sqlite3

DB_PATH = r"C:\Users\Rex\OneDrive\Desktop\social_pill\truck_project\detections.db"

def delete_by_id(detection_id):
    conn = sqlite3.connect(DB_PATH)
    conn.execute("DELETE FROM detections WHERE id = ?", (detection_id,))
    conn.commit()
    conn.close()
    print(f"Deleted entry ID: {detection_id}")

def delete_all():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("DELETE FROM detections")
    conn.commit()
    conn.close()
    print("All entries deleted!")

def delete_by_class(vehicle_class):
    conn = sqlite3.connect(DB_PATH)
    conn.execute("DELETE FROM detections WHERE vehicle_class = ?", (vehicle_class,))
    conn.commit()
    conn.close()
    print(f"Deleted all {vehicle_class} entries!")

def view_all():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM detections")
    rows = cursor.fetchall()
    conn.close()
    if len(rows) == 0:
        print("No entries found!")
    else:
        print(f"Total entries: {len(rows)}")
        print("-" * 60)
        for row in rows:
            print(f"ID: {row[0]} | Class: {row[1]} | Conf: {row[2]} | Time: {row[3]}")
            print("-" * 60)