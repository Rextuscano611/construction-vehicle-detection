import requests
import base64
import os

API_KEY = ""

url = "https://api.x.ai/v1/chat/completions"

headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

# Pick any image automatically
image_name = os.listdir("frames")[0]
image_path = os.path.join("frames", image_name)

with open(image_path, "rb") as img:
    encoded = base64.b64encode(img.read()).decode("utf-8")

data = {
    "model": "grok-2-vision-latest",   # updated model name
    "messages": [
        {
            "role": "user",
            "content": f"""
Detect all vehicles in this image.

Return STRICT JSON in this format:
[
  {{
    "label": "car",
    "bbox": [x1, y1, x2, y2]
  }}
]

Image (base64):
{encoded}
"""
        }
    ]
}

response = requests.post(url, headers=headers, json=data)

print("Status:", response.status_code)
print("Response:", response.text)