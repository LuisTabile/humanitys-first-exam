"""Render cups and spoons on separated place mats."""

import json
from pathlib import Path

from PIL import Image, ImageDraw


ROOT = Path(__file__).resolve().parent
CASES = {
    "a": ["LL", "LR", "RR", "RL", "LL", "RL", "LR", "RR"],
    "b": ["RL", "RR", "LL", "LR", "RR", "LL", "RR", "LR"],
    "c": ["LL", "RL", "LR", "RR", "RL", "LR", "LL", "RL"],
    "d": ["LR", "RL", "RR", "LR", "RL", "LL", "RL", "LR"],
}
PROMPT = "In how many place settings is the spoon on the same side of the cup as its handle? Answer with a number only."
REWORDED = "Count the cups whose spoon is on the same side as the cup handle. Give only the number."


def render(case_id: str, pairs: list[str]) -> dict:
    image = Image.new("RGB", (1600, 850), "#f5f3ed")
    draw = ImageDraw.Draw(image)
    for index, (handle, spoon) in enumerate(pairs):
        cx = 205 + (index % 4) * 390
        cy = 210 + (index // 4) * 400
        draw.rounded_rectangle((cx - 180, cy - 165, cx + 180, cy + 165), radius=18,
                               fill="#f0e4d2", outline="#c8b69d", width=3)
        if handle == "L":
            handle_box = (cx - 100, cy - 35, cx - 45, cy + 35)
        else:
            handle_box = (cx + 45, cy - 35, cx + 100, cy + 35)
        draw.ellipse(handle_box, outline="#704328", width=10)
        draw.ellipse((cx - 62, cy - 62, cx + 62, cy + 62), fill="#fffdfa", outline="#704328", width=8)
        draw.ellipse((cx - 44, cy - 44, cx + 44, cy + 44), fill="#986d4d")
        sx = cx - 135 if spoon == "L" else cx + 135
        draw.ellipse((sx - 13, cy - 72, sx + 13, cy - 26), fill="#5e666b")
        draw.rounded_rectangle((sx - 4, cy - 34, sx + 4, cy + 72), radius=4, fill="#5e666b")
    filename = f"settings-{case_id}.png"
    image.save(ROOT / filename)
    return {"id": case_id, "image": filename, "pairs": pairs,
            "expected": sum(pair[0] == pair[1] for pair in pairs),
            "prompt": PROMPT, "reworded": REWORDED}


def main() -> None:
    scenes = [render(case_id, pairs) for case_id, pairs in CASES.items()]
    (ROOT / "manifest.json").write_text(json.dumps(scenes, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
