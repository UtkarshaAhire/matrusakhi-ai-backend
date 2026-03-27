import re

def extract_entities(text):

    text = text.lower()

    symptoms = []
    if "bp" in text or "pressure" in text:
        symptoms.append("bp")
    if "dizziness" in text:
        symptoms.append("dizziness")
    if "pain" in text:
        symptoms.append("pain")

    # medical values extraction
    hb = re.search(r'hemoglobin.*?(\d+\.?\d*)', text)
    glucose = re.search(r'(glucose|sugar).*?(\d+\.?\d*)', text)
    tsh = re.search(r'tsh.*?(\d+\.?\d*)', text)

    return {
        "symptoms": symptoms,
        "hemoglobin": float(hb.group(1)) if hb else None,
        "glucose": float(glucose.group(2)) if glucose else None,
        "tsh": float(tsh.group(1)) if tsh else None,
        "medicines": [],
        "duration": [],
        "dates": []
    }