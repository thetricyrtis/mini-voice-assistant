import json
import queue
import sounddevice as sd

from vosk import Model, KaldiRecognizer

MODEL_PATH = "models/vosk-model-small-en-us-0.15"

DEVICE_ID = 18
SAMPLE_RATE = 16000
DURATION = 5

audio_queue = queue.Queue()

def audio_callback(indata, frames, time, status):
    if status:
        print(status)

    audio_queue.put(bytes(indata))


print("Loading model...")
model = Model(MODEL_PATH)

recognizer = KaldiRecognizer(model, SAMPLE_RATE)

print("Speak now...")

with sd.RawInputStream(
    device=DEVICE_ID,
    samplerate=SAMPLE_RATE,
    channels=1,
    dtype="int16",
    callback=audio_callback
):
    sd.sleep(DURATION * 1000)

print("Recording finished!")
print("Recognizing...")

while not audio_queue.empty():
    data = audio_queue.get()

    recognizer.AcceptWaveform(data)

result = json.loads(recognizer.FinalResult())

print("\nRecognized text:", result["text"])
