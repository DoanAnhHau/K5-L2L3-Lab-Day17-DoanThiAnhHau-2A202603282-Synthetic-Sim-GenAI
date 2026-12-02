"""Apply the manual corrections identified while reviewing the AI box sheets."""
import xml.etree.ElementTree as ET
from pathlib import Path

root = Path(__file__).resolve().parents[1]
path = root / "ai_images" / "boxes.xml"
tree = ET.parse(path)
images = {im.get("name"): im for im in tree.getroot().findall("image")}

def boxes(name):
    return images[name].findall("box")

def delete(name, predicate):
    image = images[name]
    for box in list(image.findall("box")):
        coords = tuple(round(float(box.get(k))) for k in ("xtl", "ytl", "xbr", "ybr"))
        if predicate(box, coords):
            image.remove(box)

def flag_truncated(name, label, coords):
    for box in boxes(name):
        actual = tuple(round(float(box.get(k))) for k in ("xtl", "ytl", "xbr", "ybr"))
        if box.get("label") == label and actual == coords:
            box.find("attribute[@name='truncated']").text = "true"
            box.find("attribute[@name='source']").text = "fixed"

def add_box(name, label, coords, occluded=False):
    im = images[name]
    for existing in im.findall("box"):
        actual = tuple(round(float(existing.get(k))) for k in ("xtl", "ytl", "xbr", "ybr"))
        if existing.get("label") == label and actual == coords:
            existing.find("attribute[@name='source']").text = "fixed"
            return
    box = ET.SubElement(im, "box", label=label, occluded="1" if occluded else "0", z_order="0",
                        xtl=str(coords[0]), ytl=str(coords[1]), xbr=str(coords[2]), ybr=str(coords[3]))
    ET.SubElement(box, "attribute", name="source").text = "fixed"
    ET.SubElement(box, "attribute", name="truncated").text = "false"

# G1: fix a bus misclassified as a car, remove duplicate/low-value boxes, and
# record visible truncation at image edges.
delete("g1_01.png", lambda b, c: b.get("label") == "car")
add_box("g1_01.png", "bus", (150, 82, 257, 212))
flag_truncated("g1_02.png", "car", (400, 146, 512, 263))
flag_truncated("g1_04.png", "car", (2, 258, 510, 317))
delete("g1_05.png", lambda b, c: b.get("label") == "car")

# G2: reject a light/sign false positive and the duplicate class on one vehicle.
delete("g2_02.png", lambda b, c: True)
delete("g2_03.png", lambda b, c: b.get("label") == "bus" and c[0] == 0)
flag_truncated("g2_03.png", "bus", (418, 60, 512, 229))

# G3: add the clearly visible parked van missed by the detector.
add_box("g3_04.png", "car", (0, 38, 198, 200), occluded=True)
flag_truncated("g3_04.png", "car", (0, 38, 198, 200))

# G4: remove a box around the dashboard/interior instead of a road vehicle.
delete("g4_03.png", lambda b, c: True)

# G5: discard very small detections, signs and duplicate boxes; correct visible
# partial objects at image borders and add the missed bus in the busy scene.
delete("g5_01.png", lambda b, c: (b.get("label") == "car" and
       ((c[2]-c[0] < 20) or (c[3]-c[1] < 20))) or b.get("label") == "person")
delete("g5_02.png", lambda b, c: (b.get("label") == "person" and (c[2]-c[0] < 20 or c[3]-c[1] < 20)) or
       (b.get("label") == "person" and c[0] == 296))
flag_truncated("g5_02.png", "person", (487, 223, 512, 295))
flag_truncated("g5_03.png", "person", (3, 205, 30, 281))
delete("g5_04.png", lambda b, c: (b.get("label") == "car" and c == (16, 65, 42, 89)) or
       (b.get("label") == "car" and c == (128, 143, 274, 267)) or
       (b.get("label") == "car" and c == (490, 302, 512, 320)))
flag_truncated("g5_04.png", "car", (0, 177, 55, 226))
add_box("g5_04.png", "bus", (407, 101, 512, 201))
flag_truncated("g5_04.png", "bus", (407, 101, 512, 201))
delete("g5_05.png", lambda b, c: (b.get("label") == "car" and
       ((c[2]-c[0] < 20) or (c[3]-c[1] < 20))) or
       (b.get("label") == "bus" and c == (386, 155, 453, 249)))

ET.indent(tree, space="  ")
tree.write(path, encoding="utf-8", xml_declaration=True)
print("Updated manually reviewed boxes in", path)
