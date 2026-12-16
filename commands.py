from datetime import datetime
import subprocess
import tomli
from tts import speak

def load_commands_config():
    """Loads command definitions from config.toml."""
    try:
        with open("config.toml", "rb") as f:
            config = tomli.load(f)
        return config.get("commands", [])
    except Exception as e:
        print(f"Error loading commands config: {e}")
        return []

def send_notification(title, message):
    """Sends desktop notification via notify-send."""
    try:
        subprocess.run(
            ["notify-send", title, message],
            check=False
        )
    except Exception:
        pass  # Fail silently if notifications aren't available

def execute_action(action_name, command_config=None):
    """Executes specific actions based on action name."""
    if action_name == "get_time":
        return datetime.now().strftime("%H:%M")
    
    elif action_name == "run_command":
        cmd = command_config.get("command_to_run", "")
        if cmd:
            try:
                subprocess.Popen(cmd, shell=True)
            except Exception as e:
                print(f"Failed to run command: {cmd}. Error: {e}")
        return None
    
    elif action_name == "exit":
        return None
    
    return None

def handle_command(text):
    """
    Processes recognized speech against configured commands.
    Returns: (should_continue_running, was_command_recognized)
    """
    commands = load_commands_config()
    command_lower = text.lower().strip()
    
    for cmd_config in commands:
        keywords = cmd_config.get("keywords", [])
        matched = False
        
        for keyword in keywords:
            if keyword in command_lower:
                matched = True
                break
        
        if matched:
            action = cmd_config.get("action", "none")
            response = ""
            
            # Handle dynamic responses (like time)
            if action == "get_time":
                time_value = execute_action(action, cmd_config)
                template = cmd_config.get("response_template", "Time is unknown")
                response = template.format(time=time_value)
            
            # Handle exit command specially
            elif action == "exit":
                response = cmd_config.get("response", "Goodbye!")
                speak(response)
                send_notification("Mini Assistant", response)
                print(response)
                return False, True  # Stop app, Command recognized
            
            # Handle other actions (run_command, none)
            else:
                response = cmd_config.get("response", "")
                if action != "none":
                    execute_action(action, cmd_config)
            
            # Speak and Notify for successful matches
            if response:
                speak(response)
                print(response)
                send_notification("Mini Assistant", response)
                
            return True, True  # Continue running, Command recognized

    # No command matched
    print(f"Unknown command: {command_lower}")
    send_notification("Mini Assistant", "Command not recognized.")
    return True, False  # Continue running, Command NOT recognized
