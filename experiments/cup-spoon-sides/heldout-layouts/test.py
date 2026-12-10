"""Validate new image positions using the parent pixel verifier."""

import importlib.util
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent


def main() -> None:
    spec = importlib.util.spec_from_file_location("cup_pixel_test", ROOT.parent / "test.py")
    verifier = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(verifier)
    verifier.ROOT = ROOT
    scenes = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    assert len(scenes) == 8
    assert [scene["expected"] for scene in scenes] == [2, 3, 4, 5, 6, 3, 4, 5]
    assert len({tuple(scene["pairs"]) for scene in scenes}) == 8
    for scene in scenes:
        verifier.verify(scene)


if __name__ == "__main__":
    main()
