from fastapi import FastAPI, UploadFile, Form
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import shutil
import os
import json
import re

# AI modules
from backend.detection.yolo_model import detect_object
from backend.processing.crop import crop_object
from backend.processing.modify import apply_color
from backend.rag.rag_engine import interpret_command

app = FastAPI()

# ✅ Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ Ensure folders exist
os.makedirs("images/input", exist_ok=True)
os.makedirs("images/output", exist_ok=True)

# ✅ Serve images
app.mount("/images", StaticFiles(directory="images"), name="images")


# 🧠 Clean JSON from LLM output
def clean_json(text):
    match = re.search(r'\{.*\}', text, re.DOTALL)
    return match.group(0) if match else "{}"


@app.get("/")
def root():
    return {"message": "AI Object System Running 🚀"}


@app.post("/process/")
async def process_image(file: UploadFile, command: str = Form(...)):
    input_path = f"images/input/{file.filename}"

    # Save input image
    with open(input_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # 🔍 Object detection
    results = detect_object(input_path)

    # ✂️ Crop object
    cropped_path = crop_object(input_path, results)

    # 🧠 RAG + Local LLM
    rag_output = interpret_command(command)
    print("RAW LLM OUTPUT:", rag_output)

    cleaned = clean_json(rag_output)

    try:
        action = json.loads(cleaned)
    except:
        action = {}

    print("FINAL ACTION:", action)

    # 🎨 Apply modification
    output_path = apply_color(cropped_path, action)

    return {
        "output_image": f"http://127.0.0.1:8000/{output_path}"
    }