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
| Gemini 3.8 Flash, low thinking | A | Not tested | 0/1 |
| Gemini 3.8 Flash, low thinking | C | Not tested | 0/1 |

For the alternative wording, all six C responses were `1`; A responses were `2` four times and `3` twice. The contrast with the original wording is a major limitation. Low thinking is not equivalent to the high-effort setting used by the HFE leaderboard, and the small stronger-model sample cannot establish its failure rate.

## Preliminary originality review

Compared both exact prompts against all 112 prompts in the [public HFE split](https://www.kaggle.com/datasets/deepmind/hfe-public). The CSV retrieved from a [public mirror](https://huggingface.co/datasets/nielsr/hfe-public) has SHA-256 `1f474f4ae917a7e474323d945002774b07ba3cc8fb8560fed69727d8c51630fd`, matching the previously inspected Kaggle file; neither exact prompt occurs. Public HFE Task 362 asks about words rotated 180 degrees, but asks for the resulting word or valid words rather than counting upside-down product labels. This comparison does not constitute a complete semantic review of all public images.

Outside HFE, [RotBench](https://aclanthology.org/2026.eacl-long.259/) studies identification of whole-image rotation, and rotated text is discussed in the [VisionArena supplement](https://openaccess.thecvf.com/content/CVPR2025/supplemental/Chou_VisionArena_230k_Real_CVPR_2025_supplemental.pdf#page=8). Targeted searches did not find this exact jar-label counting question. Orientation recognition is nevertheless established, and neither limited searching nor the public split can exclude private HFE tasks or other submissions.

## Reproduction

On Windows with Python, Pillow, and Arial Bold, run `python experiments/inverted-labels/generate.py` and `python experiments/inverted-labels/test.py`. The PowerShell evaluator reads `GEMINI_API_KEY` and makes real requests subject to project tier and quotas. Check the tier before running; free-tier terms may allow submitted content to be used to improve products.
