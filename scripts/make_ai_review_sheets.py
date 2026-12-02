"""Make zoomable, per-group review sheets for AI image boxes."""

import xml.etree.ElementTree as ET
from pathlib import Path

from PIL import Image, ImageDraw

root = Path(__file__).resolve().parents[1]
images = root / "ai_images"
boxes = ET.parse(images / "boxes.xml").getroot()
labels = {}
for element in boxes.findall("image"):
    labels[element.get("name")] = [
        (
            box.get("label"),
            tuple(float(box.get(key)) for key in ("xtl", "ytl", "xbr", "ybr")),
        )
        for box in element.findall("box")
    ]

for group in range(1, 6):
    paths = sorted(images.glob(f"g{group}_*.png"))
    cell_w, cell_h = 512, 365
    sheet = Image.new("RGB", (2 * cell_w, 3 * cell_h), "white")
    draw = ImageDraw.Draw(sheet)
    for index, path in enumerate(paths):
        image = Image.open(path).convert("RGB")
        image_draw = ImageDraw.Draw(image)
        for label, bounds in labels[path.name]:
            color = {"person": "lime", "car": "cyan", "bus": "yellow"}[label]
            image_draw.rectangle(bounds, outline=color, width=2)
            image_draw.text((bounds[0] + 2, max(0, bounds[1] - 12)), label, fill=color)
        image.thumbnail((cell_w, cell_h - 20))
        x, y = (index % 2) * cell_w, (index // 2) * cell_h
        sheet.paste(image, (x, y + 20))
        draw.text((x + 4, y + 3), path.name, fill="black")
    sheet.save(root / "report" / f"ai_review_g{group}.png")

# Compact overview used by the report; draw the current corrected XML boxes.
overview = Image.new("RGB", (5 * 256, 5 * 184), "white")
overview_draw = ImageDraw.Draw(overview)
for index, path in enumerate(sorted(images.glob("g*.png"))):
    image = Image.open(path).convert("RGB")
    image_draw = ImageDraw.Draw(image)
    for label, bounds in labels[path.name]:
        color = {"person": "lime", "car": "cyan", "bus": "yellow"}[label]
        image_draw.rectangle(bounds, outline=color, width=2)
    image.thumbnail((256, 160))
    x, y = (index % 5) * 256, (index // 5) * 184
    overview.paste(image, (x, y))
    overview_draw.text((x + 5, y + 163), path.name, fill="black")
overview.save(root / "report" / "ai_images_boxes_preview.png")
