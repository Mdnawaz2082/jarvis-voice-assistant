@echo off
cd /d "%~dp0"
if not exist venv\Scripts\python.exe (
  echo Create the JARVIS virtual environment first using run_jarvis.bat or the README instructions.
  pause
  exit /b 1
)
venv\Scripts\python.exe -m pip install vosk sounddevice pyttsx3
if errorlevel 1 pause & exit /b 1
echo Voice packages installed.
pause
