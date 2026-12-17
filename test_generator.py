
from generator import generate_vfx_combos

plan = {
    "theme": "purple_lightning_impact",
    "colors": ["#BF00FF", "#8A2BE2", "#FFFFFF"],
    "count": 20
}

result = generate_vfx_combos(**plan)

print("VFX generation complete!")
print(result)
