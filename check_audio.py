import sounddevice as sd

for device_id in [2, 18, 19, 24]:
    device = sd.query_devices(device_id)

    print(f"\nDevice: {device_id} - {device['name']}")

    try:
        sd.check_input_settings(
            device=device_id,
            channels=1,
            samplerate=16000,
            dtype="int16"
        )
        print("16000 Hz: Supported")
    except Exception as error:
        print("16000 Hz: Not supported")
        print(error)
