# 🎬 Video Sentiment Classifier

A Python-based AI application that analyzes the sentiment of a video by:

1. Extracting audio from the video
2. Converting speech to text using OpenAI Whisper
3. Performing sentiment analysis using HuggingFace Transformers

## 🚀 Features

- Manual video file selection
- Automatic audio extraction
- Speech-to-text transcription
- Sentiment classification (Positive / Negative)
- Confidence score output

## 🧠 Tech Stack

- Python
- MoviePy (audio extraction)
- OpenAI Whisper (speech recognition)
- HuggingFace Transformers (sentiment analysis)
- PyTorch

## 📦 Installation

```bash
git clone <your-repo-url>
cd video-sentiment-classifier
python -m venv venv
venv\Scripts\activate  # Windows
pip install -r requirements.txt
