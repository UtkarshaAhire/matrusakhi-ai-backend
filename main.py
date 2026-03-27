from fastapi import FastAPI, UploadFile, File
import shutil

from ocr import extract_text
from ner import extract_entities
from model import predict
from utils import generate_advice

app = FastAPI()


# TEXT INPUT
@app.post("/analyze-text")
async def analyze_text(data: dict):

    text = data["text"]

    entities = extract_entities(text)
    risk, confidence = predict(text)

    advice = generate_advice({
        "hemoglobin": entities.get("hemoglobin"),
        "glucose": entities.get("glucose"),
        "tsh": entities.get("tsh"),
        "symptoms": entities.get("symptoms")
    })

    return {
        "risk": risk,
        "confidence": confidence,
        "data": entities,
        "advice": advice
    }


# IMAGE INPUT
@app.post("/analyze-report")
async def analyze_report(file: UploadFile = File(...)):

    file_path = f"temp_{file.filename}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    text = extract_text(file_path)

    entities = extract_entities(text)
    risk, confidence = predict(text)

    advice = generate_advice({
        "hemoglobin": entities.get("hemoglobin"),
        "glucose": entities.get("glucose"),
        "tsh": entities.get("tsh"),
        "symptoms": entities.get("symptoms")
    })

    return {
        "risk": risk,
        "confidence": confidence,
        "data": entities,
        "advice": advice
    }