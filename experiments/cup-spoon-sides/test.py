"""Infer the handle and spoon side from the rendered image pixels."""

import json
from pathlib import Path

from PIL import Image


ROOT = Path(__file__).resolve().parent
HANDLE = (112, 67, 40)
SPOON = (94, 102, 107)


def verify(scene: dict) -> None:
    with Image.open(ROOT / scene["image"]) as image:
        assert image.size == (1600, 850)
        pairs = []
        for index in range(8):
            cx = 205 + (index % 4) * 390
            cy = 210 + (index // 4) * 400
            handles = [side for side, dx in (("L", -97), ("R", 97))
                       if image.getpixel((cx + dx, cy)) == HANDLE]
            spoons = [side for side, dx in (("L", -135), ("R", 135))
                      if image.getpixel((cx + dx, cy - 50)) == SPOON]
            assert len(handles) == len(spoons) == 1, (scene["id"], index, handles, spoons)
            pairs.append(handles[0] + spoons[0])
        count = sum(pair[0] == pair[1] for pair in pairs)
        assert pairs == scene["pairs"] and count == scene["expected"], (scene["id"], pairs, count)
        print(f"PASS {scene['id']}: {count}")


if __name__ == "__main__":
    scenes = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    for item in scenes:
        verify(item)
    scene_b = next(item for item in scenes if item["id"] == "b")
    participant = ROOT / "human-study" / "participant"
    assert (participant / "settings.png").read_bytes() == (ROOT / scene_b["image"]).read_bytes()
    assert scene_b["reworded"] in (participant / "task.html").read_text(encoding="utf-8")
    print("PASS participant package: layout B and alternate prompt")
