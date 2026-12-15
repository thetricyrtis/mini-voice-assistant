import sounddevice as sd

DEVICE_ID = 18
SAMPLE_RATE = 16000
DURATION = 5

received_frames = [0]


def audio_callback(indata, frames, time, status):
    if status:
        print("Audio status:", status)

    received_frames[0] += frames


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
print("Received frames:", received_frames[0])
print("Received bytes:", received_frames[0] * 2)
