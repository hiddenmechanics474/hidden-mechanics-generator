from kokoro import KPipeline
import soundfile as sf
import numpy as np, os

text = "Your rice cooker has no timer. So how does it know the exact second to stop?"
voices = ["am_michael", "am_fenrir", "am_puck"]
os.makedirs("samples", exist_ok=True)
pipe = KPipeline(lang_code="a")
for voice in voices:
    chunks = [audio for _, _, audio in pipe(text, voice=voice, speed=0.95)]
    sf.write(f"samples/{voice}.wav", np.concatenate(chunks), 24000)
    print("done", voice)
