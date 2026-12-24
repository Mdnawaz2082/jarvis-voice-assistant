@echo off
cd /d "%~dp0"
if not exist venv\Scripts\python.exe (
  echo Create the JARVIS virtual environment first.
  pause
  exit /b 1
)
venv\Scripts\python.exe download_voice_model.py
pause
