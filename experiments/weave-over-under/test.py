"""Verify the weave manifest and the over-strand color at every rendered crossing."""

from __future__ import annotations

import json
from pathlib import Path

from PIL import Image


ROOT = Path(__file__).resolve().parent
RED = (194, 48, 53)
BLUE = (43, 100, 158)


def verify_scene(scene: dict[str, object]) -> None:
    image_path = ROOT / str(scene["image"])
    with Image.open(image_path) as source:
        image = source.convert("RGB")
    assert image.size == (1440, 1180), (scene["id"], image.size)

    rows = scene["rows"]
    crossings = scene["crossings"]
    assert len(rows) == 7 and all(len(row) == 8 for row in rows)
    assert len(crossings) == 56
    red_over = 0
    for crossing in crossings:
        row_index = int(crossing["row"]) - 1
        column_index = int(crossing["column"]) - 1
        expected_over = rows[row_index][column_index]
        assert crossing["over"] == expected_over
        pixel = image.getpixel((int(crossing["x"]), int(crossing["y"])))
        expected_color = RED if expected_over == "R" else BLUE
        assert pixel == expected_color, (
            scene["id"], row_index + 1, column_index + 1, pixel, expected_color
        )
        red_over += expected_over == "R"

    assert red_over == scene["expected"], (scene["id"], red_over, scene["expected"])
    print(f"PASS {scene['id']}: {red_over} red-over crossings across 56 checked points")


def main() -> None:
    scenes = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    assert len(scenes) == 4
    assert len({scene["expected"] for scene in scenes}) == 4
    for scene in scenes:
        verify_scene(scene)


if __name__ == "__main__":
    main()
