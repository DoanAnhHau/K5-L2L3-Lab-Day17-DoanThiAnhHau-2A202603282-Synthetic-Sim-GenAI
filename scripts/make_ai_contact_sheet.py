from pathlib import Path
from PIL import Image, ImageDraw

images = sorted(Path("ai_images").glob("g*.png"))
thumb = (256, 160)
cell_h = 184
sheet = Image.new("RGB", (5 * thumb[0], 5 * cell_h), "white")
draw = ImageDraw.Draw(sheet)
for index, path in enumerate(images):
    image = Image.open(path).convert("RGB")
    image.thumbnail(thumb)
    x = (index % 5) * thumb[0]
    y = (index // 5) * cell_h
    sheet.paste(image, (x, y))
    draw.text((x + 5, y + 163), path.name, fill="black")
sheet.save("report/ai_images_contact_sheet.png")
print(f"Wrote report/ai_images_contact_sheet.png for {len(images)} images")
