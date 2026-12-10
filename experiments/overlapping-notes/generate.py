"""Render note-overlap pilots and record their known layer order."""

import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parent
SIZE = (1100, 740)
BOXES = [(80, 90), (260, 130), (440, 90), (620, 130), (700, 275), (740, 420)]
WIDTH, HEIGHT = 240, 190
COLORS = ["#ffe38a", "#f3b5b3", "#b8dbb7", "#b3d8eb", "#d5c4e9", "#f7cba0"]
CASES = [
    ("a", "DCFAEB", False),
    ("b", "CEADBF", True),
    ("c", "FCBDEA", False),
    ("d", "DFEACB", True),
]
PROMPT = "These labeled notes were placed one at a time and never moved. Which note was placed last? Answer with its letter only."
REWORDED = "Which letter is on the note that was put down most recently? The notes were laid down one by one and not moved. Give only the letter."


def render(case_id: str, labels: str, reverse: bool) -> dict:
    image = Image.new("RGB", SIZE, "#f8f7f2")
    draw = ImageDraw.Draw(image)
    font = ImageFont.truetype("arialbd.ttf", 52)
    order = list(range(len(BOXES)))
    if reverse:
        order.reverse()
    for index in order:
        x, y = BOXES[index]
        draw.rectangle((x, y, x + WIDTH, y + HEIGHT), fill=COLORS[index], outline="#292929", width=3)
        draw.text((x + WIDTH // 2, y + HEIGHT // 2), labels[index], fill="#202020", font=font, anchor="mm")
    filename = f"notes-{case_id}.png"
    image.save(ROOT / filename)
    return {
        "id": case_id,
        "image": filename,
        "labels": labels,
        "order": order,
        "expected": labels[order[-1]],
        "prompt": PROMPT,
        "reworded": REWORDED,
    }


def main() -> None:
    scenes = [render(*case) for case in CASES]
    (ROOT / "manifest.json").write_text(json.dumps(scenes, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
