import pyttsx3
import tomli
import threading

_tts_engine = None
_tts_lock = threading.Lock()


def load_tts_config():
    try:
        with open("config.toml", "rb") as f:
            config = tomli.load(f)
        return config.get("tts", {})
    except Exception as e:
        print(f"Error loading TTS config: {e}")
        return {}


def _get_engine(tts_config):
    global _tts_engine
    if _tts_engine is None:
        _tts_engine = pyttsx3.init()
        speed = int(tts_config.get("voice_speed", 150))
        volume = float(tts_config.get("voice_volume", 1.0))
        _tts_engine.setProperty("rate", speed)
        _tts_engine.setProperty("volume", volume)
    return _tts_engine


def speak(text):
    if not text or not str(text).strip():
        return

    tts_config = load_tts_config()
    if not tts_config.get("enabled", False):
        return

    engine_type = tts_config.get("engine", "pyttsx3").lower()
    if engine_type != "pyttsx3":
        print(f"TTS Engine '{engine_type}' not supported.")
        return

    try:
        with _tts_lock:
            engine = _get_engine(tts_config)
            engine.say(str(text))
            engine.runAndWait()
    except Exception as e:
        print(f"TTS Error: {e}")


if __name__ == "__main__":
    speak("Hello! pyttsx3 is working correctly.")
