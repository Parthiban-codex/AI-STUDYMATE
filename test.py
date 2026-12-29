import os

from dotenv import load_dotenv
from google import genai

# Read the API key from the .env file
load_dotenv()

if not os.getenv("GEMINI_API_KEY"):
    raise SystemExit("GEMINI_API_KEY not found. Check your .env file.")

client = genai.Client()

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Say hello in Tanglish in one line!",
)

print("AI Reply:", response.text)
