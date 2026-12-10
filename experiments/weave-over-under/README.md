# Woven Mat Over-Under Counting Pilot

## Status

**Scored by Kaggle with one of three models failing.** Gemini 4 Hydrogen missed the reference answer in three of four scoring attempts. Claude Sonnet 5.5 and GPT-6.2 Sol answered correctly in all four attempts. Human validation remains pending.

## Task

Each diagram shows a woven mat made from red and blue strands. At every crossing, one strand passes over the other. The prompt asks for the number of crossings where the red strand is visibly on top. The answer is an integer between 0 and 56. Four layouts vary the crossings and answer total while keeping the grid size and drawing style fixed.

## Originality review

The public [HFE split](https://huggingface.co/datasets/nielsr/hfe-public) contains visual object-counting, graph, spatial, and indicator tasks. A text search of its 112 prompt records found no weaving or over-under crossing question. This check covers prompt text only; it cannot establish that no image or hidden task is similar.

Counting line intersections and tracing strings are established visual-reasoning tasks. Related work includes [BlindTest's line-intersection task](https://vlmsareblind.github.io/) and controlled [string-tracing research](https://arxiv.org/abs/2608.10758). Those are meaningful prior-art overlaps in the underlying visual operation. This pilot narrows the question to identifying which strand is on top in each crossing, using a woven-mat setting. That distinction does not establish global uniqueness. A targeted search for an existing benchmark that asks this exact woven-mat question did not find one; general weaving logic puzzles do exist.

## Validation

`test.py` checks all 56 crossing centers in each rendered image against the over-under matrix and answer key. This establishes image/manifest consistency but not human clarity. The four variants still need normal-size visual review and an independent study with four adults.

### Gemini free-tier screening

The initial screen used one independent, stateless call for each of four layouts under the original prompt and one equivalent rewording. All eight completed responses were wrong. The model returned `28` for every layout under both wordings except layout C under the rewording, where it returned `24` (reference `30`).

Layout C was repeated three times per wording. All six responses were wrong: `28`, `28`, `28` under the original prompt and `24`, `28`, `24` under the rewording. This is reproducible failure evidence for Gemini 3.5 Flash-Lite on this image. It does not show a frontier-model failure. All raw responses and usage metadata are preserved in `results.jsonl`.

### Human study

A four-person protocol is prepared in [`human-study/facilitator/protocol.md`](human-study/facilitator/protocol.md). The answer sheet remains blank; human clarity and solve time are not yet established.

### Kaggle

The task uses layout C, the original prompt, answer criterion `30`, and the `Vision` tag. The [sandbox record](kaggle-sandbox.json) preserves its first responses, and [`kaggle-scoring.json`](kaggle-scoring.json) preserves the four completed scoring attempts. Kaggle reports one of three models failed overall; Gemini 4 Hydrogen failed three times and passed once. The task is not selected for final evaluation.

Gemini screening uses stateless image-and-prompt calls at temperature 1.0. It is a low-cost filter only; official Kaggle model failures must be established through the Kaggle scoring flow. API timeouts and quota errors are recorded as service errors and do not count as incorrect answers.

## Reproduction

From the repository root, install Pillow if needed and run:

```powershell
python experiments/weave-over-under/generate.py
python experiments/weave-over-under/test.py
```

Set `GEMINI_API_KEY` in the process environment before an API run. PowerShell can copy the existing User-scope value into the process without displaying it:

```powershell
$env:GEMINI_API_KEY = [Environment]::GetEnvironmentVariable('GEMINI_API_KEY', 'User')
python experiments/weave-over-under/evaluate.py --runs 1
python experiments/weave-over-under/evaluate.py --runs 1 --reworded
```

Raw responses and service errors are appended to `results.jsonl`. Check the configured Gemini project's current quota and data-use terms before making API calls.
