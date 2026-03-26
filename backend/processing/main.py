from fastapi import FastAPI, UploadFile, Form
import shutil

from backend.detection.yolo_model import detect_object
from backend.processing.crop import crop_object
from backend.processing.modify import apply_color
from backend.nlp.command_parser import parse_command
from backend.rag.rag_engine import interpret_command
import json

rag_output = interpret_command(command)

print("RAG OUTPUT:", rag_output)  # debug

try:
    action = json.loads(rag_output)
except:
    action = {}

app = FastAPI()

@app.post("/process/")
async def process_image(file: UploadFile, command: str = Form(...)):
    input_path = f"images/input/{file.filename}"

    with open(input_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    results = detect_object(input_path)
    cropped_path = crop_object(input_path, results)
    rag_output = interpret_command(command)

try:
    action = json.loads(rag_output)
except:
    action = {}

    if "color" in action:
        output_path = apply_color(cropped_path, action)
    else:
        output_path = cropped_path

    return {"output_image": output_path}