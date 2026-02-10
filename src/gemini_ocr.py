from google import genai
from PIL import Image
import json
import os

# ----------------------------
# CONFIGURE API KEY
# ----------------------------
client = genai.Client(api_key="")

# ----------------------------
# PATHS
# ----------------------------
IMAGE_PATH = "images/page1.jpg"
OUTPUT_PATH = "outputs/result.json"

# ----------------------------
# CHECK IMAGE
# ----------------------------
if not os.path.exists(IMAGE_PATH):
    print("Image not found:", IMAGE_PATH)
    exit()

image = Image.open(IMAGE_PATH)

prompt = """
You are an OCR engine.
Extract all readable English text from this handwritten exam page.
Preserve paragraphs and line breaks.
Return only the text.
"""

# ----------------------------
# GEMINI OCR
# ----------------------------
response = client.models.generate_content(
    model="gemini-2.0-flash",
    contents=[prompt, image]
)

text = response.text

# ----------------------------
# SAVE OUTPUT
# ----------------------------
os.makedirs("outputs", exist_ok=True)

with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
    json.dump(
        {
            "image": IMAGE_PATH,
            "text": text
        },
        f,
        indent=4,
        ensure_ascii=False
    )

print("OCR Completed Successfully")
print("Saved to:", OUTPUT_PATH)
print(text)
