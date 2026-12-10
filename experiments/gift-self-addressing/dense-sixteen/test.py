"""Verify the sixteen-tag answer key and rendered text fields."""

from __future__ import annotations

import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parent


def load_font(size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    """Load the bold Arial face used for all tag fields."""

    try:
        return ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", size)
    except OSError:
        return ImageFont.load_default(size=size)


def verify(record: dict[str, object]) -> None:
    """Derive the answer from tag pairs and confirm text rasterization."""

    tags = record["tags"]
    assert isinstance(tags, list) and len(tags) == 16
    matches = [tag["number"] for tag in tags if tag["from"] == tag["to"]]
    assert matches == [], (record["id"], matches)
    assert record["expected"] == "None"

    with Image.open(ROOT / str(record["image"])) as image:
        assert image.mode == "RGB" and image.size == (1600, 1600)
        for field in record["text_fields"]:
            x, y = int(field["x"]), int(field["y"])
            text, font = str(field["text"]), load_font(int(field["size"]))
            bounds = font.getbbox(text)
            width, height = bounds[2] + 4, bounds[3] + 4
            reference = Image.new("RGB", (width, height), image.getpixel((x, y)))
            ImageDraw.Draw(reference).text((0, 0), text, font=font, fill=str(field["fill"]))
            assert image.crop((x, y, x + width, y + height)).tobytes() == reference.tobytes(), (
                record["id"], text, x, y
            )
    print(f"PASS {record['id']}: 16 tags, no self-addressed gift, all text verified")


def main() -> None:
    """Verify all generated scene records."""

    records = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    assert len(records) == 4
    for record in records:
        verify(record)


if __name__ == "__main__":
    main()
