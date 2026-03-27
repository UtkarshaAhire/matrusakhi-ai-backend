import re

def fix_value(val):
    """
    Fix OCR mistakes like:
    118 -> 11.8
    105 -> 10.5
    """
    if val is None:
        return None

    # realistic medical range check
    if val > 30:
        val = val / 10
    if val > 20:   # still suspicious
        val = None

    return val


def extract_entities(text):

    text = text.lower()

    symptoms = []
    if "bp" in text or "pressure" in text:
        symptoms.append("bp")
    if "dizziness" in text:
        symptoms.append("dizziness")
    if "pain" in text:
        symptoms.append("pain")

    # extraction
    hb = re.search(r'hemoglobin.*?(\d+\.?\d*)', text)
    glucose = re.search(r'(glucose|sugar).*?(\d+\.?\d*)', text)
    tsh = re.search(r'tsh.*?(\d+\.?\d*)', text)

    # convert + fix
    hemoglobin = float(hb.group(1)) if hb else None
    glucose_val = float(glucose.group(2)) if glucose else None
    tsh_val = float(tsh.group(1)) if tsh else None

    # FIX OCR errors
    hemoglobin = fix_value(hemoglobin)
    glucose_val = fix_value(glucose_val)
    tsh_val = fix_value(tsh_val)

    return {
        "symptoms": symptoms,
        "hemoglobin": hemoglobin,
        "glucose": glucose_val,
        "tsh": tsh_val,
        "medicines": [],
        "duration": [],
        "dates": []
    }