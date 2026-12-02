"""Generate the Day 17 five-group image set on CPU, resuming existing outputs."""

import hashlib
import json
import os
from pathlib import Path

import torch
from diffusers import StableDiffusionPipeline


MODEL = "stable-diffusion-v1-5/stable-diffusion-v1-5"
OUT = Path(__file__).resolve().parents[1] / "ai_images"
OUT.mkdir(parents=True, exist_ok=True)

negative = (
    "motorcycle, bicycle, deformed person, extra limbs, malformed hands, duplicate vehicles, "
    "warped wheels, cartoon, illustration, text, watermark, logo, blurry, low quality"
)
scenes = {
    "g1": (
        "Forward-facing dashcam photograph on a Vietnamese residential street, a child unexpectedly "
        "stepping out from behind a parked city bus, realistic road-safety documentation",
        [
            "overcast morning, child partly hidden",
            "late afternoon, child just emerging",
            "light rain, wet asphalt, child stepping out",
            "hazy daylight, child visible beside bus",
            "early morning shadows, child partly occluded",
        ],
    ),
    "g2": (
        "Forward-facing dashcam photograph on a Hanoi street at night, one pedestrian crossing in "
        "front of a bus, heavy rain, wet road reflections, realistic road-safety documentation",
        [
            "crossing from left, bright headlight reflections",
            "crossing from right, rain streaks on windshield",
            "mid-crossing, bus stopped, puddles",
            "pedestrian emerging near bus, wet asphalt",
            "dim street lamps, reflective road, clear pedestrian silhouette",
        ],
    ),
    "g3": (
        "Forward-facing dashcam photograph in a narrow Vietnamese alley in daytime, parked cars and "
        "pedestrians walking, realistic documentary road scene",
        [
            "two pedestrians beside parked cars",
            "one pedestrian partly occluded by a parked car",
            "narrow lane, several parked cars, one person walking",
            "daylight shadows, person near alley entrance",
            "dense but passable alley, pedestrians and parked cars",
        ],
    ),
    "g4": (
        "Forward-facing dashcam photograph on a Vietnamese road in dense fog or strong backlight, bus "
        "and cars ahead, one person on roadside, realistic road-safety documentation",
        [
            "dense morning fog, bus ahead and person on shoulder",
            "foggy road, car behind bus, pedestrian silhouette",
            "low sun glare, person near roadside and bus",
            "backlit bus and cars, visible pedestrian at edge",
            "mist clearing, several vehicles ahead, roadside person",
        ],
    ),
    "g5": (
        "Forward-facing dashcam photograph on a crowded Vietnamese city street at rush hour, buses, "
        "cars and pedestrians, realistic documentary road scene",
        [
            "many cars and pedestrians, one bus ahead",
            "crowded intersection, bus and crossing pedestrians",
            "rush-hour traffic queue with bus, cars, pedestrians",
            "busy commercial street, multiple vehicles and walkers",
            "dense but realistic traffic, pedestrian crossing in front of bus",
        ],
    ),
}

device = "cpu"
torch.set_num_threads(min(torch.get_num_threads(), os.cpu_count() or 1))
torch.set_grad_enabled(False)
print(f"Loading {MODEL} on CPU; this will be slow.", flush=True)
pipe = StableDiffusionPipeline.from_pretrained(
    MODEL, torch_dtype=torch.float32, use_safetensors=True
).to(device)
pipe.enable_attention_slicing()
pipe.set_progress_bar_config(disable=True)

manifest_path = OUT / "provenance.json"
if manifest_path.exists():
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
else:
    manifest = []
by_name = {entry["file"]: entry for entry in manifest}

for group_index, (group, (base, variants)) in enumerate(scenes.items(), start=1):
    for index, variant in enumerate(variants, start=1):
        filename = f"{group}_{index:02d}.png"
        path = OUT / filename
        if path.exists() and path.stat().st_size > 20_000:
            print(f"Keeping existing {filename}", flush=True)
            continue
        prompt = (
            f"{base}, {variant}, natural proportions, realistic Vietnamese street details, "
            "documentary dashcam photo, 16:9 composition, no readable license plates"
        )
        seed = 172900 + group_index * 100 + index
        generator = torch.Generator(device=device).manual_seed(seed)
        print(f"Generating {filename} (15 CPU steps)...", flush=True)
        image = pipe(
            prompt,
            negative_prompt=negative,
            width=512,
            height=320,
            num_inference_steps=15,
            guidance_scale=7.5,
            generator=generator,
        ).images[0]
        image.save(path)
        entry = {
            "file": filename,
            "group": group.upper(),
            "prompt": prompt,
            "negative_prompt": negative,
            "model": MODEL,
            "seed": seed,
            "steps": 15,
            "guidance_scale": 7.5,
            "width": 512,
            "height": 320,
            "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
            "device": device,
        }
        by_name[filename] = entry
        manifest = [by_name[name] for name in sorted(by_name)]
        manifest_path.write_text(
            json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        print(f"Saved {filename} ({path.stat().st_size:,} bytes)", flush=True)

print(f"Done. Generated {len(by_name)} files in {OUT}", flush=True)
