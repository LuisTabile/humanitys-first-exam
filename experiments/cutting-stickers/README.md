# Cutting-sticker pilot: results and originality review

## Task and validation

The prompt is: “How many blue stickers would be cut by scissors following the black line? Answer with a number only.” Each image shows a paper strip with 20 blue circles, some crossed by a single horizontal line. The four variants change the positions and correct counts. Coordinates are recorded in `manifest.json`. The crossing count was checked from the geometry, and all four images were inspected visually. The line passes through the centers of target circles; all other circles are clearly separated from it.

On 2026-12-09, six independent single-turn Gemini 3.5 Flash-Lite API calls per image used the original prompt, followed by two independent calls per image using the reworded prompt recorded in the manifest. Temperature was 1.0; no tools, answer key, or conversation history were supplied. Answers are scored by exact numeric equality. The raw outputs, model version, timestamps and token usage are in `results.jsonl`.

| Variant | Ground truth | Original prompt errors | Reworded errors |
|---|---:|---:|---:|
| A | 7 | 3/6 | 1/2 |
| B | 9 | 6/6 | 2/2 |
| C | 11 | 6/6 | 2/2 |
| D | 8 | 6/6 | 2/2 |

Thus the failure is repeatedly observed in one model and in several variants; the two reworded trials per image are a small sample. These are not results for other models. No unaided human raters have been tested.

## Originality review

All 112 public HFE prompts were checked for an exact match and searched for sticker, scissors, cut, intersect, touch, cross, and line. Related examples include birds on a line (Task 254, `64dbdd511d5d7e42`), line-connected nodes (Task 279), and object counting (Tasks 18 and 41). Earlier visual screening of all 65 public image files did not reveal this specific cut-and-count prompt. This does not cover the private holdout or other submissions.

A close external precedent exists: [RIG-Bench / Thinking in Pictures](https://arxiv.org/html/2609.02864v1) asks users to identify dots crossed by a line and mark them in an output image. Our task instead asks for a number, but the visual selection step is essentially the same. [Visual Structures Help Visual Reasoning](https://openreview.net/pdf?id=T52hZeT7rn) also studies counting circular objects with lines crossing them, though its target is the overall number of circles rather than the subset intersected by the line. [BlindTest](https://vlmsareblind.github.io/) studies line intersections and overlapping shapes, with different stimuli and questions.

The first card-border family in this repository also asks for the number of colored circles crossed by a line. Although this new example is more crowded and framed as cutting paper, it exercises almost the same operation. The RIG-Bench precedent and the local overlap constitute a **high near-duplicate risk**. Do not present this candidate as original or submit it as the leading competition task without an organizer determination. A more distinct concept still needs to be designed and evaluated.

## Reproduction and caveats

Generate using `powershell -NoProfile -File experiments/cutting-stickers/generate.ps1`. The evaluator appends to `results.jsonl` and transmits each prompt and image to Gemini; verify the project tier before running. `-Runs 1` requests one sample per variant; `-Reworded` selects the alternate prompt. Google free-tier policies may allow submitted content to be used to improve products. The commit is local and was not pushed, but API transmission has already exposed the candidates to the provider.
