from datetime import datetime
import subprocess


def send_notification(title, message):
    subprocess.run(
        ["notify-send", title, message],
        check=False
    )


def handle_command(text):
    command = text.lower().strip()

    if "hello assistant" in command:
        print("Hello! How can I help you?")
        send_notification(
            "Mini Assistant",
            "Hello! How can I help you?"
        )

    elif "what time is it" in command:
        current_time = datetime.now().strftime("%H:%M")

        print(f"The time is {current_time}")

        send_notification(
            "Mini Assistant",
            f"The time is {current_time}"
        )

    elif "exit assistant" in command:
        print("Goodbye!")

        send_notification(
            "Mini Assistant",
            "Assistant stopped."
        )

        return False

    else:
        print("Unknown command:", command)
        send_notification(
            "Mini Assistant",
            "Command not recognized."
        )

    return True
