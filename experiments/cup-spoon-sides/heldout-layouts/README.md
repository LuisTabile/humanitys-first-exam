# Fixed-seed layout follow-up

This post-discovery follow-up uses eight layouts E–L generated with fixed seed `17291` and intended matching counts 2, 3, 4, 5, 6, 3, 4, and 5. The layouts and both prompts were fixed before these screening calls. They were nevertheless created after observing failures in the parent experiment, so the set is neither blinded nor a representative sample of everyday images. The parent pixel verifier checks the handle and spoon positions in each rendered image; images E and I were visually inspected. Human agreement and completion times have not been measured.

Each Gemini 3.5 Flash-Lite call was independent and single-turn, at temperature 1.0, with one image and no tools or answer key. The original and alternate prompts are identical to those in the parent experiment. One trial per image and wording yielded the following final numeric answers (explanations ending in the correct number count as correct):

| Layout | Key | Original | Alternate |
|---|---:|---:|---:|
| E | 2 | 3 | 3 |
| F | 3 | 3 | 3 |
| G | 4 | 4 | 3 |
| H | 5 | 5 | 4 |
| I | 6 | 4 | 4 |
| J | 3 | 4 | 4 |
| K | 4 | 6 | 3 |
| L | 5 | 5 | 3 |

The original prompt had 4/8 errors and the alternate had 7/8; four images (E, I, J and K) were wrong under both wordings. These are single trials per image and cannot establish reproducibility for each image or predict performance across all layouts. Exact responses, timestamps, model versions, and settings are in `results.jsonl`. The parent README records repeated tests of earlier layouts and their limitations, including stronger-model performance and prior-art review.

After this screen, layout I was selected for five further Gemini 3.5 Flash-Lite trials per wording. Across the initial and follow-up trials, the original responses were `4, 3, 6, 3, 6, 6` (3/6 errors) and alternate responses were `4, 3, 4, 3, 3, 3` (6/6 errors); the key is `6`. Selection after observing the initial error limits generalization. One Gemini 3.8 Flash low-thinking request with the alternate prompt returned `6` (0/1 errors). The latter is not enough to estimate that model's reliability and differs from the high-effort HFE leaderboard configuration.

On Windows with Python and Pillow, run `python experiments/cup-spoon-sides/heldout-layouts/build.py` and `python experiments/cup-spoon-sides/heldout-layouts/test.py`. The PowerShell evaluator makes real API calls and reads `GEMINI_API_KEY`; verify the configured tier and quotas before use. Free-tier terms may allow submitted content to be used to improve products.
