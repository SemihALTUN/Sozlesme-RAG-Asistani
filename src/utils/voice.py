import speech_recognition as sr
from gtts import gTTS
import os

def record_audio():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Dinliyorum...")
        try:
            r.adjust_for_ambient_noise(source, duration=1)
            audio = r.listen(source, timeout=5)
            text = r.recognize_google(audio, language="tr-TR")
            return text
        except sr.UnknownValueError:
            return None
        except sr.RequestError:
            return "Hata: Google Servisine ulaşılamadı."
        except Exception:
            return None

def text_to_speech(text):
    try:
        tts = gTTS(text=text, lang='tr')
        file_path = "response.mp3"
        if os.path.exists(file_path):
            os.remove(file_path)
        tts.save(file_path)
        return file_path
    except Exception as e:
        print(f"Ses hatası: {e}")
        return None