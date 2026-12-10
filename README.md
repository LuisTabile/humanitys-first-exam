# Humanity's First Exam — Task Research Lab

An independent research repository for designing and validating short, everyday text and image tasks for the [Humanity's First Exam (HFE) Tasks benchmark on Kaggle](https://www.kaggle.com/benchmarks/deepmind/hfe/tasks).

The benchmark is associated with Google DeepMind and hosted on Kaggle; the competition rules name Google LLC as sponsor. **This repository is an independent community project. It is not an official Google or Kaggle repository and is not endorsed by either organization.**

## Project status

**No competition-ready task has been identified yet.** The repository contains exploratory candidates, image generators, answer-key verifiers, model-evaluation records, and human-study protocols. A candidate is not considered ready merely because a smaller model missed it: it needs clear human performance, a unique answer, repeatable frontier-model failures across wording and surface changes, and a credible originality review.

Three candidates were screened once per model in the Kaggle sandbox on December 9, 2026. Gemini 4 Hydrogen, Claude Sonnet 5.5, and GPT-6.2 Sol answered each of the three screened items correctly. These single runs are only screening observations; they are not reliability estimates. Details and remaining requirements are in [submission readiness](docs/submission-readiness.md).

The clock-alignment candidate was later submitted to Kaggle for scoring. Kaggle completed four evaluation attempts across the three models, with **0 failures in 12 model checks**; every response was `5` and marked `PASS`. The dashboard currently shows **0/2 tasks selected** for final evaluation. Kaggle's `Success` status means the scoring run completed; it does not mean the task met the model-failure criterion or was accepted. See the [scoring record](docs/submission-readiness.md#kaggle-scoring-result).

| Candidate | Exploratory evidence | Current assessment |
|---|---|---|
| Cup and spoon sides | Gemini 3.5 Flash-Lite repeatedly missed selected layouts and phrasings. The tested Gemini 3.8 Flash trials and all three Kaggle sandbox answers on layout B were correct. | Not ready; human study and robust frontier failures are missing. |
| Inverted jar labels | Gemini 3.5 Flash-Lite repeatedly missed selected alternative-prompt layouts, with strong wording sensitivity. The Gemini 3.6/3.8 samples and all three Kaggle sandbox answers on layout C were correct. | Not ready; prompt sensitivity and lack of frontier failures. |
| Clock and red-dot alignment | Gemini 3.5 Flash-Lite repeatedly missed layout C. Kaggle scoring later produced 0 failures across four attempts (12 model checks); all answers were 5. | Not ready; no observed frontier failure. |
| Envelope stamp pairs | Gemini 3.5 Flash-Lite repeatedly missed some layouts and wordings; tested Gemini 3.6 and 3.8 Flash samples were correct. | Not ready; the four-person study is pending and stronger-model failures are unproven. |
| Gift-tag self-addressing | Gemini 3.5 Flash-Lite sometimes guessed a tag under an assertive false-premise prompt, but answered every clear paraphrase and all sixteen-tag trials correctly. | Discarded as a lead candidate; failures were wording-sensitive and no frontier-model failure was observed. See [`gift-tag pilot`](experiments/gift-self-addressing/README.md). |
| Woven-mat over-under count | Gemini 3.5 Flash-Lite missed all 14 local trials. Kaggle scoring: Gemini 4 Hydrogen failed in 3/4 attempts (`36`, `36`, `34` vs `30`); Claude Sonnet 5.5 and GPT-6.2 Sol passed all four. | Scored with one of three models failing. Human study remains pending, and the originality review records related crossing-counting prior art. See [`woven-mat pilot`](experiments/weave-over-under/README.md). |
| Letter grid | Gemini 3.5 Flash-Lite missed several layouts in a small sample. | Parked; the originality review identifies related precedents and no human study is recorded. |
| Sticker and paper-strip tasks | Some small-model errors were observed in selected layouts. | Parked because of close prior art, no failures, or both; see each experiment's README. |

The first card-border pilot in [`tasks/`](tasks/) is also exploratory: Gemini 3.5 Flash-Lite answered all 24 recorded trials correctly. It is not a recommended submission.

## Evaluation principles

Each candidate should be evaluated against the competition's published criteria:

1. **Human clarity:** at least three of four independent adults answer correctly without tools, in about one to two minutes.
2. **Unambiguous reasoning:** one short, verifiable answer; no riddle, specialist knowledge, or confusing image details.
3. **Reproducible model failure:** repeat trials, equivalent rewordings, and surface changes should preserve at least some clear frontier-model errors.
4. **Originality:** compare the task with the public HFE split and relevant external work. Public searches cannot establish uniqueness against private tasks or other submissions.

Model timeouts, quota errors, and service failures are recorded separately from incorrect answers. For screened tasks, raw completed responses and settings are retained in experiment-specific `results.jsonl` files. Prepared human studies use anonymous identifiers and keep facilitator answer keys separate from participant materials.

## Repository layout

```text
docs/                 Project plan, aggregate evaluation, and submission readiness
experiments/<task>/   One isolated directory per task family
tasks/                Images from the initial card-border pilot
scripts/              Initial image generation and validation scripts
```

Each experiment folder contains its task plan, prompt and answer manifest, image assets, verification code, model evaluation records, and originality or human-study notes where available. See the experiment README before interpreting any results.

## Getting started

### Requirements

- Windows with PowerShell and .NET `System.Drawing` for the root card-border scripts and some PowerShell experiments.
- Python 3.10 or newer and Pillow for Python-based experiments.
- A `GEMINI_API_KEY` environment variable only when deliberately running a Gemini evaluator. Never commit API keys or other credentials.

Install the Python dependency and validate the initial candidate images:

```powershell
python -m pip install -r requirements.txt
powershell -NoProfile -File scripts/test.ps1
```

The images are checked in, so regeneration is optional. To regenerate them first:

```powershell
powershell -NoProfile -File scripts/generate.ps1
powershell -NoProfile -File scripts/test.ps1
```

Python experiments have their own documented commands. For example:

```powershell
python experiments/cup-spoon-sides/generate.py
python experiments/cup-spoon-sides/test.py
```

These local verifiers check the generated image and answer key; they do not establish human clarity, model failure, or originality.

## Kaggle workflow

The Kaggle interface separates **sandbox testing**, **Submit to score**, and selecting up to two tasks for final evaluation. This repository has not identified a candidate that meets its own submission-readiness criteria. Check [the current readiness report](docs/submission-readiness.md) before using a candidate. The Kaggle page is authoritative for current rules, limits, and deadlines.

## Data, privacy, and licensing

Candidate prompts, images, and results in this public repository are exposed and should not be described as secret or contamination-free. Evaluation services may process submitted prompts and images under their own terms; check the provider's current policy before making API calls.

No repository-wide license has been declared. The HFE competition rules describe separate licensing obligations for winning submissions. Review the current rules before contributing or submitting work.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for the task-folder structure, validation expectations, evidence standards, and documentation conventions.

## References

- [Humanity's First Exam benchmark and task submission page](https://www.kaggle.com/benchmarks/deepmind/hfe/tasks)
- [Google DeepMind on Humanity's First Exam](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/)
- [HFE public split on Kaggle](https://www.kaggle.com/datasets/deepmind/hfe-public)
