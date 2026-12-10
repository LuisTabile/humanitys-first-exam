"""Verify self-addressing answers and the exact rendered tag text."""

from __future__ import annotations

import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parent


def load_font(size: int, *, bold: bool) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    """Load the same font family used by the generator."""

    font_file = "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf"
    try:
        return ImageFont.truetype(font_file, size)
    except OSError:
        return ImageFont.load_default(size=size)


def verify(record: dict[str, object]) -> None:
    """Check manifest logic and compare every label/name glyph with the image."""

    tags = record["tags"]
    assert isinstance(tags, list) and len(tags) == 8
    self_addressed = [tag["number"] for tag in tags if tag["from"] == tag["to"]]
    assert self_addressed == [], (record["id"], self_addressed)
    assert record["expected"] == "None"

    with Image.open(ROOT / str(record["image"])) as image:
        assert image.mode == "RGB" and image.size == (1600, 1000)
        for field in record["text_fields"]:
            font = load_font(int(field["font_size"]), bold=bool(field["bold"]))
            x, y, text = int(field["x"]), int(field["y"]), str(field["text"])
            bounds = font.getbbox(text)
            width, height = bounds[2] + 4, bounds[3] + 4
            background = image.getpixel((x, y))
            reference = Image.new("RGB", (width, height), background)
            ImageDraw.Draw(reference).text((0, 0), text, font=font, fill=str(field["fill"]))
            actual = image.crop((x, y, x + width, y + height))
            assert actual.tobytes() == reference.tobytes(), (record["id"], text, x, y)
    print(f"PASS {record['id']}: {len(tags)} tags, no self-addressed gift, rendered text verified")


def main() -> None:
    """Verify every generated record."""

    records = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    assert len(records) == 4
    for record in records:
        verify(record)


if __name__ == "__main__":
    main()
