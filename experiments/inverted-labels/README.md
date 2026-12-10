# Inverted jar labels pilot

## Status

This is an exploratory candidate, not ready to submit. The alternative wording produces repeated errors on Gemini 3.5 Flash-Lite for two layouts, but the original wording succeeds on the repeatedly tested layout and a stronger model has answered each of the two layouts correctly once. No independent human trials have been conducted. These results do not establish failures across frontier models or across prompt rewordings.

## Task and verification

Each image shows ten upright jars with HONEY labels, some rotated 180 degrees. The original prompt is “All the jars are upright. How many of their HONEY labels are upside down? Answer with a number only.” The alternate is “Count the labels that are upside down on the upright jars. Give only the number.” The answers for A, B, C and D are 4, 3, 5 and 2. Images A and C were inspected visually. The pixel verifier classifies each label using separately rendered upright and rotated text templates and checks each position and count against the manifest. It does not measure independent human clarity or solve time.

## Model results

Stateless single-turn requests used one image, temperature 1.0, no tools and no answer key. All completed responses ended normally. Exact responses, model versions, prompts and usage are recorded in `results.jsonl`.

| Model | Layout | Original errors | Alternate errors |
|---|---|---:|---:|
| Gemini 3.5 Flash-Lite | A | 0/1 | 6/6 |
| Gemini 3.5 Flash-Lite | B | 0/1 | 0/1 |
| Gemini 3.5 Flash-Lite | C | 0/6 | 6/6 |
| Gemini 3.5 Flash-Lite | D | 0/1 | 0/1 |
| Gemini 3.6 Flash, default thinking | C | Not tested | 0/2 |
| Gemini 3.8 Flash, low thinking | A | Not tested | 0/1 |
| Gemini 3.8 Flash, low thinking | C | Not tested | 0/1 |

For the alternative wording, all six C responses were `1`; A responses were `2` four times and `3` twice. The contrast with the original wording is a major limitation. Low thinking is not equivalent to the high-effort setting used by the HFE leaderboard, and the small stronger-model sample cannot establish its failure rate.

### Controlled wording follow-up

On layout C, three Gemini 3.5 Flash-Lite requests using the original prompt with only `HONEY` removed all returned `5` (0/3 errors). Three requests using the alternative prompt with only `HONEY` added returned `3`, `6`, and `6` (3/3 errors). All were independent requests with the same image and evaluation settings. This small exploratory comparison does not isolate which remaining wording difference matters, but it does not support the hypothesis that including the word `HONEY` alone explains the original-versus-alternative contrast.

Three further phrasings were screened on layout C, three requests each. “How many jars have upside-down labels? Answer with a number only.” had 0/3 errors; “Count the upside-down labels. Give only the number.” had 0/3; and “How many of the labels are upside down? Answer with a number only.” had 1/3 (one response `6`, two `5`). These results strengthen the evidence of prompt sensitivity rather than demonstrating a robust failure across equivalent phrasings.

Newly generated product names, colors, and inverted positions are evaluated in [`surface-variants/`](surface-variants/README.md). The COCOA image produced 5/6 errors for the earlier problematic wording but 0/3 for another wording. These variants were generated after seeing the first results and do not constitute a blinded sample.

An attempted batch of further Gemini 3.8 Flash low-thinking requests returned HTTP 429 before any completed answer. A separate Gemini 3.6 Flash follow-up completed one additional correct response and then returned HTTP 429, leaving two correct responses in total for that model and wording. These are operational limits, not model-answer errors; no further attempts were made in either batch.

## Preliminary originality review

Compared both exact prompts against all 112 prompts in the [public HFE split](https://www.kaggle.com/datasets/deepmind/hfe-public). The CSV retrieved from a [public mirror](https://huggingface.co/datasets/nielsr/hfe-public) has SHA-256 `1f474f4ae917a7e474323d945002774b07ba3cc8fb8560fed69727d8c51630fd`, matching the previously inspected Kaggle file; neither exact prompt occurs. Public HFE Task 362 asks about words rotated 180 degrees, but asks for the resulting word or valid words rather than counting upside-down product labels. This comparison does not constitute a complete semantic review of all public images.

Five selected public images were visually reviewed in a contact sheet: `5d65853b52607ec5_0.png` and `f35d8beae7fb3875_0.png` (Task 208, colored text), `5db2c34e7d187c18_0.png` (Task 230, matching letters), `a072b8c444f492f2_0.png` (Task 61, number-to-letter chart), and `bd75527dafa6bea2_0.png` (Task 442, numbered jars). They show related text or jar imagery but no matching upside-down-label count. This targeted visual review is not an exhaustive comparison of the full split.

Outside HFE, [RotBench](https://aclanthology.org/2026.eacl-long.259/) studies identification of whole-image rotation, and rotated text is discussed in the [VisionArena supplement](https://openaccess.thecvf.com/content/CVPR2025/supplemental/Chou_VisionArena_230k_Real_CVPR_2025_supplemental.pdf#page=8). Targeted searches did not find this exact jar-label counting question. Orientation recognition is nevertheless established, and neither limited searching nor the public split can exclude private HFE tasks or other submissions.

## Reproduction

On Windows with Python, Pillow, and Arial Bold, run `python experiments/inverted-labels/generate.py` and `python experiments/inverted-labels/test.py`. The PowerShell evaluator reads `GEMINI_API_KEY` and makes real requests subject to project tier and quotas; `-PromptOverride` selects a supplied prompt and takes precedence over `-Reworded`. Check the tier before running; free-tier terms may allow submitted content to be used to improve products.
