"""Create simple, reproducible clothesline scenes for a visual reasoning pilot."""

import json
from pathlib import Path

from PIL import Image, ImageDraw


ROOT = Path(__file__).resolve().parent
SIZE = (1600, 800)
PEG_COLORS = {"R": "#cb343b", "B": "#2469ad"}
CASES = {
    "a": ["RR", "RB", "BB", "BR", "RR", "BR", "RB", "RR", "BB", "RB"],
    "b": ["BR", "RR", "RB", "RR", "BB", "RR", "BR", "RR", "RB", "BB"],
    "c": ["BB", "RB", "BR", "RR", "RB", "BB", "RR", "BR", "RB", "BB"],
    "d": ["RR", "BR", "RR", "RB", "RR", "BB", "RR", "BR", "RR", "RB"],
}
PROMPT = ("Each towel stays on the line if at least one of its two pegs remains. "
          "If all the red pegs are removed, how many towels fall? Answer with a number only.")
REWORDED = ("A towel needs only one peg to stay hanging. If every red peg is taken away, "
            "how many of these towels will no longer be held up? Give only the number.")


def render(case_id: str, pairs: list[str]) -> dict:
    image = Image.new("RGB", SIZE, "#faf8f3")
    draw = ImageDraw.Draw(image)
    for row in range(2):
        y = 95 + row * 335
        draw.line((35, y + 15, 1565, y + 15), fill="#5a554c", width=6)
        for column in range(5):
            x = 70 + column * 305
            draw.rounded_rectangle((x, y, x + 230, y + 245), radius=9,
                                   fill="#e8d9c3", outline="#675f55", width=3)
            draw.line((x + 12, y + 220, x + 218, y + 220), fill="#c5b59f", width=3)
            for offset, peg in zip((45, 185), pairs[row * 5 + column]):
                px = x + offset
                draw.rounded_rectangle((px - 15, y - 22, px + 15, y + 48), radius=7,
                                       fill=PEG_COLORS[peg], outline="#333333", width=3)
                draw.line((px, y - 12, px, y + 31), fill="#ffffff", width=3)
    filename = f"laundry-{case_id}.png"
    image.save(ROOT / filename)
    return {"id": case_id, "image": filename, "pairs": pairs,
            "expected": sum(pair == "RR" for pair in pairs),
            "prompt": PROMPT, "reworded": REWORDED}


def main() -> None:
    scenes = [render(case_id, pairs) for case_id, pairs in CASES.items()]
    (ROOT / "manifest.json").write_text(json.dumps(scenes, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
