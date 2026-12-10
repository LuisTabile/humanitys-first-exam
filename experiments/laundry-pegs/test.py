"""Count red peg pairs directly in the PNG, independently of scene definitions."""

import json
from pathlib import Path

from PIL import Image


ROOT = Path(__file__).resolve().parent
RED = (203, 52, 59)
BLUE = (36, 105, 173)


def verify(scene: dict) -> None:
    with Image.open(ROOT / scene["image"]) as image:
        assert image.size == (1600, 800)
        found = 0
        for row in range(2):
            for column in range(5):
                x, y = 70 + column * 305, 95 + row * 335
                colors = [image.getpixel((x + offset + 7, y + 8)) for offset in (45, 185)]
                assert all(color in (RED, BLUE) for color in colors), (scene["id"], colors)
                found += colors == [RED, RED]
        assert found == scene["expected"], (scene["id"], found, scene["expected"])
        print(f"PASS {scene['id']}: {found}")


if __name__ == "__main__":
    for item in json.loads((ROOT / "manifest.json").read_text(encoding="utf-8")):
        verify(item)
