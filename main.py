import json
import queue
import sys
import tomli
import sounddevice as sd
from vosk import Model, KaldiRecognizer
from commands import handle_command


def load_config():
    try:
        with open("config.toml", "rb") as f:
            return tomli.load(f)
    except FileNotFoundError:
        print("Error: config.toml not found")
        sys.exit(1)
    except Exception as e:
        print(f"Error loading config: {e}")
        sys.exit(1)


def init_vosk(model_path, sample_rate):
    print("Loading Vosk model...")
    model = Model(model_path)
    recognizer = KaldiRecognizer(model, sample_rate)
    print("Vosk model loaded.")
    return recognizer


def record_audio(device_id, sample_rate, channels, dtype, duration, audio_queue):
    def callback(indata, frames, time_info, status):
        if status:
            print(status)
        audio_queue.put(bytes(indata))

    with sd.RawInputStream(
        device=device_id,
        samplerate=sample_rate,
        channels=channels,
        dtype=dtype,
        callback=callback
    ):
        sd.sleep(duration * 1000)


def recognize_speech(recognizer, audio_queue):
    while not audio_queue.empty():
        data = audio_queue.get()
        recognizer.AcceptWaveform(data)
    result = json.loads(recognizer.FinalResult())
    return result.get("text", "")


def run_continuous_mode(config, recognizer):
    audio_cfg = config["audio"]
    vosk_cfg = config["vosk"]
    print("\nMode: Continuous. Say 'exit assistant' to stop.\n")

    running = True
    while running:
        audio_queue = queue.Queue()
        print("Listening...")
        record_audio(
            device_id=audio_cfg["device_id"],
            sample_rate=audio_cfg["sample_rate"],
            channels=audio_cfg["channels"],
            dtype=audio_cfg["dtype"],
            duration=vosk_cfg["recognition_timeout"],
            audio_queue=audio_queue
        )
        print("Processing...")
        text = recognize_speech(recognizer, audio_queue)
        if text:
            print(f"Recognized: {text}")
            should_continue, _ = handle_command(text)
            running = should_continue
        else:
            print("No speech detected.")
        print("-" * 30)

    print("Assistant stopped.")


def run_single_shot_mode(config, recognizer):
    audio_cfg = config["audio"]
    vosk_cfg = config["vosk"]
    max_retries = config["app"].get("max_retries", 3)
    print(f"\nMode: Single-shot. Max retries: {max_retries}\n")

    retry_count = 0
    while retry_count < max_retries:
        audio_queue = queue.Queue()
        print(f"Listening... (attempt {retry_count + 1}/{max_retries})")
        record_audio(
            device_id=audio_cfg["device_id"],
            sample_rate=audio_cfg["sample_rate"],
            channels=audio_cfg["channels"],
            dtype=audio_cfg["dtype"],
            duration=vosk_cfg["recognition_timeout"],
            audio_queue=audio_queue
        )
        print("Processing...")
        text = recognize_speech(recognizer, audio_queue)
        if text:
            print(f"Recognized: {text}")
            _, command_recognized = handle_command(text)
            if command_recognized:
                print("\nCommand executed. Exiting.")
                return
            else:
                retry_count += 1
                print("Command not recognized. Retrying...\n")
        else:
            retry_count += 1
            print("No speech detected. Retrying...\n")

    print("Max retries reached. Exiting.")


def main():
    config = load_config()
    audio_cfg = config["audio"]
    vosk_cfg = config["vosk"]
    app_cfg = config["app"]

    recognizer = init_vosk(vosk_cfg["model_path"], audio_cfg["sample_rate"])
    mode = app_cfg.get("mode", "continuous").lower()

    if mode == "continuous":
        run_continuous_mode(config, recognizer)
    elif mode == "single_shot":
        run_single_shot_mode(config, recognizer)
    else:
        print(f"Error: Unknown mode '{mode}'. Use 'continuous' or 'single_shot'.")
        sys.exit(1)


if __name__ == "__main__":
    main()
