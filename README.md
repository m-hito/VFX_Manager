 
<div align="center">
<img width="1536" height="1024" alt="image" src="https://github.com/user-attachments/assets/e40712a3-6538-4f85-ad78-0c6be976fed7" />

# ⚡ Roblox VFX Factory

### From spritesheets to reusable, composable Roblox visual effects.

**Automate. Compose. Experiment. Create.**

[![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)](https://www.python.org/)
[![Roblox](https://img.shields.io/badge/Platform-Roblox-00A2FF?logo=roblox)](https://www.roblox.com/)
[![Status](https://img.shields.io/badge/Status-In%20Development-orange)]()
[![License](https://img.shields.io/badge/License-TBD-lightgrey)]()

</div>

---

## 🧠 What is Roblox VFX Factory?

Roblox VFX Factory is a Python-based tool designed to streamline the creation of reusable visual effects for Roblox games.

The goal is to build a workflow where existing textures, spritesheets, procedural geometry, and reusable effect recipes can be combined into complete VFX compositions.

Instead of manually configuring every effect from scratch, the system aims to automate repetitive processing, generate variations, and eventually export Roblox-ready configurations.

The project combines:

- **Python** — asset processing, calculations, generation, and automation.
- **Roblox Studio / Luau** — real-time effect implementation.
- **AI planning** — optional natural-language-to-VFX-recipe workflow.
- **Procedural composition** — combining reusable components into complete effects.

> The current implementation focuses on spritesheet processing, previews, and preset generation. Full 3D composition and AI-assisted export are part of the development roadmap.

## 🎯 Project Aim

Build a VFX creation pipeline that can:

1. Import existing spritesheets and textures.
2. Automatically split spritesheets into individual frames.
3. Preview animations and inspect their structure.
4. Generate reusable Roblox flipbook configurations.
5. Combine 2D textures with procedural 3D components.
6. Generate controlled variations using reusable recipes.
7. Export configurations and assets for Roblox Studio.
8. Eventually use an AI planner to translate natural-language descriptions into structured VFX recipes.

The long-term objective is to make the process of creating polished Roblox combat effects faster and more reusable.

---

## ⚙️ Current Features

| Feature | Description | Status |
|---|---|---|
| Spritesheet processing | Splits spritesheets into individual frames | Implemented |
| Frame metadata | Records dimensions, grid, and frame count | Implemented |
| Animation preview | Browser-based frame playback | Implemented |
| HTML gallery | Displays processed spritesheet outputs | Implemented |
| VFX preset generator | Generates combinations from registered textures and parameters | Implemented |
| AI recipe planning | Requests a structured generation plan from an LLM | Prototype |
| Central asset dashboard | Collects processed spritesheet outputs | In progress |
| Roblox flipbook export | Generates Roblox-compatible configurations | Planned |
| 3D VFX composition | Combines meshes, particles, beams, and textures | Planned |
| Procedural variations | Generates deterministic variations from recipes and seeds | Planned |
| Roblox-ready export | Produces complete reusable effects | Planned |

---

## 🏗️ Architecture

```text
                    USER INPUT
                        |
          +-------------+-------------+
          |                           |
      Spritesheets                 AI Prompt
          |                           |
          v                           v
  spritesheet_processor.py         agent.py
          |                           |
          v                           v
    Frame Extraction             Recipe Planning
          |                           |
          v                           v
    Metadata + Gallery       Structured Generation Plan
          |                           |
          +-------------+-------------+
                        |
                        v
                  generator.py
                        |
                        v
                VFX Preset Generation
                        |
                        v
                  Output Gallery
                        |
                        v
              FUTURE ROBLOX PIPELINE
                        |
          +-------------+-------------+
          |             |             |
       Flipbooks     3D Geometry    Particles
          |             |             |
          +-------------+-------------+
                        |
                        v
                Complete VFX Export
                        |
                        v
                  ROBLOX STUDIO
```

### Main Components

**1. `spritesheet_processor.py`**

Responsible for:

- Loading spritesheets using Pillow.
- Splitting images according to rows and columns.
- Extracting individual animation frames.
- Generating frame metadata.
- Creating an HTML animation preview.
- Saving processed outputs.

**2. `generator.py`**

Responsible for:

- Reading registered textures from `textures.json`.
- Validating texture information and configuration.
- Combining available parameters into VFX presets.
- Generating themed combinations.
- Creating an HTML gallery of generated presets.

**3. `agent.py`**

Responsible for:

- Connecting to a local LLM gateway.
- Sending a natural-language VFX request.
- Receiving a structured JSON generation plan.
- Passing the plan to the generator.

The AI planner is intended to act as a VFX art director. Python will handle deterministic processing and generation.

**4. `textures.json`**

Stores registered texture information, including Roblox asset IDs, grid layouts, and local image paths.

Example:

```json
{
  "light": {
    "id": "rbxassetid://104604443872047",
    "grid": "Grid4x4",
    "file": "assets/spritesheets/light.png"
  }
}
```

---

## 🔄 Development Workflow

The intended workflow is:

```text
IMPORT
  ↓
PROCESS
  ↓
PREVIEW
  ↓
REGISTER
  ↓
PLAN
  ↓
COMPOSE
  ↓
GENERATE VARIATIONS
  ↓
EXPORT
  ↓
TEST IN ROBLOX STUDIO
```

### 1. Import

Place your source spritesheets inside:

`assets/spritesheets/`

### 2. Process

Run the processor with the appropriate grid dimensions.

### 3. Preview

Inspect the extracted frames and animation in the generated HTML gallery.

### 4. Register

Add the texture information and Roblox asset ID to `textures.json` when applicable.

### 5. Plan

Use the generator directly or request a structured plan through the AI agent.

### 6. Compose and Generate

The future composition engine will combine compatible components into complete VFX recipes.

### 7. Export and Test

Generate Roblox-compatible configurations and test the result inside Roblox Studio.

---

## 🔧 Installation

### Requirements

- Python 3.x
- Pillow
- Roblox Studio (for testing exported effects)
- Optional: FreeLLMAPI or another compatible local LLM gateway

Install dependencies:

```powershell
py -m pip install Pillow
```

---

## 🚀 Useful Commands

### Process a spritesheet

```powershell
py spritesheet_processor.py --image assets/spritesheets/light.png --rows 4 --columns 4 --name light
```

Example with an 8×8 spritesheet:

```powershell
py spritesheet_processor.py --image assets/spritesheets/electric_ground_ring_loop_sheet_2048.png --rows 8 --columns 8 --name electric_ground
```

### Generate VFX presets

```powershell
py generator.py
```

### Run the AI planner

```powershell
py agent.py
```

### Start the local preview server

Run this command from the project root:

```powershell
py -m http.server 8000
```

Open:

- `http://localhost:8000/output/sprite_sheets/`
- `http://localhost:8000/output/`

Individual spritesheet galleries are available inside their respective output folders.

---

## 🤖 AI Integration

The AI integration is designed to convert creative descriptions into structured generation plans.

Example prompt:

> Create a purple lightning impact effect with bright flashes and electric particles.

Example structured plan:

```json
{
  "theme": "purple_lightning_impact",
  "colors": [
    "#BF00FF",
    "#8A2BE2",
    "#FFFFFF"
  ],
  "count": 20
}
```

The plan is then passed to Python for generation.

### Planned AI Responsibilities

- Understand the requested effect.
- Identify its VFX archetype.
- Select compatible components.
- Recommend colors and visual styles.
- Retrieve previously successful recipes.
- Generate structured composition instructions.

**Important:** AI is intended to plan compositions, not replace the deterministic processing engine. The same recipe can generate multiple variations without requiring another LLM request.

---

## 🎮 Planned VFX Composition System

The long-term system will support reusable VFX archetypes.

| Archetype | Possible components |
|---|---|
| Slash | Curved mesh, Trail, sparks, glow |
| Explosion | Flipbook, expanding mesh, debris |
| Ring | Ring mesh, expanding wave, particles |
| Beam | Beam, core, side arcs, impact |
| Orb | Sphere, orbiting particles, aura |
| Lightning | Procedural paths, branches, flashes |
| Aura | Particle layers, orbiting elements, ground ring |

### Composition Example: Electric Sword Slash

```text
ELECTRIC SWORD SLASH
        |
        +-- Curved Mesh
        |
        +-- Slash Flipbook
        |
        +-- Electric Branches
        |
        +-- Spark Particles
        |
        +-- Glow / Light
        |
        +-- Impact Burst
```

The goal is to combine 2D animated textures with 3D components to create richer effects.

---

## 🧪 Development Direction

The project follows a practical development strategy:

1. Make each processing component reliable.
2. Test different spritesheet dimensions and layouts.
3. Generate valid Roblox flipbook configurations.
4. Test actual flipbook playback in Roblox Studio.
5. Build one complete 3D sword slash effect.
6. Turn the effect into a reusable recipe.
7. Generate controlled variations.
8. Expand into additional VFX archetypes.
9. Connect the AI planner to the composition system.
10. Build a reliable Roblox export workflow.

The priority is to create effects that actually work inside Roblox Studio, rather than only generating attractive previews in a browser.

---

## 🗺️ Roadmap

- [x] Basic Python project structure
- [x] Texture registration through JSON
- [x] Spritesheet frame extraction
- [x] Frame metadata generation
- [x] HTML animation preview
- [x] Basic VFX preset combination generator
- [x] Initial AI-to-generator integration
- [ ] Verify central spritesheet dashboard updates
- [ ] Improve spritesheet grid and margin handling
- [ ] Add preview controls and animation settings
- [ ] Generate Roblox flipbook configurations
- [ ] Test flipbooks in Roblox Studio
- [ ] Create first complete 3D sword slash
- [ ] Build reusable composition recipes
- [ ] Add deterministic variation seeds
- [ ] Save and reuse successful recipes
- [ ] Connect AI planner to the recipe library
- [ ] Support multiple VFX archetypes
- [ ] Export complete


📌 Current Focus

The immediate objective is to complete the first fully functional VFX pipeline:

Spritesheet → Flipbook → 3D Composition → Roblox Studio

The first target is an electric sword slash that combines a curved mesh, animated texture, sparks, and glow.

Once that works, the same architecture can be reused for explosions, rings, beams, orbs, and other combat effects.

<div align="center">

⚡ Build Better VFX. With Less Effort.

Automate. Compose. Create.

</div>
