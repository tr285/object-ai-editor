from fastapi import FastAPI, UploadFile, Form
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import shutil, os
from datetime import datetime

from backend.detection.yolo_model import detect_object
from backend.processing.crop import crop_object
from backend.processing.modify import apply_color
from backend.rag.rag_engine import interpret_command
from backend.pipeline.producer import send_event
from backend.dashboard import router as dashboard_router

# ✅ CREATE APP FIRST
app = FastAPI()

# ✅ CONFIG
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ STATIC FILES
app.mount("/images", StaticFiles(directory="images"), name="images")

# ✅ ROUTES
app.include_router(dashboard_router)

# folders
os.makedirs("images/input", exist_ok=True)
os.makedirs("images/output", exist_ok=True)


@app.get("/")
def root():
    return {"message": "AI System Running 🚀"}


@app.post("/process/")
async def process(file: UploadFile, command: str = Form(...)):
    path = f"images/input/{file.filename}"

    with open(path, "wb") as f:
        shutil.copyfileobj(file.file, f)

    # detect + crop
    results = detect_object(path)
    cropped = crop_object(path, results)

    # AI command
    action = interpret_command(command)

    # modify image
    output = apply_color(cropped, action)

    # send event to Kafka
    event = {
        "command": command,
        "output": output,
        "timestamp": str(datetime.now())
    }

    send_event(event)

    return {"output_image": f"http://127.0.0.1:8000/{output}"}