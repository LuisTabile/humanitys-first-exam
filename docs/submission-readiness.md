# HFE Submission Readiness

**Last checked:** 2026-12-10
**Status:** The clock-alignment task completed with no failures. The woven-mat task completed Kaggle scoring with one of three models failing. No task is selected for final evaluation.

## What Kaggle requires

The submission form collects:

- A prompt of at most 500 characters.
- An optional image attachment.
- Success criteria for an LLM judge. Models do not see these criteria.
- One task type tag: Math, Reasoning, Spatial & Positional, Vision, or Others.
- A task description of at most 500 characters.

The Kaggle task page also asks contributors to check that a friend solves the task in under two minutes without tools and agrees with the answer; that there is one unambiguous answer; that frontier models fail on repeated trials and across surface changes; that the image is legible and free of confusing artifacts; and that the idea is original. The on-page workflow is **Test in the sandbox → Submit to score → Pick your best 2**. The sandbox runs three frontier models. The page showed a deadline of **December 15, 2026, 8:59 PM GMT-3**, three scoring submissions remaining after the new task was submitted, and up to two tasks to select for final evaluation.

## Sandbox triage completed

Three existing candidates were tested in the Kaggle sandbox. Each received the reference answer from all three displayed models:

| Candidate | Prompt family | Reference | Gemini 4 Hydrogen | Claude Sonnet 5.5 | GPT-6.2 Sol |
|---|---|---:|---:|---:|---:|
| `inverted-labels` C | Count upside-down labels on upright jars | 5 | 5 | 5 | 5 |
| `cup-spoon-sides` B | Count place settings where spoon and handle are on the same side | 5 | 5 | 5 | 5 |
| `clock-dots` C | Count clocks whose long hand points to the red dot | 5 | 5 | 5 | 5 |

These are single sandbox runs per model and candidate. They are useful screening evidence, not reliability estimates. The Kaggle UI showed the daily sandbox quota decrease from `$10.00` to `$9.96` after these three runs. Earlier Gemini 3.5 Flash-Lite runs had repeated errors on some candidates, but the stronger models in this sandbox answered these trials correctly. None of these three candidates currently satisfies the frontier-model failure criterion.

The clock candidate is not recommended for submission because all three sandbox models answered it correctly in this screen. The other two candidates also remain unsuitable based on the current evidence.

## New gift-tag candidate

The new [`gift-tag pilot`](../experiments/gift-self-addressing/README.md) asks whether a numbered gift is from a person to themself. Gemini 3.5 Flash-Lite guessed a number on selected layouts when the prompt asserted that exactly one existed, but returned `None` under clear paraphrases; the denser sixteen-tag variant was also answered correctly in all eight completed trials. These observations are small-model screening only, show wording sensitivity, and do not qualify the task for scoring. Human validation is absent, and the public HFE already contains a related negative-fact-verification task family. Do not submit this candidate.

## Woven-mat over-under candidate

The [`woven-mat pilot`](../experiments/weave-over-under/README.md) asks how many crossings show the red strand passing over the blue strand. In 14 completed Gemini 3.5 Flash-Lite calls across four layouts and two wordings, every answer was incorrect; on layout C (reference `30`), all six repeated calls were wrong (`28` five times and `24` once). Kaggle sandbox screening returned `37` from Gemini 4 Hydrogen and `30` from the other two models. The task was submitted as `count-the-visible.zip` and completed with **1 of 3 models failing overall**. Gemini 4 Hydrogen returned `36`, `36`, and `34` on attempts 1–3, then `30` on attempt 4; Claude Sonnet 5.5 and GPT-6.2 Sol returned `30` in every attempt. The complete observations are in [`kaggle-scoring.json`](../experiments/weave-over-under/kaggle-scoring.json). Four-person human validation remains pending. The public HFE prompt text did not reveal a weaving task, while published work on line-intersection counting and visual string tracing presents a mechanism-level originality risk.

## Kaggle scoring result

The clock-alignment item, `each-clock-face-has-one-red.zip`, was subsequently submitted using **Submit to score**. Kaggle marked the run `Success` and `Complete`, with **0 of 3 models failed**. The evaluation history contains four attempts:

| Attempt | Gemini 4 Hydrogen | Claude Sonnet 5.5 | GPT-6.2 Sol | Failures |
|---:|---|---|---|---:|
| 1 | PASS (`5`) | PASS (`5`) | PASS (`5`) | 0/3 |
| 2 | PASS (`5`) | PASS (`5`) | PASS (`5`) | 0/3 |
| 3 | PASS (`5`) | PASS (`5`) | PASS (`5`) | 0/3 |
| 4 | PASS (`5`) | PASS (`5`) | PASS (`5`) | 0/3 |

Across the four attempts, that is **0 failures in 12 model checks**. In this interface, `Success` describes successful completion of the scoring run; it does not mean that the task satisfied the benchmark's model-failure criterion or was accepted for final evaluation. The task dashboard showed **0/2 selected** for final evaluation when checked. This candidate should therefore remain marked not ready.

## Remaining work before sending a competitive task

1. Develop or select a candidate that causes at least one clear error among frontier models, then repeat the test and check equivalent rewordings and changed surface details. Existing Gemini Lite failures alone are insufficient because the Kaggle sandbox models answered the screened examples correctly.
2. Have four independent adults who have not seen the task solve the exact candidate. Record raw answers and elapsed time; target at least three correct within about two minutes. The prepared envelope study is still awaiting the user's results; no human results are recorded for these sandbox candidates.
3. Check the final image at normal size and independently verify its answer key. Preserve the prompt, image, criteria, and description together as the final version.
4. Conduct a targeted originality review against the public HFE split and relevant outside sources. The public split review is partial and cannot establish uniqueness against private tasks or other submissions.
5. Once those checks support the candidate, use **Submit to score**. A successful score is a separate step from selecting up to two tasks for final evaluation in **My Tasks**.

## Reproduction and evidence

The source tasks, image generators, answer manifests, pixel verifiers, and prior Gemini responses are stored under [`../experiments/`](../experiments/). Run the candidate-specific `test.py` or `test.ps1` to verify generated images against their manifests. Sandbox and scoring responses were observed in the authenticated Kaggle task form on 2026-12-09; this document is a manual summary of those UI results.
