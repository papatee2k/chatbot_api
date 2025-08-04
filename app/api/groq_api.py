import os
import httpx
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"
MODEL = "llama3-8b-8192"
TEMPERATURE = 0.7

def build_headers():
    if not GROQ_API_KEY:
        raise ValueError("GROQ_API_KEY is not set in the environment variables.")
    return {
    'Authorization': f'Bearer {GROQ_API_KEY}',
    'Content-Type': 'application/json',
    }

def build_payload(messages):
    return {
        "model": MODEL,
        "messages": [
            {'role':'system', 'content':"You're a Python tutor who explains code simply to beginners."},
            {'role': 'user', 'content': messages}
        ],
        "temperature": TEMPERATURE
    }

async def get_groq_response(messages: str)-> str:
    headers = build_headers()
    payload = build_payload(messages)

    async with httpx.AsyncClient() as client:
        response = await client.post(GROQ_API_URL, headers=headers, json=payload)
        response.raise_for_status()  # Raise an error
        data = response.json()
        return data['choices'][0]['message']['content'].strip()



