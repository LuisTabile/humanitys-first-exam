# Envelope stamp-pair pilot

## Candidate and answer

Variant A uses `envelopes-a.png` and the prompt: **Count the envelopes whose two stamps are not the same color. Give only the number.** The answer is **5**: envelopes 1 and 5 in the top row, and 1, 2, and 5 in the bottom row. The picture has ten envelopes with exactly two stamps each, using four distinct colors. The scene manifest and the pixels in all four PNGs were independently checked against the four reference totals.

## Gemini evaluation

On 2026-12-09, Gemini `gemini-3.5-flash-lite` was given isolated single-turn requests with image and prompt only, no tools or answer key, at temperature 1.0. The original question was “How many envelopes have two stamps of different colors? Answer with a number only.” The alternative question is the candidate prompt above.

| Variant | Key | Original errors | Alternative errors |
|---|---:|---:|---:|
| A | 5 | 2/7 | 6/6 |
| B | 6 | 0/6 | 0/2 |
| C | 7 | 4/6 | 0/2 |
| D | 4 | 5/6 | 0/2 |

Variant A's six alternative-prompt responses were all `6`. This shows a reproducible error for that input on this model; the results also demonstrate strong sensitivity to wording and layout, and do not establish cross-provider or frontier-model failures. A separate Gemini `gemini-3.6-flash` check answered variant A correctly in all three completed alternative-prompt trials (3/3); attempts to collect more were interrupted by HTTP 503. These results do not establish the model's overall error rate. `results.jsonl` preserves raw outputs and timestamps. Some correct responses include an explanation followed by the correct final number, so the evaluator's `exact_match` field flags them as format failures; the table grades the final answer semantically instead. All included responses ended with `STOP`. The original A series has seven samples because a retry after an interrupted batch repeated A; no completed responses were discarded.

The API returned HTTP 503 and then HTTP 429 during earlier batches; those are operational failures, not model-answer errors. Calls were resumed with five-second spacing after the rate-limit dashboard indicated a requests-per-minute constraint. A later Gemini 3.8 Flash attempt ended without a completed response; it is not a scored trial. Free-tier requests can be used to improve Google products according to its current terms.

## Originality and limitations

The 112 public HFE prompt texts were checked for exact matches to both phrasings; none matched. Searching for envelopes, stamps, color pairs, and same/different colors did not identify a corresponding public HFE prompt. An earlier contact-sheet inspection covered all 65 public image files, but it was a scaled visual review, not an exhaustive semantic comparison. Task 18's conditional object-counting examples and Task 208's visual color-identification examples are related but ask different questions.

Outside HFE, [ColorBench](https://edwardbenson.com/benchmarks/colorbench) evaluates whether color pairs match, and [SPHINX](https://openaccess.thecvf.com/content/CVPR2026F/supplemental/Alam_SPHINX_A_Synthetic_CVPRF_2026_supplemental.pdf#page=7) includes counting corresponding cells with different colors across two boards. These share components of the task but are not the same envelope prompt. No exact external equivalent was located in the targeted searches; that is not proof of uniqueness. Generic matching and conditional counting are common, and the private HFE holdout and other submissions were not examined.

## Next steps

- Test the candidate with four independent adults using the blind materials in `human-study/`, and record times and answers. No human study has yet been performed.
- Repeat the candidate on other frontier models and additional comparable variants when available; the alternative wording succeeded in the two samples for C and D.
- Review competition rules and originality evidence before selecting a final task. Do not claim guaranteed eligibility or submit automatically.

## Reproduction

Run `generate.ps1` to render the images and manifest, and `test.ps1` to check rendered colors and the participant package. `evaluate.ps1` reads `GEMINI_API_KEY` from the user or process environment, makes real API calls, and appends JSON lines to `results.jsonl`. Verify project tier and rate limits before running. Example: `powershell -NoProfile -File experiments/stamp-pairs/evaluate.ps1 -Candidate a -Runs 1 -Reworded`. This file is not a substitute for human rating or an independent external duplicate review.
