import json
import re
from pathlib import Path

report = Path("report/carla_review.md").read_text(encoding="utf-8")
objects = json.loads(Path("labels_carla/objects.json").read_text(encoding="utf-8"))
sections = re.split(r"(?=^## \d+\.)", report, flags=re.MULTILINE)
for section in sections:
    heading = re.search(r"^## (\d+)\. ([^\n]+)", section, re.MULTILINE)
    state = re.search(r"^- Hiện trạng: ([^\n]+)", section, re.MULTILINE)
    if not heading or not state:
        continue
    name = heading.group(2)
    visible = [item for item in objects.get(name, []) if item.get("bbox_xywh")]
    labels = ", ".join(f"{item['class']}:{item['visibility']}" for item in visible)
    print(f"{heading.group(1)} | {name} | {state.group(1)} | {labels}")
