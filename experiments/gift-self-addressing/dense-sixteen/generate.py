"""Render sixteen-tag variants for the denser gift-label pilot."""

from __future__ import annotations

import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parent
PEOPLE = (
    "ALEX", "BLAIR", "CASEY", "DEVON", "EMERY", "FRANKIE", "GRAY", "HARPER",
    "JORDAN", "KAI", "LANE", "MICAH", "NOAH", "OWEN", "REESE", "SAGE",
)
PROMPT = "Exactly one of these gifts is from someone to themselves. Which numbered gift is it?"
REWORDED = "One numbered tag lists the same person as giver and recipient. What is that tag's number?"
ASSIGNMENTS = (
    tuple(zip(PEOPLE, PEOPLE[1:] + PEOPLE[:1], strict=True)),
    tuple(zip(PEOPLE[5:] + PEOPLE[:5], PEOPLE, strict=True)),
    tuple(zip(PEOPLE[7:] + PEOPLE[:7], PEOPLE[11:] + PEOPLE[:11], strict=True)),
    tuple(zip(PEOPLE[11:] + PEOPLE[:11], PEOPLE[3:] + PEOPLE[:3], strict=True)),
)


def load_font(size: int, *, bold: bool = False) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    """Load Arial from Windows or fall back to a built-in Pillow font."""

    path = "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf"
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default(size=size)


def render(scene_id: str, assignments: tuple[tuple[str, str], ...]) -> dict[str, object]:
    """Draw one four-by-four sheet and return its source manifest record."""

    image = Image.new("RGB", (1600, 1600), "#f3f5f7")
    draw = ImageDraw.Draw(image)
    title_font, label_font = load_font(42, bold=True), load_font(22, bold=True)
    name_font, number_font = load_font(32, bold=True), load_font(23, bold=True)
    draw.text((35, 22), "GIFT TAGS", font=title_font, fill="#202b38")
    tag_width, tag_height = 375, 350
    x_positions, y_positions = (25, 420, 815, 1210), (100, 475, 850, 1225)
    backgrounds = ("#ffffff", "#fffaf0", "#f6fbff", "#fff7f7")
    text_fields: list[dict[str, object]] = []
    tags: list[dict[str, object]] = []

    for index, (giver, recipient) in enumerate(assignments):
        x, y = x_positions[index % 4], y_positions[index // 4]
        draw.rounded_rectangle(
            (x, y, x + tag_width, y + tag_height), radius=22,
            fill=backgrounds[index % len(backgrounds)], outline="#64748b", width=4,
        )
        number = str(index + 1)
        draw.ellipse((x + 24, y + 20, x + 76, y + 72), fill="#dbeafe", outline="#355c8a", width=2)
        draw.text((x + 50, y + 46), number, font=number_font, fill="#17365d", anchor="mm")

        for label, value, label_y in (("FROM", giver, y + 88), ("TO", recipient, y + 220)):
            label_xy, value_xy = (x + 30, label_y), (x + 30, label_y + 34)
            draw.text(label_xy, label, font=label_font, fill="#455468")
            draw.text(value_xy, value, font=name_font, fill="#18212b")
            text_fields.extend((
                {"x": label_xy[0], "y": label_xy[1], "text": label, "size": 22, "fill": "#455468"},
                {"x": value_xy[0], "y": value_xy[1], "text": value, "size": 32, "fill": "#18212b"},
            ))
        tags.append({"number": index + 1, "from": giver, "to": recipient})

    filename = f"gift-tags-{scene_id}.png"
    image.save(ROOT / filename)
    return {
        "id": scene_id, "image": filename, "tags": tags, "text_fields": text_fields,
        "expected": "None", "prompt": PROMPT, "reworded": REWORDED,
    }


def main() -> None:
    """Generate the four controlled layouts and manifest."""

    scenes = [render(chr(ord("a") + index), assignment) for index, assignment in enumerate(ASSIGNMENTS)]
    (ROOT / "manifest.json").write_text(json.dumps(scenes, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
