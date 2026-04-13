from ultralytics import YOLO
import os

# load model
model = YOLO("model_v1_baseline.pt")

# create labels folder
output_folder = "labels"
os.makedirs(output_folder, exist_ok=True)

# 🔥 correct mapping
class_mapping = {
    1: 0,  # Auto Rickshaw
    3: 1,  # Car
    6: 2,  # Tempo-Truck
    7: 3,  # bus
    8: 4,  # tractor
    9: 5,  # van
    4: 2   # JCB → treat as truck
}

results = model.predict(source="frames", conf=0.25)

for r in results:
    file_name = os.path.basename(r.path).replace(".jpg", ".txt")
    label_path = os.path.join(output_folder, file_name)

    lines = []

    for box in r.boxes:
        cls = int(box.cls[0])

        # DEBUG PRINT
        print(f"{file_name} → detected class:", cls)

        if cls not in class_mapping:
            continue

        new_cls = class_mapping[cls]

        x_center, y_center, w, h = box.xywhn[0].tolist()

        line = f"{new_cls} {x_center} {y_center} {w} {h}"
        lines.append(line)

    # ✅ WRITE ONLY AFTER LOOP
    with open(label_path, "w") as f:
        f.write("\n".join(lines))

print("✅ Done. Labels generated.")