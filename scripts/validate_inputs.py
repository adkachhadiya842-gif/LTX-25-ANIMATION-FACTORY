import json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
story_file = ROOT / "input/story/scenes.json"
image_dir = ROOT / "input/scene_images"
character_sheet = ROOT / "input/characters/character_sheet.png"

def main():
    errors = []
    if not story_file.exists():
        errors.append("Missing input/story/scenes.json")
    if not character_sheet.exists():
        errors.append("Missing input/characters/character_sheet.png")
    if errors:
        print("\n".join("ERROR: " + e for e in errors))
        return 1

    data = json.loads(story_file.read_text(encoding="utf-8"))
    scenes = data.get("scenes", [])
    if not scenes:
        errors.append("scenes.json has no scenes")

    seen = set()
    for scene in scenes:
        sid = scene.get("scene_id", "")
        img = scene.get("image", "")
        if not sid or sid in seen:
            errors.append(f"Missing or duplicate scene_id: {sid!r}")
        seen.add(sid)
        if not img:
            errors.append(f"{sid}: missing image filename")
        elif not (image_dir / img).exists():
            errors.append(f"{sid}: image not found: input/scene_images/{img}")
        if not scene.get("story"):
            errors.append(f"{sid}: story is empty")
        if not scene.get("animation_prompt"):
            errors.append(f"{sid}: animation_prompt is empty")

    if errors:
        print("\n".join("ERROR: " + e for e in errors))
        return 1
    print(f"OK: {len(scenes)} scenes validated.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
