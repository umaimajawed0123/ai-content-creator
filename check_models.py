"""
Yeh helper script batati hai ke aapki API key par kaun kaun se models chal sakte hain.
Chalane ka tareeqa:  python check_models.py
"""
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

print("Yeh models text generate kar sakte hain:\n")
for m in client.models.list():
    if "generateContent" in (m.supported_actions or []):
        print("  ", m.name.replace("models/", ""))
