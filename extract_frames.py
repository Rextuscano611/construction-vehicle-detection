import cv2
import os
import re

video_path = "videos/video16.mp4"
output_folder = "frames"

os.makedirs(output_folder, exist_ok=True)

# ✅ Find max existing frame index
existing_files = os.listdir(output_folder)

max_index = -1
for file in existing_files:
    match = re.search(r'frame_(\d+)', file)
    if match:
        num = int(match.group(1))
        if num > max_index:
            max_index = num

start_index = max_index + 1

cap = cv2.VideoCapture(video_path)

frame_rate = 10
count = 0
saved = start_index

while True:
    ret, frame = cap.read()
    if not ret:
        break

    if count % frame_rate == 0:
        filename = f"{output_folder}/frame_{saved}.jpg"
        cv2.imwrite(filename, frame)
        saved += 1

    count += 1

cap.release()

print(f"Saved frames from {start_index} to {saved}")