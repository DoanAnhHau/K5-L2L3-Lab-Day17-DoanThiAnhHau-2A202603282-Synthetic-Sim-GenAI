import xml.etree.ElementTree as ET
from pathlib import Path

root = ET.parse(Path("ai_images/boxes.xml")).getroot()
for image in root.findall("image"):
    rows = []
    for box in image.findall("box"):
        coords = [round(float(box.get(key))) for key in ("xtl", "ytl", "xbr", "ybr")]
        rows.append(f"{box.get('label')}[{coords[0]},{coords[1]},{coords[2]},{coords[3]}]")
    print(f"{image.get('name')}: {', '.join(rows)}")
