"""Determine label orientation by comparing rendered glyph pixel masks."""

import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parent


def verify(scene: dict) -> None:
    upright = Image.new("RGB", (210, 80), "#fffcef")
    draw = ImageDraw.Draw(upright)
    draw.rectangle((0, 0, 209, 79), outline="#4c443b", width=3)
    draw.text((105, 39), "HONEY", fill="#241c14",
              font=ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 42), anchor="mm")
    reversed_bytes = upright.transpose(Image.Transpose.ROTATE_180).tobytes()
    upright_bytes = upright.tobytes()
    with Image.open(ROOT / scene["image"]) as image:
        assert image.size == (1600, 900)
        detected = []
        for index in range(10):
            x = 65 + (index % 5) * 305 + 26
            y = 70 + (index // 5) * 400 + 135
            crop = image.crop((x, y, x + 210, y + 80)).tobytes()
            assert crop in (upright_bytes, reversed_bytes), (scene["id"], index)
            if crop == reversed_bytes:
                detected.append(index)
        assert detected == scene["inverted"] and len(detected) == scene["expected"]
        print(f"PASS {scene['id']}: {len(detected)}")


if __name__ == "__main__":
    for item in json.loads((ROOT / "manifest.json").read_text(encoding="utf-8")):
        verify(item)
