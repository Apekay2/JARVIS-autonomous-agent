"""Voice interface with optional real TTS/STT.

If the optional dependencies ``gtts`` and ``SpeechRecognition`` are
available and a microphone/audio device can be accessed, ``speak`` will
play the generated audio via ``pydub`` and ``listen`` will capture speech
from the default microphone.

When any of the heavy dependencies are missing (or an error occurs), the
functions gracefully fall back to simple ``print``/static‑string behavior
so that the rest of the system and tests continue to work.
"""

from pathlib import Path

# Optional imports – wrapped in try/except to avoid hard requirements.
try:
    from gtts import gTTS
    from pydub import AudioSegment
    from pydub.playback import play
    _HAS_TTS = True
except Exception:  # pragma: no cover
    _HAS_TTS = False

try:
    import speech_recognition as sr
    _HAS_STT = True
except Exception:  # pragma: no cover
    _HAS_STT = False

def speak(text: str) -> None:
    """Speak *text* using gTTS if available, otherwise print.

    The audio is saved to a temporary ``.mp3`` file in the project root
    and played back with ``pydub``. The file is deleted after playback.
    """
    if _HAS_TTS:
        try:
            tts = gTTS(text=text, lang="en")
            tmp_path = Path("tts_output.mp3")
            tts.save(tmp_path)
            audio = AudioSegment.from_file(tmp_path)
            play(audio)
            tmp_path.unlink(missing_ok=True)
        except Exception as exc:
            # Fallback to printing on any runtime error.
            print(f"[Voice TTS fallback] {text}  (error: {exc})")
    else:
        print(f"[Voice] {text}")

def listen() -> str:
    """Capture speech from the microphone using SpeechRecognition.

    Returns the recognized text or a placeholder string on failure.
    """
    if _HAS_STT:
        try:
            recognizer = sr.Recognizer()
            with sr.Microphone() as source:
                print("[Voice] Listening…")
                audio = recognizer.listen(source, timeout=5)
            return recognizer.recognize_google(audio)
        except Exception as exc:
            print(f"[Voice STT fallback] error: {exc}")
    return "dummy user input"

