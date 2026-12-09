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

Variant A's six alternative-prompt responses were all `6`. This shows a reproducible error for that input on this model; the results also demonstrate strong sensitivity to wording and layout, and do not establish cross-provider or frontier-model failures. A separate Gemini `gemini-3.6-flash` check answered variant A correctly in all six completed alternative-prompt trials (6/6); some batch attempts were interrupted by HTTP 503. These results do not establish the model's overall error rate. `results.jsonl` preserves raw outputs and timestamps. Some correct responses include an explanation followed by the correct final number, so the evaluator's `exact_match` field flags them as format failures; the table grades the final answer semantically instead. All included responses ended with `STOP`. The original A series has seven samples because a retry after an interrupted batch repeated A; no completed responses were discarded.

The API returned HTTP 503 and then HTTP 429 during earlier batches; those are operational failures, not model-answer errors. Calls were resumed with five-second spacing after the rate-limit dashboard indicated a requests-per-minute constraint. Two Gemini 3.8 Flash default-thinking attempts ended without completed responses; they are not scored trials. Two subsequent low-thinking trials returned the correct answer `5` (2/2); that configuration differs from the HFE leaderboard's high-effort setup. Six additional `gemini-3.6-flash` trials on variant D using its original prompt all returned the correct answer `4` (6/6). Neither set supports a cross-model failure claim. Free-tier requests can be used to improve Google products according to its current terms.

## Larger set pilot

Four additional layouts with 15 envelopes each were generated to investigate whether a larger but still potentially manageable set changes the model behavior. Gemini 3.6 Flash answered all four initial alternative-prompt trials correctly (one trial per layout): H `8`, I `7`, J `9`, and K `6`. The keys were also verified against the rendered image pixels. These are screening results, not repeated reliability estimates, and the larger layout's human completion time has not been measured. Inputs, generator, and raw responses are stored in `larger-set/`.

## Additional independent layouts

Three newly generated arrangements E, F, and G each have exactly five envelopes with different-colored stamps. The original candidate wording above was used in separate Gemini 3.5 Flash-Lite requests. E produced `6` in all 6 trials; F produced `6, 5, 5, 5, 6, 5` (2 errors out of 6); G produced `5` in its one screening trial. These results extend the observed failure to a second arrangement but also demonstrate that not all arrangements fail. All three images were visually inspected and their keys independently verified against pixels. The layouts, generation code, and timestamped raw responses are in `heldout-layouts/`. They were created after the first set of results and should not be treated as a blinded or representative evaluation.

## Originality and limitations

The 112 public HFE prompt texts were checked for exact matches to both phrasings; none matched. Searching for envelopes, stamps, color pairs, and same/different colors did not identify a corresponding public HFE prompt. An earlier contact-sheet inspection covered all 65 public image files, but it was a scaled visual review, not an exhaustive semantic comparison. Task 18's conditional object-counting examples and Task 208's visual color-identification examples are related but ask different questions.

Outside HFE, [ColorBench](https://edwardbenson.com/benchmarks/colorbench) evaluates whether color pairs match, and [SPHINX](https://openaccess.thecvf.com/content/CVPR2026F/supplemental/Alam_SPHINX_A_Synthetic_CVPRF_2026_supplemental.pdf#page=7) includes counting corresponding cells with different colors across two boards. These share components of the task but are not the same envelope prompt. No exact external equivalent was located in the targeted searches; that is not proof of uniqueness. Generic matching and conditional counting are common, and the private HFE holdout and other submissions were not examined.

## Next steps

- Test the candidate with four independent adults using the blind materials in `human-study/`, and record times and answers. The user has agreed to conduct this test; no human results have yet been received.
- Repeat the candidate on other frontier models and additional comparable variants when available; the alternative wording succeeded in the two samples for C and D.
- Review competition rules and originality evidence before selecting a final task. Do not claim guaranteed eligibility or submit automatically.

## Reproduction

Run `generate.ps1` to render the images and manifest, and `test.ps1` to check rendered colors and the participant package. `evaluate.ps1` reads `GEMINI_API_KEY` from the user or process environment, makes real API calls, and appends JSON lines to `results.jsonl`. Verify project tier and rate limits before running. Example: `powershell -NoProfile -File experiments/stamp-pairs/evaluate.ps1 -Candidate a -Runs 1 -Reworded`. This file is not a substitute for human rating or an independent external duplicate review.
