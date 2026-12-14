def build_prompt(scene, character_rules=""):
    parts = [
        "Create a high-quality animated documentary shot using the supplied first-frame image as the visual source.",
        "Preserve the original 2D art style, exact character identity, face, hairstyle, costume, proportions, color palette, scene layout and background.",
        "Do not add new characters, text, logos, props or scene changes.",
        "Animate only what is described; use believable restrained motion and stable anatomy.",
        "Visual action: " + scene["animation_prompt"].strip()
    ]
    if character_rules:
        parts.append("Character continuity: " + character_rules.strip())
    audio = scene.get("audio_prompt", "").strip()
    spoken = scene.get("spoken_text", "").strip()
    if audio:
        parts.append("Native synchronized audio: " + audio)
    if spoken:
        parts.append(
            "If speech is generated, use this exact Hindi line as the intended spoken dialogue: "
            + '"' + spoken + '". Do not translate it. Exact wording and pronunciation are not guaranteed.'
        )
    parts.append("Keep the shot continuous, with no cuts, no subtitles and no on-screen text.")
    return " ".join(parts)
