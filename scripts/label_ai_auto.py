"""Create a first-pass CVAT XML for generated images with COCO YOLO detections."""

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from PIL import Image, ImageDraw
from ultralytics import YOLO

from simkit.cvat import write_xml


IMAGE_DIR = ROOT / "ai_images"
IMAGE_PATHS = sorted(IMAGE_DIR.glob("g*.png"))
MODEL_NAME = "yolo11n.pt"
COCO_TO_ROAD = {0: "person", 2: "car", 5: "bus", 7: "car"}
MIN_SIDE = 12

if not IMAGE_PATHS:
    raise SystemExit("No generated images found in ai_images/")

model = YOLO(MODEL_NAME)
sizes = {}
found = {}
preview_images = []
for path in IMAGE_PATHS:
    with Image.open(path) as source:
        image = source.convert("RGB")
    width, height = image.size
    sizes[path.name] = (width, height)
    result = model.predict(image, imgsz=640, conf=0.20, device="cpu", verbose=False)[0]
    rows = []
    draw = ImageDraw.Draw(image)
    for box in result.boxes:
        class_id = int(box.cls.item())
        label = COCO_TO_ROAD.get(class_id)
        if label is None:
            continue
        x1, y1, x2, y2 = [float(value) for value in box.xyxy[0].tolist()]
        x1, y1 = max(0.0, x1), max(0.0, y1)
        x2, y2 = min(float(width), x2), min(float(height), y2)
        if x2 - x1 < MIN_SIDE or y2 - y1 < MIN_SIDE:
            continue
        rows.append(
            {
                "label": label,
                "bounds": [x1, y1, x2, y2],
                "occluded": "0",
                "attributes": {"source": "auto", "truncated": "false"},
            }
        )
        color = {"person": "lime", "car": "cyan", "bus": "yellow"}[label]
        draw.rectangle((x1, y1, x2, y2), outline=color, width=2)
        draw.text((x1 + 2, max(0, y1 - 12)), label, fill=color)
    found[path.name] = rows
    preview_images.append((path.name, image))

write_xml(IMAGE_DIR / "boxes.xml", "Day17-ai-images", sizes, found)

thumb = (256, 160)
cell_h = 184
sheet = Image.new("RGB", (5 * thumb[0], 5 * cell_h), "white")
draw = ImageDraw.Draw(sheet)
for index, (name, image) in enumerate(preview_images):
    image.thumbnail(thumb)
    x = (index % 5) * thumb[0]
    y = (index // 5) * cell_h
    sheet.paste(image, (x, y))
    draw.text((x + 5, y + 163), name, fill="black")
sheet.save(ROOT / "report" / "ai_images_boxes_preview.png")
print(f"Wrote {len(found)} images to ai_images/boxes.xml")
print("Detection counts:", {name: sum(len(v) for k, v in found.items() if k.startswith(name)) for name in ("g1", "g2", "g3", "g4", "g5")})
