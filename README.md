# Character Lock Prompt Kit

Keep the same character in every AI image and video prompt.

The #1 beginner problem with AI video: the hero changes face, clothes and style in every scene. This kit turns one character sheet into a reusable "lock block" and injects it into every scene prompt, for Gemini/Veo, image generators, or any text-to-video tool.

## How to use (step by step)

No install and no dependencies — you only need Python 3.9+.

1. Clone the repo and enter it:
   ```bash
   git clone https://github.com/DRArto/character-lock-prompt-kit.git
   cd character-lock-prompt-kit
   ```
2. Check Python is available: `python3 --version` (3.9 or newer).
3. Describe your character once in a JSON sheet. Copy `examples/character.json` and edit `name`, `appearance`, `outfit`, `signature_items`, `colours`, `never_change`, `style` and `aspect_ratio`.
4. Generate a scene prompt from that sheet:
   ```bash
   python3 prompt_kit.py examples/character.json --scene "walks into a desert temple at sunrise" --tool veo
   ```
5. Copy the whole output into your image/video tool. It starts with the lock block, then your scene, camera, style and a negative prompt:
   ```text
   Character lock: Altgard, voxel hero. blocky voxel hero, brown pixel hair and beard, teal eyes. ... Scene: walks into a desert temple at sunrise. Camera: medium shot, slow push-in. ... Negative: no face change, no outfit change, ...
   ```
6. Repeat step 4 for every scene, changing only `--scene` — the character block stays identical, so the character does not drift.
7. Optional: audit a prompt you wrote yourself; missing locked traits are listed and the exit code is 1:
   ```bash
   python3 prompt_kit.py examples/character.json --check "a warrior in a temple, cinematic"
   ```

### Options
- `--scene "TEXT"` — what happens in this scene.
- `--tool veo|gemini|generic` — prompt dialect for your generator.
- `--camera "close-up, static"` — camera direction.
- `--check "PROMPT"` — list locked traits missing from an existing prompt.
- `--json` — lock block, prompt and negative prompt as JSON for pipelines.
- `python3 prompt_kit.py --help` — full help. Tests: `python3 -m unittest discover -s tests -v`.

## Quick start
```bash
python3 prompt_kit.py examples/character.json --scene "walks into a desert temple at sunrise" --tool veo
python3 prompt_kit.py examples/character.json --check "a warrior in a temple, cinematic"
# Pipe into a storyboard or scheduler, with your own camera direction:
python3 prompt_kit.py examples/character.json --scene "walks into a desert temple" --camera "close-up, static" --json
```

## Character sheet format
See `examples/character.json`: name, appearance, outfit, signature items, style, colours, aspect ratio, and things that must never change.

## What it does
- Builds a consistent lock block from your sheet.
- Combines lock + scene + camera + style into one copy-paste prompt.
- Adds a negative prompt (no face change, no extra limbs, no text...).
- `--check` audits a prompt you already wrote and lists which locked traits are missing — catch drift *before* spending credits (exit code 1 when traits are missing, so scripts can gate on it).
- `--json` emits the lock block, full prompt and negative prompt as JSON for pipelines; `--camera` sets the camera direction.
- Invalid sheets (missing name/appearance/outfit, wrong types) fail fast with a clear error instead of a broken prompt.

## Who this helps
Anyone making a series: stickman explainers, voxel/blocky boss fights, mythology battles, mascots and story channels.

Roadmap: storyboard CSV input, per-tool prompt dialects, Hindi scene input. MIT licensed.
