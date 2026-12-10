"""Render shelf-label and receipt comparisons from explicit scene data."""

import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parent
ITEMS = ["TEA", "RICE", "SOAP", "MILK", "JAM", "OATS"]
PRICES = ["2.40", "3.75", "1.60", "4.20", "2.85", "3.30"]
CASES = {
    "a": ("SOAP", "1.90", ["MILK", "SOAP", "OATS", "TEA", "JAM", "RICE"]),
    "b": ("JAM", "2.35", ["OATS", "RICE", "JAM", "MILK", "TEA", "SOAP"]),
    "c": ("TEA", "2.70", ["SOAP", "JAM", "RICE", "TEA", "OATS", "MILK"]),
    "d": ("MILK", "4.80", ["RICE", "TEA", "MILK", "OATS", "SOAP", "JAM"]),
}
PROMPT = "Which item has a different price on the receipt than on its shelf label? Answer with the item name only."
REWORDED = "One item's receipt price does not match its shelf label. What is the item's name? Give only the name."
FONT_PATH = "C:/Windows/Fonts/consola.ttf"


def render(case_id: str, changed: str, new_price: str, receipt_order: list[str]) -> dict:
    shelf = dict(zip(ITEMS, PRICES))
    receipt = {item: new_price if item == changed else shelf[item] for item in receipt_order}
    image = Image.new("RGB", (1500, 850), "#f5f5f0")
    draw = ImageDraw.Draw(image)
    font = ImageFont.truetype(FONT_PATH, 39)
    heading = ImageFont.truetype("arialbd.ttf", 40)
    draw.text((58, 35), "SHELF LABELS", font=heading, fill="#222222")
    draw.text((1010, 35), "RECEIPT", font=heading, fill="#222222")
    text_fields = []
    for index, item in enumerate(ITEMS):
        x = 60 + (index % 2) * 385
        y = 120 + (index // 2) * 225
        draw.rounded_rectangle((x, y, x + 330, y + 175), radius=8,
                               fill="#fff9dc", outline="#514d43", width=3)
        fields = [(x + 25, y + 25, item), (x + 25, y + 95, "$" + shelf[item])]
        text_fields.extend(fields)
    draw.rectangle((980, 100, 1440, 770), fill="white", outline="#777777", width=3)
    for index, item in enumerate(receipt_order):
        y = 150 + index * 95
        text_fields.extend([(1010, y, item), (1265, y, "$" + receipt[item])])
    for x, y, value in text_fields:
        draw.text((x, y), value, font=font, fill="#111111")
    filename = f"comparison-{case_id}.png"
    image.save(ROOT / filename)
    return {"id": case_id, "image": filename, "shelf": shelf, "receipt": receipt,
            "text_fields": text_fields, "expected": changed, "prompt": PROMPT, "reworded": REWORDED}


def main() -> None:
    scenes = [render(case_id, *settings) for case_id, settings in CASES.items()]
    (ROOT / "manifest.json").write_text(json.dumps(scenes, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
