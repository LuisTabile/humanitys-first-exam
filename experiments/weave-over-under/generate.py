"""Generate controlled woven-mat diagrams for an over-under counting task."""

from __future__ import annotations

import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parent
IMAGE_SIZE = (1440, 1180)
ROWS = 7
COLUMNS = 8
GRID_ORIGIN = (250, 210)
GRID_STEP = (135, 130)
THREAD_WIDTH = 34
BACKGROUND = (248, 246, 238)
RED = (194, 48, 53)
BLUE = (43, 100, 158)
EDGE = (39, 44, 49)
CASES = {
    "a": ["RBRRBRBR", "BRRBBRBR", "RRBRBRBB", "BRBRRBRB", "RBBRBRRB", "RBRBBRBR", "BBRBRRBR"],
    "b": ["BRRBRRBB", "RBBRBRBR", "BRBRBBRR", "RRBBRBRB", "BBRBRRBR", "BBRBRBBR", "RBRRBBRB"],
    "c": ["RBBRBRBR", "BRBRRBBR", "RBRBBRBR", "BBRRBRRB", "BRRBRBRB", "RBBRBRRB", "RRRRBRRB"],
    "d": ["BRBRBBBB", "RBRBBRBR", "BBRBRRBR", "BRRBRBBR", "RBRRBBRB", "BBRRBRBR", "RBRBRRBB"],
}
PROMPT = (
    "At each crossing in this woven mat, one strand passes over the other. "
    "How many crossings show the red strand passing over the blue strand? "
    "Answer with a number only."
)
REWORDED = (
    "Count the intersections where the red thread is visibly on top of the blue thread. "
    "Give only the total number."
)


def load_font(size: int, *, bold: bool = False) -> ImageFont.FreeTypeFont:
    candidates = ["arialbd.ttf", "DejaVuSans-Bold.ttf"] if bold else ["arial.ttf", "DejaVuSans.ttf"]
    for name in candidates:
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default()


def crossing_point(row: int, column: int) -> tuple[int, int]:
    return (
        GRID_ORIGIN[0] + column * GRID_STEP[0],
        GRID_ORIGIN[1] + row * GRID_STEP[1],
    )


def render(case_id: str, rows: list[str]) -> dict[str, object]:
    if len(rows) != ROWS or any(len(row) != COLUMNS for row in rows):
        raise ValueError(f"Case {case_id} must be a {ROWS} by {COLUMNS} crossing matrix.")
    if any(cell not in "RB" for row in rows for cell in row):
        raise ValueError(f"Case {case_id} contains an unknown over-strand code.")

    image = Image.new("RGB", IMAGE_SIZE, BACKGROUND)
    draw = ImageDraw.Draw(image)
    horizontal_y = [GRID_ORIGIN[1] + row * GRID_STEP[1] for row in range(ROWS)]
    vertical_x = [GRID_ORIGIN[0] + column * GRID_STEP[0] for column in range(COLUMNS)]
    half = THREAD_WIDTH // 2
    pad = 4

    # Draw the complete base grid first so each crossing can mask only its lower strand.
    for x in vertical_x:
        draw.line((x, horizontal_y[0], x, horizontal_y[-1]), fill=EDGE, width=THREAD_WIDTH + 6)
        draw.line((x, horizontal_y[0], x, horizontal_y[-1]), fill=BLUE, width=THREAD_WIDTH)
    for y in horizontal_y:
        draw.line((vertical_x[0], y, vertical_x[-1], y), fill=EDGE, width=THREAD_WIDTH + 6)
        draw.line((vertical_x[0], y, vertical_x[-1], y), fill=RED, width=THREAD_WIDTH)

    for row_index, row in enumerate(rows):
        for column_index, over in enumerate(row):
            x, y = crossing_point(row_index, column_index)
            if over == "R":
                draw.rectangle((x - half - pad, y - half - pad, x + half + pad, y + half + pad), fill=BACKGROUND)
                draw.line((x, y - half - pad, x, y + half + pad), fill=EDGE, width=THREAD_WIDTH + 6)
                draw.line((x, y - half - pad, x, y + half + pad), fill=BLUE, width=THREAD_WIDTH)
                draw.line((x - half - pad, y, x + half + pad, y), fill=EDGE, width=THREAD_WIDTH + 6)
                draw.line((x - half - pad, y, x + half + pad, y), fill=RED, width=THREAD_WIDTH)
            else:
                draw.rectangle((x - half - pad, y - half - pad, x + half + pad, y + half + pad), fill=BACKGROUND)
                draw.line((x - half - pad, y, x + half + pad, y), fill=EDGE, width=THREAD_WIDTH + 6)
                draw.line((x - half - pad, y, x + half + pad, y), fill=RED, width=THREAD_WIDTH)
                draw.line((x, y - half - pad, x, y + half + pad), fill=EDGE, width=THREAD_WIDTH + 6)
                draw.line((x, y - half - pad, x, y + half + pad), fill=BLUE, width=THREAD_WIDTH)

    font = load_font(36, bold=True)
    for row_index, y in enumerate(horizontal_y):
        draw.text((85, y), str(row_index + 1), fill=(35, 38, 42), font=font, anchor="mm")
    draw.text((720, 75), "WOVEN MAT", fill=(35, 38, 42), font=load_font(44, bold=True), anchor="mm")

    filename = f"weave-{case_id}.png"
    image.save(ROOT / filename)
    expected = sum(cell == "R" for row in rows for cell in row)
    return {
        "id": case_id,
        "image": filename,
        "rows": rows,
        "expected": expected,
        "prompt": PROMPT,
        "reworded": REWORDED,
        "row_count": ROWS,
        "column_count": COLUMNS,
        "crossings": [
            {"row": row_index + 1, "column": column_index + 1,
             "x": crossing_point(row_index, column_index)[0],
             "y": crossing_point(row_index, column_index)[1], "over": over}
            for row_index, row in enumerate(rows)
            for column_index, over in enumerate(row)
        ],
    }


def main() -> None:
    scenes = [render(case_id, rows) for case_id, rows in CASES.items()]
    (ROOT / "manifest.json").write_text(json.dumps(scenes, indent=2) + "\n", encoding="utf-8")
    print(f"Generated {len(scenes)} woven-mat variants in {ROOT}.")


if __name__ == "__main__":
    main()
