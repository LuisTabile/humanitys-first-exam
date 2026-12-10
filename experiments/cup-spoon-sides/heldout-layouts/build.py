"""Generate a fixed, post-discovery set of cup and spoon layouts."""

import importlib.util
import json
from pathlib import Path
import random


ROOT = Path(__file__).resolve().parent
PARENT = ROOT.parent
COUNTS = (2, 3, 4, 5, 6, 3, 4, 5)


def load_renderer():
    spec = importlib.util.spec_from_file_location("cup_renderer", PARENT / "generate.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.ROOT = ROOT
    return module


def main() -> None:
    renderer = load_renderer()
    rng = random.Random(17291)
    existing = {tuple(pairs) for pairs in renderer.CASES.values()}
    scenes = []
    for index, count in enumerate(COUNTS):
        while True:
            matching = set(rng.sample(range(8), count))
            handles = [rng.choice("LR") for _ in range(8)]
            pairs = [handle + (handle if i in matching else ("R" if handle == "L" else "L"))
                     for i, handle in enumerate(handles)]
            if tuple(pairs) not in existing:
                existing.add(tuple(pairs))
                break
        scenes.append(renderer.render(chr(ord("e") + index), pairs))
    (ROOT / "manifest.json").write_text(json.dumps(scenes, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
