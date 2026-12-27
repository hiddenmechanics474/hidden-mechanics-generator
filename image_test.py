import requests, os
from urllib.parse import quote

prompts = {
    "dark": "photorealistic cutaway cross-section of an electric rice cooker, side view, inner pot with rice and boiling water, heating plate glowing orange below, thermostat magnet and spring mechanism visible at the bottom, dark background, dramatic rim lighting, ultra detailed, vertical composition",
    "bright": "photorealistic cutaway cross-section of an electric rice cooker, side view, inner pot with rice and boiling water, heating plate below, thermostat magnet and spring mechanism visible at the bottom, clean bright studio lighting, white background, ultra detailed, vertical composition",
    "macro": "extreme close-up photorealistic macro shot inside an electric rice cooker base, thermostat magnet holding a spring-loaded switch, heating plate above, metal textures, shallow depth of field, cinematic lighting, ultra detailed, vertical composition",
}
os.makedirs("images", exist_ok=True)
for name, prompt in prompts.items():
    url = f"https://image.pollinations.ai/prompt/{quote(prompt)}?width=1080&height=1920&model=flux&nologo=true"
    r = requests.get(url, timeout=180)
    open(f"images/{name}.jpg", "wb").write(r.content)
    print("done", name, len(r.content))
