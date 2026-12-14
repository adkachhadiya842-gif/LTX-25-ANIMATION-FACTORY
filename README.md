# LTX-2.5 Animation Factory (GitHub + Google Colab)

A scene-by-scene image-to-video starter pipeline. Inputs:
- `input/characters/character_sheet.png` (your character reference sheet)
- `input/scene_images/scene_001.png`, `scene_002.png`, ...
- `input/story/scenes.json` (one story object per image)

The Colab notebook runs inference on the Colab GPU; GitHub Actions only validates inputs and stores project automation. GitHub-hosted runners do **not** provide the Colab GPU.

## Important hardware and model limits

- This project targets the official Lightricks LTX-2.5 repository and its `ltx_pipelines.distilled` pipeline.
- The official split checkpoint download is approximately 66 GiB. Free Colab storage quotas and free GPU availability may not be sufficient.
- The official LTX-2.5 model is a 22B-class model. A free Colab T4/L4 assignment is not guaranteed to load or generate 720p. The notebook performs a preflight check and stops rather than silently switching to a paid API.
- Model weights have their own LTX-2.x Community License; the source code is Apache-2.0. Read and accept the model terms on Hugging Face before downloading.
- LTX-2.5 supports native synchronized audio/video. Generated audio is not guaranteed to reproduce a supplied Hindi narration word-for-word. Treat it as generated scene audio/dialogue, not a verified narration track.
- A 15-second output uses 361 frames at 24 fps (360 frame intervals = 15 seconds). LTX uses a causal frame grid of `8k+1`; 361 satisfies it.

## Repository layout

```text
.github/workflows/validate-inputs.yml
input/
  characters/character_sheet.png
  characters/character_bible.json
  scene_images/scene_001.png ...
  story/scenes.json
colab/LTX25_Animation_Factory.ipynb
scripts/validate_inputs.py
scripts/build_prompt.py
config/settings.json
output/
```

## 1) Prepare inputs

Copy the template JSON and add one item per scene. Scene IDs must match image filenames.

Example:
```json
{
  "project_title": "Demo Documentary",
  "language": "Hindi",
  "scenes": [
    {
      "scene_id": "scene_001",
      "image": "scene_001.png",
      "story": "रात में इंस्पेक्टर पुरानी फाइल खोलता है।",
      "animation_prompt": "The investigator slowly opens the file, looks down, blinks naturally. Slow camera push-in.",
      "audio_prompt": "Quiet room tone, paper rustling, low suspense ambience. No music.",
      "spoken_text": "रात में इंस्पेक्टर पुरानी फाइल खोलता है।",
      "seed": 101
    }
  ]
}
```

`story` is for your documentary continuity. `animation_prompt` describes visible movement. `audio_prompt` describes the native soundscape. `spoken_text` is an optional request for spoken words; exact speech is not guaranteed.

## 2) Open the Colab notebook

Upload this repository to GitHub, then open `colab/LTX25_Animation_Factory.ipynb` in Google Colab.
- Set Runtime → Change runtime type → GPU.
- Run the notebook cells from top to bottom.
- Connect Google Drive when prompted. The notebook copies project inputs and caches downloaded weights in the temporary Colab VM disk (the model is large and free Drive storage is usually insufficient; a VM reset means downloading again).
- If Hugging Face asks for access, accept the LTX-2.5 model terms and use a read token in Colab Secrets named `HF_TOKEN` (or enter it in the notebook prompt; do not commit it).

The notebook checks GPU VRAM and available Drive space. It does not guarantee that a free GPU can run the model.

## 3) Output

Each successful scene writes a raw LTX clip and a 15-second trimmed MP4:
`output/scene_videos/scene_001_raw.mp4`
`output/scene_videos/scene_001.mp4`

After all scenes, the notebook concatenates them in scene order into:
`output/final_documentary/documentary.mp4`

Failed scenes remain in the log and can be retried. Existing completed scene files are skipped unless `FORCE_REGENERATE=True`.

## 4) GitHub Actions

The workflow validates that JSON, character sheet, and scene images exist. It does not attempt model inference on GitHub-hosted runners.

## Official references

- https://github.com/Lightricks/LTX-2
- https://docs.ltx.io/models/ltx-2-5
- https://github.com/Lightricks/LTX-2/blob/main/packages/ltx-pipelines/docs/conditioning.md
- https://github.com/Lightricks/LTX-2/blob/main/packages/ltx-pipelines/docs/pipeline-selection.md
