# Mini Voice Assistant

Lightweight offline voice assistant for low-resource Linux systems.

## Features

- Offline speech recognition (Vosk)
- Text-to-speech (pyttsx3)
- Config-driven commands via `config.toml`
- Continuous and single-shot listening modes
- Desktop notifications

## Setup

# Ubuntu / Debian

```bash
pip install vosk sounddevice tomli pyttsx3
sudo apt install espeak-ng
```
# Arch Linux 

```bash
pip install vosk sounddevice tomli pyttsx3
sudo pacman -S espeak-ng
```
# Fedora

```bash
pip install vosk sounddevice tomli pyttsx3
sudo dnf install espeak-ng
```
## Vosk Model Setup

Download a speech recognition model from [alphacephei.com/vosk/models](https://alphacephei.com/vosk/models) and extract it into the `models/` directory.

### Recommended Models

| Model | Size | Use Case |
|-------|------|----------|
| `vosk-model-small-en-us-0.15` | ~40MB | Fast, low-resource |

### Example

```bash
mkdir -p models
cd models
wget https://alphacephei.com/vosk/models/vosk-model-small-en-us-0.15.zip
unzip vosk-model-small-en-us-0.15.zip
rm vosk-model-small-en-us-0.15.zip
```

## Usage

```bash
python main.py
```

## Configuration

Edit config.toml to customize:

- Audio device and sample rate
- Vosk model path
- TTS engine settings
- Commands, responses, and actions

## Available Actions

| Actions      | Description           |
| ------------ | --------------------- |
| none         | Respond only          | 
| get_time     | Speak current time    |
| run_command  | Execute shell command |
| exit         | Stop assistant        | 

## Modes 

- continuous: Listens until "exit assistant" is said
- single_shot: Stops after one recognized command or max retries
