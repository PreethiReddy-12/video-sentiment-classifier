import os
import tkinter as tk
from tkinter import filedialog
from moviepy import VideoFileClip
import whisper
from transformers import pipeline


def select_video():
    root = tk.Tk()
    root.withdraw()
    file_path = filedialog.askopenfilename(
        title="Select a Video File",
        filetypes=[("Video Files", "*.mp4 *.mov *.avi")]
    )
    return file_path


def extract_audio(video_path, output_audio_path):
    video = VideoFileClip(video_path)
    audio = video.audio
    audio.write_audiofile(output_audio_path)
    audio.close()
    video.close()


def transcribe_audio(audio_path):
    model = whisper.load_model("base")
    result = model.transcribe(audio_path)
    return result["text"]


def analyze_sentiment(text):
    sentiment_pipeline = pipeline("sentiment-analysis")
    result = sentiment_pipeline(text)
    return result


if __name__ == "__main__":
    print("🎬 Video Sentiment Classifier")

    video_path = select_video()

    if not video_path:
        print("❌ No file selected.")
        exit()

    print(f"📂 Selected file: {video_path}")

    extract_audio(video_path, "temp_audio.wav")
    text = transcribe_audio("temp_audio.wav")
    sentiment = analyze_sentiment(text)

    print("\n📝 Transcribed Text:\n")
    print(text)

    print("\n📊 Sentiment Result:")
    print(sentiment[0]["label"])
    print(f"Confidence: {round(sentiment[0]['score'] * 100, 2)}%")
