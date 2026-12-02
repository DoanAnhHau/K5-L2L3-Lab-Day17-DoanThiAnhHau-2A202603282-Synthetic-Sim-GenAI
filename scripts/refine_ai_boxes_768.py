"""Remove obvious YOLO false positives and mark clipped objects in the 768x512 set."""
import xml.etree.ElementTree as ET
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "ai_images" / "boxes.xml"
tree = ET.parse(path)
images = {im.get("name"): im for im in tree.getroot().findall("image")}

def rounded(box):
    return tuple(round(float(box.get(k))) for k in ("xtl", "ytl", "xbr", "ybr"))

def remove(name, label, coords):
    image = images[name]
    for box in list(image.findall("box")):
        if box.get("label") == label and rounded(box) == coords:
            image.remove(box)
            return

def truncate(name, label, coords):
    for box in images[name].findall("box"):
        if box.get("label") == label and rounded(box) == coords:
            box.find("attribute[@name='truncated']").text = "true"
            box.find("attribute[@name='source']").text = "fixed"
            return

# Duplicated class prediction on one distant vehicle.
remove("g1_01.png", "car", (483, 226, 526, 270))
remove("g1_03.png", "car", (725, 214, 768, 266))
# Boxes around a window/interior or reflections were not road vehicles.
remove("g1_04.png", "person", (719, 114, 768, 239))
for coords in ((14, 0, 767, 505), (105, 54, 199, 121), (43, 59, 158, 118)):
    remove("g1_05.png", "car", coords)
for name, coords in (
    ("g4_01.png", (3, 356, 767, 507)),
    ("g4_02.png", (1, 99, 752, 506)),
    ("g4_04.png", (10, 385, 767, 505)),
    ("g5_03.png", (2, 180, 766, 508)),
    ("g5_01.png", (391, 202, 749, 361)),
):
    remove(name, "car", coords)
# One region was classified as both bus and car; keep the bus class.
remove("g5_01.png", "car", (52, 222, 97, 297))

for args in (
    ("g1_03.png", "bus", (724, 214, 768, 268)),
    ("g3_04.png", "car", (493, 193, 767, 417)),
    ("g5_02.png", "person", (748, 280, 768, 375)),
    ("g5_03.png", "person", (753, 162, 768, 198)),
    ("g5_04.png", "person", (0, 151, 74, 414)),
    ("g5_04.png", "car", (755, 189, 768, 221)),
    ("g5_05.png", "person", (746, 209, 768, 292)),
):
    truncate(*args)

ET.indent(tree, space="  ")
tree.write(path, encoding="utf-8", xml_declaration=True)
print(f"Refined labels in {path}")
