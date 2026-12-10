"""Verify mismatch uniqueness and text glyphs against the rendered image."""

import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parent


def verify(scene: dict) -> None:
    shelf, receipt = scene["shelf"], scene["receipt"]
    assert len(shelf) == 6 and set(shelf) == set(receipt)
    mismatches = [item for item in shelf if shelf[item] != receipt[item]]
    assert mismatches == [scene["expected"]], (scene["id"], mismatches)
    font = ImageFont.truetype("C:/Windows/Fonts/consola.ttf", 39)
    with Image.open(ROOT / scene["image"]) as image:
        assert image.size == (1500, 850)
        fields = []
        for index, (item, price) in enumerate(shelf.items()):
            x, y = 60 + (index % 2) * 385, 120 + (index // 2) * 225
            fields.extend([(x + 25, y + 25, item), (x + 25, y + 95, "$" + price)])
        for index, (item, price) in enumerate(receipt.items()):
            y = 150 + index * 95
            fields.extend([(1010, y, item), (1265, y, "$" + price)])
        for x, y, value in fields:
            bounds = font.getbbox(value)
            width, height = bounds[2] + 3, bounds[3] + 3
            reference = Image.new("RGB", (width, height), image.getpixel((x, y)))
            ImageDraw.Draw(reference).text((0, 0), value, font=font, fill="#111111")
            assert image.crop((x, y, x + width, y + height)).tobytes() == reference.tobytes(), (scene["id"], value)
    print(f"PASS {scene['id']}: {mismatches[0]}")


if __name__ == "__main__":
    for item in json.loads((ROOT / "manifest.json").read_text(encoding="utf-8")):
        verify(item)
