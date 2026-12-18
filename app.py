
from flask import Flask, render_template, request, jsonify
from youtube_transcript_api import YouTubeTranscriptApi
import ollama
import re

app = Flask(__name__)


# Extract YouTube Video ID
def get_video_id(url):
    match = re.search(
        r"(?:v=|shorts/|youtu\.be/)([0-9A-Za-z_-]{11})",
        url
    )
    return match.group(1) if match else None


# Home Page
@app.route("/")
def home():
    return render_template("index.html")


# Summarize YouTube Video
@app.route("/summarize", methods=["POST"])
def summarize():

    data = request.get_json(silent=True) or {}

    url = data.get("url", "").strip()
    language = data.get("language", "english")

    video_id = get_video_id(url)

    if not video_id:
        return jsonify({"summary": "Invalid YouTube URL"}), 400

    try:
        # Get available transcripts
        transcript_list = YouTubeTranscriptApi().list(video_id)

        # Find any available transcript
        available_transcripts = list(transcript_list)

        if not available_transcripts:
            return jsonify({
                "summary": "No transcript available for this video."
            }), 400

        # Select first available transcript
        transcript = available_transcripts[0]

        # Fetch transcript
        fetched_transcript = transcript.fetch()

        # Convert transcript to text
        text = " ".join(item.text for item in fetched_transcript)

        if not text.strip():
            return jsonify({
                "summary": "Transcript is empty."
            }), 400

        # Keep input manageable for local model
        text = text[:12000]

        # Select language prompt
        if language == "telugu":
            prompt = f"""
ఈ YouTube వీడియో ట్రాన్స్‌క్రిప్ట్‌ను
సులభమైన తెలుగులో వివరించు.

నియమాలు:
- బుల్లెట్ పాయింట్లలో రాయాలి.
- ముఖ్యమైన విషయాలు మాత్రమే చెప్పాలి.
- చిన్న headings ఇవ్వాలి.
- సులభంగా అర్థమయ్యే తెలుగులో రాయాలి.

Transcript:
{text}
"""
        else:
            prompt = f"""
Summarize this YouTube transcript in simple English.

Rules:
- Use bullet points.
- Include only important information.
- Add short headings.
- Use simple English.

Transcript:
{text}
"""

        # Generate summary using Ollama
        response = ollama.chat(
            model="qwen2.5:1.5b",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        summary = response["message"]["content"]

        return jsonify({"summary": summary})

    except Exception as e:
        return jsonify({
            "summary": f"Error: {str(e)}"
        }), 500


if __name__ == "__main__":
    app.run(debug=True)

