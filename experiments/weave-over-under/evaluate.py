"""Run stateless Gemini image-and-prompt trials and append raw results as JSONL."""

from __future__ import annotations

import argparse
import base64
import json
import os
import re
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


ROOT = Path(__file__).resolve().parent
API_ROOT = "https://generativelanguage.googleapis.com/v1beta/models"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--runs", type=int, default=1, help="Independent calls per scene.")
    parser.add_argument("--candidate", default="all", help="Scene ID or 'all'.")
    parser.add_argument("--reworded", action="store_true", help="Use the equivalent prompt wording.")
    parser.add_argument("--model", default="gemini-3.5-flash-lite")
    parser.add_argument("--delay", type=float, default=5.0, help="Seconds between API requests.")
    return parser


def request_answer(api_key: str, model: str, prompt: str, image_path: Path) -> dict[str, object]:
    encoded_image = base64.b64encode(image_path.read_bytes()).decode("ascii")
    payload = {
        "contents": [{"role": "user", "parts": [
            {"text": prompt},
            {"inlineData": {"mimeType": "image/png", "data": encoded_image}},
        ]}],
        "generationConfig": {"temperature": 1.0},
    }
    request = Request(
        f"{API_ROOT}/{model}:generateContent",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json", "x-goog-api-key": api_key},
        method="POST",
    )
    with urlopen(request, timeout=150) as response:
        return json.loads(response.read().decode("utf-8"))


def extract_text(response: dict[str, object]) -> str:
    candidates = response.get("candidates") or []
    if not candidates:
        return ""
    parts = candidates[0].get("content", {}).get("parts", [])
    return "".join(part.get("text", "") for part in parts if not part.get("thought")).strip()


def score_numeric_answer(answer: str, expected: int) -> bool:
    normalized = re.sub(r"[\s*`]+", "", answer)
    return normalized == str(expected)


def main() -> None:
    args = build_parser().parse_args()
    if args.runs < 1 or args.delay < 0:
        raise SystemExit("--runs must be positive and --delay cannot be negative.")
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise SystemExit("GEMINI_API_KEY is not configured in the process environment.")

    scenes = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    if args.candidate != "all":
        scenes = [scene for scene in scenes if scene["id"] == args.candidate]
        if not scenes:
            raise SystemExit(f"Unknown candidate: {args.candidate}")

    result_path = ROOT / "results.jsonl"
    for run_number in range(1, args.runs + 1):
        for scene in scenes:
            prompt = scene["reworded"] if args.reworded else scene["prompt"]
            record: dict[str, object] = {
                "timestamp_utc": datetime.now(timezone.utc).isoformat(),
                "candidate": scene["id"],
                "run": run_number,
                "prompt": prompt,
                "model_requested": args.model,
                "temperature": 1.0,
                "expected": scene["expected"],
            }
            try:
                response = request_answer(api_key, args.model, prompt, ROOT / scene["image"])
                answer = extract_text(response)
                model_version = response.get("modelVersion")
                candidates = response.get("candidates") or []
                record.update({
                    "model": model_version,
                    "response": answer,
                    "finish_reason": candidates[0].get("finishReason") if candidates else None,
                    "exact_match": score_numeric_answer(answer, int(scene["expected"])),
                    "usage": response.get("usageMetadata"),
                    "service_error": False,
                })
                print(f"{scene['id']} run {run_number}: {answer!r}; expected {scene['expected']}")
            except HTTPError as error:
                record.update({"service_error": True, "http_status": error.code})
                print(f"{scene['id']} run {run_number}: API returned HTTP {error.code}")
            except (TimeoutError, URLError, OSError) as error:
                record.update({"service_error": True, "error_type": type(error).__name__})
                print(f"{scene['id']} run {run_number}: service request failed ({type(error).__name__})")
            with result_path.open("a", encoding="utf-8") as result_file:
                result_file.write(json.dumps(record, ensure_ascii=False) + "\n")
            if args.delay:
                time.sleep(args.delay)


if __name__ == "__main__":
    main()
