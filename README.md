# Character Lock Prompt Kit

Keep the same character in every AI image and video prompt.

The #1 beginner problem with AI video: the hero changes face, clothes and style in every scene. This kit turns one character sheet into a reusable "lock block" and injects it into every scene prompt, for Gemini/Veo, image generators, or any text-to-video tool.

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
