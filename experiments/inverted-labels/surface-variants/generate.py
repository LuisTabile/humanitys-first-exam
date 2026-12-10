"""Create new product-label surfaces for an orientation follow-up."""

import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parent
CASES = {
    "e": ("APPLE", "#b8d8a8", [0, 2, 5, 7]),
    "f": ("COCOA", "#cba88c", [1, 3, 4, 6, 9]),
    "g": ("OLIVE", "#c8d6a5", [0, 3, 8]),
    "h": ("LEMON", "#f5e39e", [1, 2, 4, 5, 7, 8]),
}
PROMPT = "Count the labels that are upside down on the upright jars. Give only the number."
REWORDED = "How many jars have upside-down labels? Answer with a number only."


def label_image(word: str, inverted: bool) -> Image.Image:
    label = Image.new("RGB", (210, 80), "#fffcef")
    draw = ImageDraw.Draw(label)
    draw.rectangle((0, 0, 209, 79), outline="#4c443b", width=3)
    draw.text((105, 39), word, fill="#241c14",
              font=ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 42), anchor="mm")
    return label.transpose(Image.Transpose.ROTATE_180) if inverted else label


def render(case_id: str, word: str, color: str, inverted: list[int]) -> dict:
    image = Image.new("RGB", (1600, 900), "#f6f6f1")
    draw = ImageDraw.Draw(image)
    for index in range(10):
        x, y = 65 + (index % 5) * 305, 70 + (index // 5) * 400
        draw.rounded_rectangle((x + 12, y + 50, x + 250, y + 300), radius=25,
                               fill=color, outline="#5e4d33", width=4)
        draw.rounded_rectangle((x + 30, y + 15, x + 232, y + 72), radius=8,
                               fill="#7d5737", outline="#4e3b29", width=4)
        image.paste(label_image(word, index in inverted), (x + 26, y + 135))
    filename = f"jars-{case_id}.png"
    image.save(ROOT / filename)
    return {"id": case_id, "image": filename, "word": word, "inverted": inverted,
            "expected": len(inverted), "prompt": PROMPT, "reworded": REWORDED}


def main() -> None:
    scenes = [render(case_id, *settings) for case_id, settings in CASES.items()]
    (ROOT / "manifest.json").write_text(json.dumps(scenes, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
