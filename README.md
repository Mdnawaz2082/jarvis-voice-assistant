# JARVIS — Windows Desktop AI Assistant

This project extends the supplied PySide6 + Groq JARVIS application. It provides a desktop chat dashboard, local command routing, live weather, system monitoring, document reading, and an optional offline voice interface.

## Voice commands (offline recognition)

The voice interface uses Vosk for local speech recognition, sounddevice for microphone input, and Windows SAPI through pyttsx3 for spoken replies. Microphone audio is processed locally by the voice module; it is not uploaded to Groq. Only the recognized text is sent to Groq when a command is not handled locally.

1. Install the base project using the instructions below.
2. Run `install_voice.bat` to install voice packages.
3. Run `download_voice_model.bat` to download the Vosk small English model (approximately 40 MB; internet required once).
4. Start JARVIS and click **START VOICE**.
5. Say **“Hey JARVIS”**, wait for the listening prompt, then say a command. You can also say “Hey JARVIS, open YouTube” in one phrase.
6. JARVIS speaks its response. The microphone listener pauses during speech to reduce feedback.

The wake phrase is recognized locally by the Vosk English model and is not a dedicated neural wake-word detector. Recognition quality depends on microphone quality, noise, and accent. The model is English-only in this package.

## Install

Use Python 3.12 on Windows. Extract the project, open Command Prompt in the folder, then run:

```powershell
py -3.12 -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
```

Edit `.env` locally and add your Groq API key. Never share or commit `.env`.

Then run:

```powershell
python main.py
```

Or double-click `run_jarvis.bat`.

## Current commands

- `open youtube`, `open gmail`, `open outlook`, `open chrome`
- `open linkedin`, `open naukri`, `open whatsapp`, `open youtube music`
- `search youtube for Python beginner course`
- `search google for latest cloud computing courses`
- `weather today`, `weather in Pune` (or set `WEATHER_CITY`)
- `system status`
- `read file C:\Users\you\Documents\sample.pdf`
- `summarize file C:\Users\you\Documents\resume.docx`
- `open downloads`, `open documents`, `open desktop`
- `open settings`

## Scope and honest integration status

This is a working desktop assistant core with voice command input and spoken output. It is **not yet a fully integrated account agent**. Opening Gmail, Outlook, WhatsApp, LinkedIn, Naukri, or YouTube opens their websites; it does not grant inbox, message, notification, or account-level access.

The following require separate supported integrations and user authorization and are not implemented in this package: Gmail API OAuth inbox/send, Microsoft Graph mail, WhatsApp Desktop notification access and message workflows, LinkedIn/Naukri account workflows, YouTube account/history/subscription APIs, Chrome tab/form automation, OCR for scanned PDFs, reminders, and secure credential storage. Sending messages, deleting files, and submitting applications must require explicit confirmation in any future implementation.

Weather uses Open-Meteo. If no city is supplied, configure `WEATHER_CITY` in `.env`.

## Safety and privacy

- Never place API keys, passwords, browser cookies, or OAuth tokens in source code.
- Voice recognition is local; Groq receives recognized text only for AI answers.
- JARVIS does not automatically delete files or submit/send anything.
- Stop voice listening with the **STOP VOICE** button when you do not want the microphone active.

## New features
Timers, reminders, notes, to-do list, calculator, daily briefing, volume/media control, screenshots, app launching, lock computer, "Speak replies" switch, Esc to stop speech. Say or type `help` for the command list.
Reminders only fire while JARVIS is open; overdue ones show at the next start. Notes are stored unencrypted in `data/memory.json`.
Already installed before? Run `venv\Scripts\python -m pip install -r requirements.txt` once.

## Hands-free
The mic starts automatically (no START VOICE click). Say "Hey JARVIS" once; after each reply you have about 10 seconds to give the next command without it. `run_jarvis.bat` downloads the voice model on first run.

## Speech recognition
The wake word is detected on your PC. The command audio (the sentence with the wake word, and follow-ups) is sent to Groq Whisper for accurate text. Set `CLOUD_STT=0` in `.env` to keep audio on your PC.
