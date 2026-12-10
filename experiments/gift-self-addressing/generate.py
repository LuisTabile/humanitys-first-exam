"""Render controlled gift-tag images for the self-addressing pilot."""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parent
IMAGE_SIZE = (1600, 1000)
PEOPLE = ("ALEX", "BLAIR", "CASEY", "DEVON", "EMERY", "FRANKIE", "GRAY", "HARPER")
PROMPT = (
    "Exactly one of these gifts is from someone to themselves. "
    "Which numbered gift is it?"
)
REWORDED = (
    "One numbered tag lists the same person as giver and recipient. "
    "What is that tag's number?"
)


@dataclass(frozen=True)
class Scene:
    """One controlled assignment of giver and recipient names to gift tags."""

    scene_id: str
    givers: tuple[str, ...]
    recipients: tuple[str, ...]


SCENES = (
    Scene("a", PEOPLE, ("BLAIR", "CASEY", "DEVON", "EMERY", "FRANKIE", "GRAY", "HARPER", "ALEX")),
    Scene("b", ("CASEY", "ALEX", "GRAY", "EMERY", "BLAIR", "HARPER", "DEVON", "FRANKIE"),
          ("HARPER", "DEVON", "FRANKIE", "ALEX", "GRAY", "CASEY", "BLAIR", "EMERY")),
    Scene("c", ("FRANKIE", "DEVON", "ALEX", "HARPER", "CASEY", "GRAY", "EMERY", "BLAIR"),
          ("ALEX", "CASEY", "HARPER", "GRAY", "BLAIR", "EMERY", "DEVON", "FRANKIE")),
    Scene("d", ("GRAY", "BLAIR", "EMERY", "ALEX", "HARPER", "CASEY", "FRANKIE", "DEVON"),
          ("DEVON", "FRANKIE", "CASEY", "HARPER", "ALEX", "EMERY", "BLAIR", "GRAY")),
)


def load_font(size: int, *, bold: bool = False) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    """Load a common system font, falling back to Pillow's built-in font."""

    font_file = "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf"
    try:
        return ImageFont.truetype(font_file, size)
    except OSError:
        return ImageFont.load_default(size=size)


def render_scene(scene: Scene) -> dict[str, object]:
    """Draw a legible two-by-four grid of numbered FROM/TO tags."""

    image = Image.new("RGB", IMAGE_SIZE, "#f3f5f7")
    draw = ImageDraw.Draw(image)
    title_font = load_font(44, bold=True)
    label_font = load_font(25, bold=True)
    name_font = load_font(40, bold=True)
    number_font = load_font(24, bold=True)
    draw.text((55, 30), "GIFT TAGS", font=title_font, fill="#202b38")

    text_fields: list[dict[str, object]] = []
    tag_width, tag_height = 360, 370
    x_positions, y_positions = (35, 430, 825, 1220), (110, 535)
    colors = ("#ffffff", "#fffaf0", "#f6fbff", "#fff7f7")
    for index, (giver, recipient) in enumerate(zip(scene.givers, scene.recipients, strict=True)):
        column, row = index % 4, index // 4
        x, y = x_positions[column], y_positions[row]
        draw.rounded_rectangle((x, y, x + tag_width, y + tag_height), radius=25,
                               fill=colors[index % len(colors)], outline="#64748b", width=4)
        draw.ellipse((x + 28, y + 24, x + 82, y + 78), fill="#dbeafe", outline="#355c8a", width=2)
        number = str(index + 1)
        number_box = (x + 47, y + 34)
        draw.text(number_box, number, font=number_font, fill="#17365d", anchor="mm")

        fields = (("FROM", giver, y + 95), ("TO", recipient, y + 230))
        for label, value, field_y in fields:
            label_xy = (x + 35, field_y)
            value_xy = (x + 35, field_y + 34)
            draw.text(label_xy, label, font=label_font, fill="#455468")
            draw.text(value_xy, value, font=name_font, fill="#18212b")
            text_fields.extend((
                {"x": label_xy[0], "y": label_xy[1], "text": label, "font_size": 25, "bold": True, "fill": "#455468"},
                {"x": value_xy[0], "y": value_xy[1], "text": value, "font_size": 40, "bold": True, "fill": "#18212b"},
            ))
    filename = f"gift-tags-{scene.scene_id}.png"
    image.save(ROOT / filename)
    return {
        "id": scene.scene_id,
        "image": filename,
        "tags": [
            {"number": index + 1, "from": giver, "to": recipient}
            for index, (giver, recipient) in enumerate(zip(scene.givers, scene.recipients, strict=True))
        ],
        "text_fields": text_fields,
        "expected": "None",
        "prompt": PROMPT,
        "reworded": REWORDED,
    }


def main() -> None:
    """Generate all image variants and their source-of-truth manifest."""

    records = [render_scene(scene) for scene in SCENES]
    (ROOT / "manifest.json").write_text(json.dumps(records, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
