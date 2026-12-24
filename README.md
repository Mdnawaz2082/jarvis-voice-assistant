# J.A.R.V.I.S. — Voice Assistant for Windows

A desktop voice assistant built with Python. Say **“Hey Jarvis”**, then speak your command.

## Features
- Hands-free wake word, detected on your PC (openWakeWord)
- Speech-to-text with Groq Whisper, with Vosk as the offline fallback
- AI chat through Groq
- Spoken replies (press Esc to stop)
- Timers, reminders, notes and a to-do list
- Weather, system status, calculator, daily briefing
- Opens websites and apps, controls volume and music, takes screenshots, locks the PC
- Reads and summarizes documents
- Dark desktop interface built with PySide6

## Requirements
Windows, Python 3.12, a microphone, internet, and a [Groq API key](https://console.groq.com/keys).

## Setup
1. Clone or download this repository.
2. Run `run_jarvis.bat`. It installs the packages, downloads the voice models and creates `.env`.
3. Close JARVIS, add your Groq API key to `.env`, set `USER_NAME` and `WEATHER_CITY`, then run it again.

## Example commands
| Say “Hey Jarvis”, then | Result |
|---|---|
| open YouTube | Opens the website |
| weather in Pune | Current weather |
| set a timer for 5 minutes | Timer |
| remind me to call mom in 2 hours | Reminder |
| calculate 25 times 4 | Answer |
| help | Full command list |

## Settings (`.env`)
| Setting | Purpose |
|---|---|
| `WAKE_THRESHOLD` | Wake word sensitivity (default 0.5, lower is more sensitive) |
| `MIC_DEVICE` | Microphone number shown by `mic_test.bat` |
| `CLOUD_STT=0` | Keep command audio on your PC (less accurate) |

## Privacy
Command audio and AI questions are sent to Groq. Notes are stored unencrypted in `data/memory.json`, and recognized speech is logged in `logs/voice.log`.

## Troubleshooting
Run `mic_test.bat` and check `logs/voice.log`.

## Limitations
Windows only. Reminders fire only while the app is open. Gmail, Outlook and WhatsApp open in the browser only.


Mahammednawaj Mulla 
LinkedIn : https://www.linkedin.com/in/mahammednawaj-mulla/
Profile : https://nawazprofile.ifree.page/
