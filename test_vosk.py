import json
import wave

from vosk import Model, KaldiRecognizer

MODEL_PATH = "models/vosk-model-small-en-us-0.15"
AUDIO_PATH = "test.wav"

print("Loading model...")

model = Model(MODEL_PATH)

print("Opening audio...")

audio = wave.open(AUDIO_PATH, "rb")

recognizer = KaldiRecognizer(
    model,
    audio.getframerate()
)

print("Recognizing speech...")

while True:
    data = audio.readframes(4000)

    if len(data) == 0:
        break

    recognizer.AcceptWaveform(data)

result = json.loads(recognizer.FinalResult())

print("\nRecognized text:", result["text"])

audio.close()
