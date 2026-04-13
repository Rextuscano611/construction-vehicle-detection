import cv2
from ultralytics import YOLO
import os
from datetime import datetime
from database import init_db, save_detection

model = YOLO(r"C:\Users\Rex\OneDrive\Desktop\social_pill\truck_project\model_v5_newtrucks.pt")

SNAPSHOTS_DIR = r"C:\Users\Rex\OneDrive\Desktop\social_pill\truck_project\snapshots"
os.makedirs(SNAPSHOTS_DIR, exist_ok=True)

init_db()

#cap = cv2.VideoCapture(0)
cap = cv2.VideoCapture("")
cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)

if not cap.isOpened():
    print("Cannot open camera")
else:
    print("Camera opened!")

last_saved_time = 0
SAVE_INTERVAL = 5
frame_count = 0

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame_count += 1
    if frame_count % 3 != 0:
        continue

    results = model.predict(
        source=frame,
        conf=0.15,
        verbose=False,
        imgsz=416
    )

    annotated_frame = results[0].plot()

    current_time = datetime.now().timestamp()

    for r in results:
        for box in r.boxes:
            vehicle_class = model.names[int(box.cls)]
            confidence = round(float(box.conf), 2)

            if current_time - last_saved_time >= SAVE_INTERVAL:
                timestamp_str = datetime.now().strftime("%Y%m%d_%H%M%S")
                snapshot_name = f"{vehicle_class}_{timestamp_str}.jpg"
                snapshot_path = os.path.join(SNAPSHOTS_DIR, snapshot_name)

                cv2.imwrite(snapshot_path, annotated_frame)

                save_detection(vehicle_class, confidence, snapshot_path)
                last_saved_time = current_time
                print(f"Snapshot saved: {snapshot_name}")

    cv2.imshow("Truck Detection", annotated_frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()