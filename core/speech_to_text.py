import speech_recognition as sr
from config.settings import LANGUAGE

def ouvir():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("🎤 Ouvindo...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

    try:
        texto = recognizer.recognize_google(audio, language=LANGUAGE)
        print(f"🗣️ Você disse: {texto}")
        return texto.lower()
    except sr.UnknownValueError:
        return ""
    except Exception as e:
        print(f"Erro STT: {e}")
        return ""