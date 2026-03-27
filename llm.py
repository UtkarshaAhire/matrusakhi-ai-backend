from google import genai

client = genai.Client(api_key="AIzaSyAUr9VXw8vEynUaUAabQwQvvMND1wsWxO8")

def generate_advice_llm(data, flags):

    try:
        prompt = f"""
        You are a medical assistant for pregnant women.

        Patient data:
        {data}

        Detected conditions:
        {flags}

        Give simple, safe, and personalized advice in easy language.
        """

        response = client.models.generate_content(
            model="gemini-1.5-flash-latest",   # FIXED MODEL NAME
            contents=prompt
        )

        return response.text

    except Exception as e:
        print("LLM ERROR:", e)
        return "AI service temporarily unavailable."