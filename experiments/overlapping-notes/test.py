"""Infer each visible overlap from pixels and verify the unique top note."""

import json
from pathlib import Path

from PIL import Image


ROOT = Path(__file__).resolve().parent
COLORS = [(255, 227, 138), (243, 181, 179), (184, 219, 183),
          (179, 216, 235), (213, 196, 233), (247, 203, 160)]
OVERLAPS = [(290, 200), (470, 200), (650, 200), (780, 300), (800, 445)]


def verify(scene: dict) -> None:
    with Image.open(ROOT / scene["image"]) as image:
        assert image.size == (1100, 740)
        above = set()
        covered = set()
        for index, point in enumerate(OVERLAPS):
            color = image.getpixel(point)
            assert color in (COLORS[index], COLORS[index + 1]), (scene["id"], point, color)
            top = index if color == COLORS[index] else index + 1
            bottom = index + 1 if top == index else index
            above.add(top)
            covered.add(bottom)
        topmost = above - covered
        assert len(topmost) == 1, (scene["id"], topmost)
        answer = scene["labels"][topmost.pop()]
        assert answer == scene["expected"], (scene["id"], answer, scene["expected"])
        print(f"PASS {scene['id']}: {answer}")


if __name__ == "__main__":
    for item in json.loads((ROOT / "manifest.json").read_text(encoding="utf-8")):
        verify(item)
