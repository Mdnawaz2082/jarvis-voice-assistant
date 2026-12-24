@echo off
cd /d "%~dp0"
if not exist venv\Scripts\python.exe (
  py -3.12 -m venv venv
  call venv\Scripts\activate
  python -m pip install --upgrade pip
  pip install -r requirements.txt
) else (
  call venv\Scripts\activate
)
if not exist .env copy .env.example .env
pip install -q -r requirements.txt
python download_voice_model.py
python main.py
pause
