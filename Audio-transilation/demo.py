import os
from dotenv import load_dotenv
import google.generativeai as genai

# Load API key
load_dotenv()
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
genai.configure(api_key=GOOGLE_API_KEY)

# Use Gemini Flash model that supports multimodal input
model = genai.GenerativeModel("gemini-2.5-flash")

# Open audio file
with open("Recording.mp3", "rb") as audio_file:
    response = model.generate_content(
        [
            {
                "mime_type": "audio/mp3",
                "data": audio_file.read()
            }
        ]
    )

print(response.text)
