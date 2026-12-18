# Reel_notes_AI
AI-powered web application that summarizes YouTube videos into simple English or Telugu notes using Flask, Gemini AI, and the YouTube Transcript API.
# ReelNotes AI – YouTube Video Summarizer

ReelNotes AI is an AI-powered web application that converts YouTube video transcripts into simple, easy-to-understand notes using local AI.

## Features
- Summarizes YouTube videos.
- Supports English and Telugu summaries.
- Extracts available YouTube transcripts.
- Generates notes in bullet points.
- Uses Ollama local AI.
- No external AI API key required.

## Technologies Used
- Python
- Flask
- YouTube Transcript API
- Ollama
- Qwen 2.5 (1.5B)
- HTML
- CSS
- JavaScript

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/buildwith-mounika/ReelNotes-AI.git
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Install Ollama and download the model:
   ```bash
   ollama pull qwen2.5:1.5b
   ```

4. Run the application:
   ```bash
   python app.py
   ```

5. Open your browser:
   http://127.0.0.1:5000

## Note
Ollama must be installed and running locally. The current application requires an accessible YouTube transcript to generate summaries.
