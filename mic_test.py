"""Shows your microphones and records 5 seconds to check what JARVIS hears."""
import json, os
from pathlib import Path
import sounddevice as sd
from dotenv import load_dotenv
from vosk import Model, KaldiRecognizer

load_dotenv()
print(sd.query_devices())
device = os.getenv("MIC_DEVICE", "").strip()
device = int(device) if device.isdigit() else None
model = Path(__file__).parent / "data" / os.getenv("VOSK_MODEL", "vosk-model-small-en-us-0.15")
input("Press Enter, then say: hey jarvis what time is it")
audio = sd.rec(5 * 16000, samplerate=16000, channels=1, dtype="int16", device=device)
sd.wait()
print("Loudest level:", int(abs(audio.astype(int)).max()), "(under 300 means the mic is silent)")
rec = KaldiRecognizer(Model(str(model)), 16000)
rec.AcceptWaveform(audio.tobytes())
print("Heard:", json.loads(rec.FinalResult())["text"])
