import speech_recognition as sr
import io
from gtts import gTTS
import tempfile
import os

def transcribe_audio(audio_bytes, language='en'):
    """
    Transcribes audio. 
    language: 'en' for English, 'hi' for Hindi.
    """
    if not audio_bytes:
        return None

    r = sr.Recognizer()
    
    # Write audio bytes to a temporary file
    with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp_file:
        tmp_file.write(audio_bytes)
        tmp_path = tmp_file.name

    text = None
    try:
        with sr.AudioFile(tmp_path) as source:
            # 1. AMBIENT NOISE ADJUSTMENT (Restored & Balanced)
            # 0.2 seconds is short enough to not cut off words, 
            # but long enough to filter fan/static noise.
            r.adjust_for_ambient_noise(source, duration=0.2)
            
            # 2. Record the audio
            audio_data = r.record(source)
            
            # 3. Determine language code
            lang_code = "en-IN" if language == 'en' else "hi-IN"
            print(f"Debug: Transcribing in {lang_code}...") 
            
            # 4. Send to Google
            text = r.recognize_google(audio_data, language=lang_code)
            
    except sr.UnknownValueError:
        print("Debug: Speech was unintelligible")
        text = None
    except sr.RequestError as e:
        print(f"Debug: API connection failed: {e}")
        text = None
    except Exception as e:
        print(f"Debug: General Error: {e}")
        text = None
    finally:
        # Cleanup temp file
        if os.path.exists(tmp_path):
            os.unlink(tmp_path)
    
    return text

# --- THIS WAS MISSING IN YOUR FILE ---
def text_to_speech(text, lang='en'):
    """
    Converts text to audio bytes using Google Text-to-Speech (gTTS).
    """
    try:
        # Generate MP3 data
        tts = gTTS(text=text, lang=lang, slow=False)
        
        # Save to memory buffer instead of disk
        fp = io.BytesIO()
        tts.write_to_fp(fp)
        fp.seek(0)
        return fp
    except Exception as e:
        print(f"TTS Error: {e}")
        return None