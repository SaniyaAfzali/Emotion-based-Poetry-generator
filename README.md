🎭 Emotion-Based AI Poetry Generator

An intelligent AI-powered system that detects human emotions through multiple input modes and generates meaningful, rhyming poetry in real time — in multiple languages.

---

🌟 Overview

The Emotion-Based AI Poetry Generator is a multimodal AI application that understands human emotions from text, speech, and facial expressions, and transforms them into expressive poetry.

This project integrates Computer Vision, Natural Language Processing, and Generative AI to create a unique human-AI interaction experience.

---

🚀 Key Features

- 🎤 Speech Emotion Recognition
  Detects emotion from voice input

- 📝 Text Emotion Analysis (NLP)
  Identifies emotional tone from user input

- 📷 Facial Emotion Detection
  Real-time emotion recognition using camera input (OpenCV)

- 🌍 Multi-language Poetry Generation
  Supports:
  
  - English
  - Hindi
  - Telugu
  - Urdu

- ✍ AI Poetry Generation (Groq + LLaMA)
  Generates emotionally aligned, rhyming poetry

- 🔊 Text-to-Speech Output
  Converts poetry into speech

---

🧠 Tech Stack

- Language: Python
- Computer Vision: OpenCV
- NLP / AI Models: LLaMA (via Groq API)
- Speech Processing: SpeechRecognition, PyAudio
- Text-to-Speech: gTTS / pyttsx3

---

⚙️ System Workflow

1. User selects input mode:
   
   - Text / Speech / Camera

2. Input is processed and emotion is detected

3. User selects preferred language

4. Emotion + language is sent to LLaMA model via Groq API

5. AI generates poetry

6. Output is:
   
   - Displayed
   - Spoken aloud

---

🖥️ Clone Repository

git clone https://github.com/SaniyaAfzali/Emotion-based-Poetry-generator.git
cd emotion-based-poetry-generator

---

🔑 API Key Setup (Important)

This project uses the Groq API for poetry generation.

👉 Open the file:

Backend/poetry.py

👉 Replace the API key with your own:

GROQ_API_KEY = "your_api_key_here"

⚠️ Important Notes:

- Do NOT share your API key publicly
- If you upload code to GitHub, consider removing or masking the key


---

🧪 Sample Output

Emotion: Happy 😊
Language: English

«In golden hues of rising cheer,
The world feels bright, your heart sincere...»

---

🌱 Future Enhancements

- Web-based interface
- Better emotion accuracy
- More languages
- Real-time deployment

---

📊 Applications

- Mental health support
- AI creativity tools
- Emotion-aware systems
- Interactive AI assistants

---

👩‍💻 Author

Saniya Afzali
