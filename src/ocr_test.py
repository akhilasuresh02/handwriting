import os
import json
from paddleocr import PaddleOCR

# Initialize OCR
ocr = PaddleOCR(use_angle_cls=False, lang="en")

# Image path
IMAGE_PATH = "images/handwritten/sample.jpeg"

# Output path
OUTPUT_PATH = "outputs/results.json"

# Run OCR
results = ocr.ocr(IMAGE_PATH)

output_data = []

for i, line in enumerate(results[0]):
    box = line[0]
    text = line[1][0]
    confidence = float(line[1][1])

    output_data.append({
        "region_id": f"r{i}",
        "bounding_box": box,
        "text": text,
        "confidence": confidence
    })

# Ensure outputs folder exists
os.makedirs("outputs", exist_ok=True)

# Save JSON
with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
    json.dump(output_data, f, indent=4)

print("OCR completed.")
print(f"Saved {len(output_data)} regions to {OUTPUT_PATH}")
