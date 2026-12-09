# Letter-grid pilot

## Candidate

Prompt: **How many F letters are in the grid? Answer with a number only.**

Use `grid-b.png` as the single image. The answer is **16**. Its row-by-row counts are 1, 4, 3, 1, 4, and 3. `grid-a.png`, `grid-c.png`, and `grid-d.png` are controlled layout variants with answers 13, 11, and 15 respectively. All images and answer keys were produced locally from fixed seeds; the answers are also documented in `manifest.json`.

## Results

On 2026-12-09, the Gemini API returned model version `gemini-3.5-flash-lite`. Six independent single-turn calls per image used the original prompt and temperature 1.0. Two further independent calls per image used the reworded prompt “Count the F symbols in the grid. Give only the total as a number.” Each request contained the prompt and image, with no tools, history, or answer key.

| Image | Expected | Original prompt errors | Reworded prompt errors |
|---|---:|---:|---:|
| A | 13 | 1/6 | 2/2 |
| B | 16 | 6/6 | 2/2 |
| C | 11 | 1/6 | 2/2 |
| D | 15 | 6/6 | 2/2 |

For B, all eight responses were 15. For D, the original responses were 14, 14, 14, 13, 13, and 14. The raw, timestamped observations, finish reasons and usage metadata are in `results.jsonl`. Early records without a `prompt` field used the original prompt. The model's final numeric responses were graded by exact equality; all were completed normally. The reworded sample is small. These results are limited to one model, and no claims are made about other models or official Kaggle scores.

## Remaining checks

- Four independent adults must solve the candidate without tools, with answers and times recorded. At least three correct is the stated target.
- All public HFE image files were visually screened at contact-sheet scale and 112 prompts checked for exact duplication. External sources include closely related letter-matrix counting and E/F identification tasks; see `originality-review.md`. The candidate has a significant originality risk.
- The scripts and assets remain local unless explicitly pushed. Publishing a candidate before selection can create a contamination risk.
- The free-tier service may use submitted content to improve its products under Google's terms. This creates possible exposure even though the task was initially local.
- Do not submit the candidate as competition-ready before completing the checks above.

## Reproduction

`generate.ps1` produces the PNGs and manifest. On Windows, run `powershell -NoProfile -File experiments/letter-grid/generate.ps1`. `evaluate.ps1` uses `GEMINI_API_KEY` from the user or process environment and appends to `results.jsonl`; it makes billable or free calls according to the Google project tier, so verify the tier before running. Run with `-Runs 1` for one call per variant and add `-Reworded` for the second phrasing.

Human-study materials are in `human-study/participant/` and `human-study/facilitator/`. Share only the participant folder with participants.
