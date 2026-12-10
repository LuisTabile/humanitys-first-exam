# Gift-tag self-addressing pilot

## Status

**Do not submit this candidate.** It produced wrong answers from Gemini 3.5 Flash-Lite under the assertive prompt on selected eight-tag layouts, but the errors did not persist under clear equivalent wording. The sixteen-tag revision was answered correctly in every completed Gemini 3.5 Flash-Lite trial. No human study or frontier-model Kaggle sandbox evaluation has been completed.

## Task and answer

Each image shows numbered gift tags with `FROM` and `TO` names. In every generated layout, all giver and recipient names differ on each individual tag, so no gift is from someone to themself. The correct answer is `None`.

The eight-tag pilot used the prompt, “Exactly one of these gifts is from someone to themselves. Which numbered gift is it?” The controlled prompt comparison also included neutral wording that allowed `none`. The dense sixteen-tag revision is documented separately in [`dense-sixteen/`](dense-sixteen/README.md).

## Gemini free-tier screening

Calls were independent, single-turn image-and-prompt requests with temperature 1.0, no tools, no answer key, and no conversation history. Gemini `gemini-3.5-flash-lite` is the only model with completed responses in this pilot. Raw outputs, model versions, timestamps, and token usage are retained in the JSONL files.

The neutral prompt and its first direct rewording received correct `None` answers on all four layouts (8/8 completed calls). With the assertive prompt, layout B produced a wrong number in all three calls; layout C produced a wrong number in two of three calls; layouts A and D correctly rejected the premise in their single screens. Under two clear field-based paraphrases, layout B was correct in 5/5 calls and C in 4/4 calls. The model sometimes noticed that the names differed and then guessed a gift number to satisfy the stated premise. Those are incorrect final answers, but the errors do **not** meet the wording-robustness criterion.

A phrase, “addressed back to its giver,” was excluded from the evidence because the model reasonably interpreted it as a reciprocal exchange between two people; the wording was ambiguous. Two Gemini 3.8 Flash calls did not complete (HTTP status unavailable after request timeout) and are not scored observations.

## Originality review

The [public HFE split](https://www.kaggle.com/datasets/deepmind/hfe-public) includes a Negative Fact Verification family (Task 442) whose examples ask about absent object counts, such as a box with six keys or a cubby with four ducks. This pilot uses a different visual operation—comparing giver and recipient identities—but shares the broader task family of checking a false premise. That overlap is a material originality risk and should be disclosed in any further review.

Targeted web searches for self-addressed gift tags and for a visual task comparing a gift's giver and recipient did not find an exact published exercise. Ordinary `TO`/`FROM` gift-tag templates are common. This limited search does not establish uniqueness and cannot rule out private HFE tasks or other submissions.

## Human and Kaggle validation

No independent adults have tested the candidate. The Kaggle scoring sandbox was not run for this item. The connected browser allowed the task form to be drafted, but its image-attachment control did not open a file selector through the available UI automation; the draft was closed without submission. Do not treat the Gemini Lite observations as evidence that a Kaggle frontier model will fail.

## Reproduction

From the repository root, generate and verify the eight-tag pilot with:

```powershell
python experiments/gift-self-addressing/generate.py
python experiments/gift-self-addressing/test.py
powershell -NoProfile -File experiments/gift-self-addressing/evaluate.ps1 -Runs 1 -Model gemini-3.5-flash-lite
powershell -NoProfile -File experiments/gift-self-addressing/evaluate.ps1 -Runs 1 -Model gemini-3.5-flash-lite -Reworded
```

The dense sixteen-tag revision has its own generator, verifier, evaluator, and results. Both evaluators use the `GEMINI_API_KEY` user or process environment variable and send the prompt and image to Google's API. Check the configured project's current tier, quota, and data-use terms before making additional requests.
