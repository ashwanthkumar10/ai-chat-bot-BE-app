import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

def get_ai_response(msg: str) -> str:
    # for m in client.models.list():
    #     print(m.name)
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=msg
    )
    return response.text