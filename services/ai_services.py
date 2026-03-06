import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

def get_ai_response(history):
    for m in client.models.list():
        print(m.name)
    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=history
        )

        return response.text

    except Exception as e:
        raise RuntimeError(f"Gemini API failed: {str(e)}")