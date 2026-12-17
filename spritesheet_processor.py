
import json
from pathlib import Path
from PIL import Image
import html
import argparse

ROOT = Path(__file__).resolve().parent
OUTPUT_ROOT = ROOT / "output" / "sprite_sheets"


def build_dashboard():
    OUTPUT_ROOT.mkdir(parents=True, exist_ok=True)

    galleries = []

    for folder in sorted(OUTPUT_ROOT.iterdir()):
        if not folder.is_dir():
            continue

        metadata_path = folder / "metadata.json"
        gallery_path = folder / "index.html"

        if not metadata_path.exists() or not gallery_path.exists():
            continue

        with open(metadata_path, "r", encoding="utf-8") as f:
            metadata = json.load(f)

        galleries.append({
            "name": folder.name,
            "frames": metadata["total_frames"],
            "dimensions": (
                f'{metadata["original_width"]} × '
                f'{metadata["original_height"]}'
            ),
            "url": f"{folder.name}/index.html"
        })

    cards = ""

    for item in galleries:
        cards += f"""
        <article>
            <h2>{html.escape(item["name"])}</h2>
            <p>{item["dimensions"]} pixels</p>
            <p>{item["frames"]} extracted frames</p>
            <a href="{html.escape(item["url"])}">Open animation →</a>
        </article>
        """

    page = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>VFX Sprite Dashboard</title>
