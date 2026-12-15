
import json
import queue
import time
import sounddevice as sd

from commands import handle_command
from vosk import Model, KaldiRecognizer

MODEL_PATH = "models/vosk-model-small-en-us-0.15"

DEVICE_ID = 18
SAMPLE_RATE = 16000
DURATION = 5

audio_queue = queue.Queue()

def audio_callback(indata, frames, time_info, status):
    if status:
        print("Audio status:", status)

    audio_queue.put(bytes(indata))


print("Loading model...")
model = Model(MODEL_PATH)
recognizer = KaldiRecognizer(model, SAMPLE_RATE)

last_partial = ""

def process_audio(data):
    global last_partial

    if recognizer.AcceptWaveform(data):
        result = json.loads(recognizer.Result())

        if result["text"]:
            print("\nRecognized:", result["text"])

            should_continue = handle_command(result["text"])

            last_partial = ""

            return should_continue

    else:
        partial = json.loads(recognizer.PartialResult())
        text = partial["partial"]

        if text and text != last_partial:
            print("\rListening:", text, end="", flush=True)
            last_partial = text

    return True


print("\nSpeak now...")

should_continue = True

with sd.RawInputStream(
    device=DEVICE_ID,
    samplerate=SAMPLE_RATE,
    channels=1,
    dtype="int16",
    callback=audio_callback
):
    end_time = time.monotonic() + DURATION

    while time.monotonic() < end_time and should_continue:
        try:
            data = audio_queue.get(timeout=0.1)
            should_continue = process_audio(data)

        except queue.Empty:
            continue

print("\nRecording finished!")

while not audio_queue.empty() and should_continue:
    should_continue = process_audio(audio_queue.get())

if should_continue:
    final_result = json.loads(recognizer.FinalResult())

    if final_result["text"]:
        print("Final:", final_result["text"])
        handle_command(final_result["text"])
