def generate_advice(data):

    advice = []

    if data.get("hemoglobin"):
        if data["hemoglobin"] < 11:
            advice.append("Hemoglobin is low. Increase iron-rich food.")
        else:
            advice.append("Hemoglobin level is normal.")

    if data.get("glucose"):
        if data["glucose"] > 140:
            advice.append("Sugar level is high. Monitor diet.")
        else:
            advice.append("Blood sugar is normal.")

    if data.get("tsh"):
        if data["tsh"] > 4:
            advice.append("Thyroid level is high. Consult doctor.")
        else:
            advice.append("Thyroid level is normal.")

    if data.get("symptoms"):
        if "pain" in data["symptoms"]:
            advice.append("Take rest and monitor pain.")
        if "dizziness" in data["symptoms"]:
            advice.append("Stay hydrated.")

    if not advice:
        return "All parameters are normal. Continue regular checkups."

    return " ".join(advice)