<style>
body {{
    background: #10121b;
    color: white;
    font-family: Arial;
    padding: 30px;
}}
.gallery {{
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(220px, 1fr));
    gap: 18px;
}}
article {{
    background: #202438;
    padding: 20px;
    border-radius: 12px;
}}
a {{ color: #8eeaff; }}
</style>
</head>
<body>
<h1>VFX Sprite Dashboard</h1>
<p>{len(galleries)} spritesheets processed</p>
<div class="gallery">{cards}</div>
</body>
</html>
"""

    (OUTPUT_ROOT / "index.html").write_text(
        page, encoding="utf-8"
    )

    return OUTPUT_ROOT / "index.html"


def process_spritesheet(
    image_path: str,
    rows: int,
    columns: int,
    name: str = "spritesheet"
):
    """
    Split a spritesheet into equal-sized PNG frames
    and generate an HTML gallery with an animation preview.
    """

    source = Path(image_path)

    # Allow paths relative to the project directory.
    if not source.is_absolute():
        source = ROOT / source

    if not source.exists():
        raise FileNotFoundError(f"Image not found: {source}")

    if rows < 1 or columns < 1:
        raise ValueError("Rows and columns must be at least 1.")

    # Open as RGBA to preserve transparency.
    image = Image.open(source).convert("RGBA")

    width, height = image.size
    # Calculate frame dimensions using integer division.
    frame_width = width // columns
    frame_height = height // rows

    # Calculate leftover pixels.
    remainder_x = width - (frame_width * columns)
    remainder_y = height - (frame_height * rows)

    if frame_width == 0 or frame_height == 0:
        raise ValueError("Grid is too large for this image.")

    print(f"Frame dimensions: {frame_width}x{frame_height}")

    if remainder_x or remainder_y:
        print(
            f"Note: Ignoring {remainder_x}px on the right "
            f"and {remainder_y}px at the bottom."
        )
    total_frames = rows * columns

    # Create output folders.
    safe_name = "".join(
        c for c in name.lower()
        if c.isalnum() or c in "_-"
    ) or "spritesheet"

    output_dir = OUTPUT_ROOT / safe_name
    frames_dir = output_dir / "frames"

    frames_dir.mkdir(parents=True, exist_ok=True)

    frames = []

    # Crop each cell, from left to right and top to bottom.
    frame_number = 0

    for row in range(rows):
        for column in range(columns):
            frame_number += 1

            left = column * frame_width
            top = row * frame_height

            right = left + frame_width
            bottom = top + frame_height

            frame = image.crop((left, top, right, bottom))

            filename = f"frame_{frame_number:03d}.png"
            frame.save(frames_dir / filename)

            frames.append({
                "number": frame_number,
                "filename": filename,
                "row": row + 1,
                "column": column + 1
            })

    # Save processing information.
    metadata = {
        "source": str(source),
        "original_width": width,
        "original_height": height,
        "rows": rows,
        "columns": columns,
        "total_frames": total_frames,
        "frame_width": frame_width,
        "frame_height": frame_height,
        "frames": frames,
        "discarded_pixels": {
            "right": remainder_x,
            "bottom": remainder_y
        },
    }

    with open(output_dir / "metadata.json", "w", encoding="utf-8") as f:
        json.dump(metadata, f, indent=2)

    # Build individual frame cards.
    cards = ""

    for frame in frames:
        filename = html.escape(frame["filename"])

        cards += f"""
        <article class="card">
            <div class="preview">
                <img src="frames/{filename}" alt="Frame {frame['number']}">
            </div>
            <h3>Frame {frame['number']:03d}</h3>
            <p>Row {frame['row']} · Column {frame['column']}</p>
            <a href="frames/{filename}" download>Download PNG</a>
        </article>
        """

    # Browser-based animation preview.
    frame_urls = json.dumps([
        f"frames/{frame['filename']}" for frame in frames
    ])

    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{html.escape(safe_name)} - Sprite Processor</title>

<style>
* {{ box-sizing: border-box; }}

body {{
    margin: 0;
    padding: 30px;
    background: #10121b;
    color: white;
    font-family: Arial, sans-serif;
}}

h1 {{ margin-bottom: 5px; }}

.info {{
    color: #aab2cc;
    margin-bottom: 25px;
}}

.player {{
    background: #202438;
    border: 1px solid #414968;
    border-radius: 14px;
    padding: 20px;
    max-width: 450px;
    margin-bottom: 35px;
}}

#animation {{
    width: 100%;
    aspect-ratio: 1;
    object-fit: contain;
    background-color: #080a10;
    background-image:
        linear-gradient(45deg, #24283a 25%, transparent 25%),
        linear-gradient(-45deg, #24283a 25%, transparent 25%),
        linear-gradient(45deg, transparent 75%, #24283a 75%),
        linear-gradient(-45deg, transparent 75%, #24283a 75%);
    background-size: 24px 24px;
    background-position: 0 0, 0 12px, 12px -12px, -12px 0;
    border-radius: 8px;
}}

.controls {{
    display: flex;
    gap: 12px;
    align-items: center;
    margin-top: 15px;
    flex-wrap: wrap;
}}

button, input {{
    cursor: pointer;
}}

button {{
    background: #5965d8;
    color: white;
    border: 0;
    padding: 9px 15px;
    border-radius: 7px;
}}

input {{
    accent-color: #818cf8;
}}

.gallery {{
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(170px, 1fr));
    gap: 16px;
}}

.card {{
    background: #202438;
    border: 1px solid #414968;
    padding: 12px;
    border-radius: 10px;
}}

.preview {{
    background-color: #080a10;
    background-image:
        linear-gradient(45deg, #24283a 25%, transparent 25%),
        linear-gradient(-45deg, #24283a 25%, transparent 25%),
        linear-gradient(45deg, transparent 75%, #24283a 75%),
        linear-gradient(-45deg, transparent 75%, #24283a 75%);
    background-size: 20px 20px;
    background-position: 0 0, 0 10px, 10px -10px, -10px 0;
    border-radius: 7px;
    display: grid;
    place-items: center;
    aspect-ratio: 1;
}}

.preview img {{
    width: 100%;
    height: 100%;
    object-fit: contain;
    image-rendering: pixelated;
}}

.card h3 {{ margin-bottom: 5px; }}

.card p {{
    color: #aab2cc;
    font-size: 13px;
}}

a {{ color: #8eeaff; }}
</style>
</head>

<body>

<h1>{html.escape(safe_name)}</h1>

<p class="info">
Original: {width} × {height}px |
Grid: {rows} × {columns} |
Frames: {total_frames} |
Each frame: {frame_width} × {frame_height}px
</p>

<section class="player">
    <h2>Animation Preview</h2>
    <img id="animation" src="{frame_urls[1:-1] if False else ''}" alt="Animation preview">

    <div class="controls">
        <button id="play">Pause</button>
        <label>
            FPS:
            <input id="fps" type="range" min="1" max="30" value="12">
            <span id="fpsValue">12</span>
        </label>
        <span id="frameCounter">Frame 1/{total_frames}</span>
    </div>
</section>

<h2>Extracted Frames</h2>
<div class="gallery">{cards}</div>

<script>
const frames = {frame_urls};
const animation = document.getElementById("animation");
const playButton = document.getElementById("play");
const fpsSlider = document.getElementById("fps");
const fpsValue = document.getElementById("fpsValue");
const counter = document.getElementById("frameCounter");

let currentFrame = 0;
let playing = true;
let lastTime = 0;

function showFrame(index) {{
    currentFrame = index % frames.length;
    animation.src = frames[currentFrame];
    counter.textContent =
        `Frame ${{currentFrame + 1}}/${{frames.length}}`;
}}

frames.forEach(url => {{
    const image = new Image();
    image.src = url;
}});

function animate(timestamp) {{
    if (playing) {{
        const interval = 1000 / Number(fpsSlider.value);

        if (timestamp - lastTime >= interval) {{
            showFrame(currentFrame + 1);
            lastTime = timestamp;
        }}
    }}

    requestAnimationFrame(animate);
}}

playButton.addEventListener("click", () => {{
    playing = !playing;
    playButton.textContent = playing ? "Pause" : "Play";
}});

fpsSlider.addEventListener("input", () => {{
    fpsValue.textContent = fpsSlider.value;
}});

showFrame(0);
requestAnimationFrame(animate);
</script>

</body>
</html>
"""

    gallery_path = output_dir / "index.html"
    gallery_path.write_text(page, encoding="utf-8")

    return {
        "source_size": [width, height],
        "grid": [rows, columns],
        "frame_size": [frame_width, frame_height],
        "total_frames": total_frames,
        "output_folder": str(output_dir),
        "gallery": str(gallery_path)
    }

dashboard_path = build_dashboard()
print(f"Dashboard updated: {dashboard_path}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Crop and preview a spritesheet."
    )

    parser.add_argument("--image", required=True, help="Image path")
    parser.add_argument("--rows", type=int, required=True)
    parser.add_argument("--columns", type=int, required=True)
    parser.add_argument("--name", default="spritesheet")

    args = parser.parse_args()

    result = process_spritesheet(
        image_path=args.image,
        rows=args.rows,
        columns=args.columns,
        name=args.name
    )

    print("\nSpritesheet processing complete!")
    print(json.dumps(result, indent=2))
