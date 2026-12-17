
import itertools
import json
import os
import random
import html
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TEXTURE_FILE = ROOT / "textures.json"

def load_textures():
    if not TEXTURE_FILE.exists():
        raise FileNotFoundError("textures.json is missing.")

    with open(TEXTURE_FILE, "r", encoding="utf-8") as f:
        textures = json.load(f)

    if not textures:
        raise ValueError("textures.json is empty. Add your sprite textures first.")

    for name, meta in textures.items():
        if "YOUR_" in meta.get("id", ""):
            raise ValueError(f"Replace the placeholder Roblox ID for {name}.")

        image_path = ROOT / meta["file"]
        if not image_path.exists():
            raise FileNotFoundError(f"Missing sprite image: {image_path}")

    return textures


def generate_vfx_combos(theme: str, colors: list[str], count: int = 20):
    textures = load_textures()

    # Variation ranges for the Roblox ParticleEmitter.
    lifetimes = [[0.2, 0.4], [0.3, 0.6], [0.5, 0.9]]
    speeds = [[10, 20], [25, 45], [35, 60]]
    sizes = [2.0, 4.5, 7.0]
    emissions = [0.7, 1.0]

    theme = "".join(
        c for c in theme.lower() if c.isalnum() or c == "_"
    ) or "custom_vfx"

    all_combos = list(itertools.product(
        textures.items(),
        colors,
        lifetimes,
        speeds,
        sizes,
        emissions
    ))

    random.shuffle(all_combos)
    selected = all_combos[:min(count, len(all_combos))]

    out_dir = ROOT / "output" / theme
    out_dir.mkdir(parents=True, exist_ok=True)

    cards = []

    for i, ((tex_name, tex_meta), color, life, speed, size, glow) in enumerate(selected):
        preset_name = f"{theme}_{i + 1:03d}"

        preset = {
            "name": preset_name,
            "texture_name": tex_name,
            "texture": tex_meta["id"],
            "texture_file": tex_meta["file"],
            "flipbook_layout": tex_meta["grid"],
            "color": color,
            "lifetime": life,
            "speed": speed,
            "size": size,
            "light_emission": glow,
            "brightness": 3.0 if glow == 1.0 else 1.5,
            "rate": 0,
            "emission_count": 20,
            "spread_angle": [20, 20],
            "rotation": [0, 360],
            "rot_speed": [-180, 180]
        }

        json_path = out_dir / f"{preset_name}.json"

        with open(json_path, "w", encoding="utf-8") as f:
            json.dump(preset, f, indent=2)

        image_path = ROOT / tex_meta["file"]
        relative_image = os.path.relpath(image_path, out_dir).replace("\\", "/")

        cards.append({
            "name": preset_name,
            "image": relative_image,
            "json": f"{preset_name}.json",
            "color": color,
            "speed": speed,
            "life": life,
            "size": size,
            "glow": glow
        })

    # Build a local HTML gallery.
    card_html = ""

    for card in cards:
        card_html += f"""
        <article class="card">
            <img src="{html.escape(card['image'])}" alt="Sprite preview">
            <h2>{html.escape(card['name'])}</h2>
            <p>Color: {html.escape(card['color'])}</p>
            <p>Speed: {card['speed']} | Lifetime: {card['life']}</p>
            <p>Size: {card['size']} | Glow: {card['glow']}</p>
            <a href="{html.escape(card['json'])}" download>Download preset JSON</a>
        </article>
        """

    page = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>{html.escape(theme)} VFX Gallery</title>
<style>
body {{
    background: #10121b;
    color: white;
    font-family: Arial, sans-serif;
    padding: 30px;
}}
.gallery {{
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(230px, 1fr));
    gap: 18px;
}}
.card {{
    background: #202438;
    border: 1px solid #414968;
    border-radius: 12px;
    padding: 16px;
}}
.card img {{
    width: 100%;
    height: 150px;
    object-fit: contain;
    background: #080a10;
    image-rendering: pixelated;
    border-radius: 8px;
}}
.card a {{
    display: inline-block;
    color: #8eeaff;
    margin-top: 10px;
}}
</style>
</head>
<body>
<h1>{html.escape(theme)} VFX Gallery</h1>
<p>{len(cards)} generated presets. These are sprite and settings previews,
not simulated in-game animations.</p>
<div class="gallery">{card_html}</div>
</body>
</html>
"""

    gallery_path = out_dir / "index.html"
    gallery_path.write_text(page, encoding="utf-8")

    return {
        "generated": len(cards),
        "folder": str(out_dir),
        "gallery": str(gallery_path),
        "sample": [card["name"] for card in cards[:3]]
    }
