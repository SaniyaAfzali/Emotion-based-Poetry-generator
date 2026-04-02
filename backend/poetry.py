import cv2
import numpy as np
import speech_recognition as sr
from deepface import DeepFace
import threading
import queue
import subprocess
import time
from gtts import gTTS
import os
from groq import Groq

# Groq API Configuration
GROQ_API_KEY = "your_groq_api_key_here"
client = Groq(api_key=GROQ_API_KEY)

# Emotion mapping
emotion_map = {
    "happy": "A joyous verse filled with laughter and sunshine.",
    "sad": "A melancholic yet beautiful expression of sorrow.",
    "romantic": "A heartfelt love poem wrapped in deep emotions.",
    "angry": "A fierce, passionate expression of rage.",
    "neutral": "A calm and reflective moment in poetic form."
}

# Language mapping
lang_codes = {"English": "en", "Hindi": "hi", "Telugu": "te", "Urdu": "ur"}

# Speech processing queue
speech_queue = queue.Queue()

def gtts_background_worker():
    while True:
        text, language = speech_queue.get()
        if text == "STOP":
            break  # Graceful exit when needed

        lang_code = lang_codes.get(language, "en")
        audio_path = "poetry.mp3"

        try:
            tts = gTTS(text=text, lang=lang_code, slow=False)
            tts.save(audio_path)
            print("🔊 Playing poetry...")
            subprocess.run(["ffplay", "-nodisp", "-autoexit", audio_path], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        except Exception as e:
            print(f"❌ Error playing audio: {e}")
        finally:
            time.sleep(1)
            if os.path.exists(audio_path):
                os.remove(audio_path)

gtts_thread = threading.Thread(target=gtts_background_worker, daemon=True)
gtts_thread.start()

def speak(text, language):
    speech_queue.put((text, language))

# Detect emotion from image
def detect_emotion(frame):
    try:
        result = DeepFace.analyze(frame, actions=["emotion"], enforce_detection=False)
        detected_emotion = result[0]['dominant_emotion'] if result else "neutral"
        return emotion_map.get(detected_emotion, "neutral")
    except:
        return "neutral"

# Generate poetry using Groq API
def generate_poetry(emotion, language):
    emotion_description = emotion_map.get(emotion, "a deeply expressive poem")
    
    prompt = f"""
You are a master poet, creating deep, emotional, and rhyming poetry.
Write **exactly 6 lines** of poetry in {language}.
Emotion: {emotion_description}.

- Ensure natural flow and poetic beauty.
- Use only {language} script with no explanations.

Poetry:
"""
    try:
        chat_completion = client.chat.completions.create(
            messages=[{"role": "user", "content": prompt}],
            model="llama-3.1-8b-instant",
            stream=False,
        )
        response =  chat_completion.choices[0].message.content.strip()
        print(response)
        speak(response,language)
        return response
    except Exception as e:
        print(f"❌ Groq API Error: {e}")
        return "Sorry, I couldn't generate poetry at this moment."

# Recognize speech