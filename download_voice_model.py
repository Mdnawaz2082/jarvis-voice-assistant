from pathlib import Path
from urllib.request import urlretrieve
from zipfile import ZipFile
import shutil

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
import os
from dotenv import load_dotenv
load_dotenv(ROOT / ".env")
from openwakeword.utils import download_models
download_models(["hey_jarvis"])
MODEL_NAME = os.getenv("VOSK_MODEL", "vosk-model-small-en-us-0.15")
URL = f"https://alphacephei.com/vosk/models/{MODEL_NAME}.zip"
ZIP_PATH = DATA / f"{MODEL_NAME}.zip"
TARGET = DATA / MODEL_NAME

DATA.mkdir(exist_ok=True)
if TARGET.exists():
    print(f"Voice model already exists: {TARGET}")
    raise SystemExit(0)
print("Downloading the English offline speech model (approximately 40 MB)...")
urlretrieve(URL, ZIP_PATH)
print("Extracting model...")
with ZipFile(ZIP_PATH) as archive:
    archive.extractall(DATA)
ZIP_PATH.unlink(missing_ok=True)
if not TARGET.exists():
    raise RuntimeError("Model extraction did not produce the expected folder.")
print("Voice model installed successfully.")
