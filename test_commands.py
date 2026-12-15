from commands import handle_command

test_commands = [
    "hello assistant",
    "what time is it",
    "exit assistant",
    "open the browser"
]

for command in test_commands:
    print(f"\nInput: {command}")

    result = handle_command(command)

    print("Continue:", result)
