from kokoro_onnx import Kokoro
import soundfile as sf
import os

text = "Your rice cooker has no timer. So how does it know the exact second to stop?"
voices = ["am_michael", "am_fenrir", "am_puck"]
os.makedirs("samples", exist_ok=True)
kokoro = Kokoro("kokoro-v1.0.onnx", "voices-v1.0.bin")
for voice in voices:
    samples, sample_rate = kokoro.create(text, voice=voice, speed=0.95, lang="en-us")
    sf.write(f"samples/{voice}.wav", samples, sample_rate)
    print("done", voice)
