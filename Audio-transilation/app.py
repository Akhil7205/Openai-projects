from flask import Flask, render_template, request
import os
from dotenv import load_dotenv
import google.generativeai as genai

# Load API key from .env
load_dotenv()
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

# Configure Gemini
genai.configure(api_key=GOOGLE_API_KEY)

app = Flask(__name__)

# Route
@app.route("/", methods=["GET", "POST"])
def index():
    transcript = None
    translated = None
    target_lang = None

    if request.method == "POST":
        audio_file = request.files["audio"]
        target_lang = request.form.get("language", "en")

        if audio_file:
            # Save uploaded file temporarily
            filepath = os.path.join("uploads", audio_file.filename)
            audio_file.save(filepath)

            # Load Gemini model
            model = genai.GenerativeModel("gemini-1.5-flash")

            # 1️⃣ Transcribe Audio
            with open(filepath, "rb") as f:
                response = model.generate_content(
                    [ {"mime_type": "audio/wav", "data": f.read()} ],
                    request_options={"timeout": 300}
                )
            transcript = response.text

            # 2️⃣ Translate Transcript
            if transcript:
                translation_prompt = f"Translate the following text into {target_lang}: {transcript}"
                translation_response = model.generate_content(translation_prompt)
                translated = translation_response.text

            # Remove file after processing
            os.remove(filepath)

    return render_template("index.html",
                           transcript=transcript,
                           translated=translated,
                           target_lang=target_lang)

if __name__ == "__main__":
    app.run(debug=True)
