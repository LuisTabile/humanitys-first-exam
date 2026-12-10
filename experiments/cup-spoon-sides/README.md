# Cup and spoon side pilot

## Status

Layout B is an exploratory candidate with reproducible errors on Gemini 3.5 Flash-Lite for two equivalent phrasings. It is not yet ready for submission: Gemini 3.8 Flash answered all six alternate-prompt trials correctly, independent human agreement and solve time have not been measured, and uniqueness cannot be guaranteed.

## Task and answer

Each image contains eight distinct place mats, each with one top-view cup and one spoon. The original prompt is “In how many place settings is the spoon on the same side of the cup as its handle? Answer with a number only.” The alternate is “Count the cups whose spoon is on the same side as the cup handle. Give only the number.” The answers for images A, B, C and D are 4, 5, 3 and 2. For B, the matching settings are positions 2 and 3 in the top row and 1, 2 and 3 in the bottom row.

The test script independently samples each handle and spoon position in the PNG and checks all eight inferred pairs against the scene manifest and count. Images A, B and D were visually inspected. Whether four independent adults find them clear and solve them quickly is unknown.

## Gemini screening

Requests were independent, stateless, single-turn, at temperature 1.0, with one image and no tools or answer key. The table scores the final numeric answer semantically. Some responses include explanations despite the number-only format; those can have `exact_match` false even when the final number is correct. Some explanatory responses also misdescribe a handle while arriving at the correct number. Exact text and metadata are preserved in `results.jsonl`.

| Image | Gemini 3.5 Flash-Lite original errors | Alternate errors |
|---|---:|---:|
| A | 0/1 | Not tested |
| B | 6/6 | 6/6 |
| C | 0/1 | Not tested |
| D | 3/6 | 6/6 |

For B the original responses were all `4`, while alternate responses were all `3`; the reference answer is `5`. For D the original final answers were `1, 2, 2, 3, 2, 1` in request order, and all six alternate answers were `3`; the reference answer is `2`. The selection of these layouts and the subsequent repeated trials followed initial screening, so the data are not a blinded or representative reliability estimate.

Two additional layout B phrasings were screened three times each on Gemini 3.5 Flash-Lite. “How many cups have the spoon and handle on the same side? Answer with a number only.” produced `4, 4, 4` (3/3 errors). “For how many cups is the spoon on the same side as the handle? Answer with a number only.” produced `5, 4, 2` (2/3 errors). These small exploratory samples show errors beyond the first two wordings, but do not estimate representative reliability.

Eight fixed-seed layouts were later screened once per wording; four were wrong on both. A subsequent repeat of one selected layout produced 3/6 and 6/6 errors on the two wordings with Gemini 3.5 Flash-Lite, while one Gemini 3.8 Flash low-thinking response was correct. See [`heldout-layouts/`](heldout-layouts/README.md) for all outputs and the post-discovery sampling limitations.

Gemini 3.8 Flash with low thinking answered B correctly in all six alternate-prompt trials (0/6 errors). The original prompt and other layouts were not tested on that model. Low thinking differs from the HFE leaderboard's high-effort configuration, and the results do not show a stronger-model failure on this input.

An attempt to screen D with Gemini 3.6 Flash using the alternate wording failed technically: the API returned HTTP 503, followed by HTTP 429 on one retry. Neither is a model-answer error. Do not infer accuracy on this model from those attempts.

A later attempt on D with Gemini 3.8 Flash at low thinking also returned HTTP 503 and then HTTP 429 on one retry, with no completed response. These operational failures do not change its B results or establish D accuracy.

## Human study preparation

A blind participant page and a separate facilitator protocol for layout B's alternate wording are prepared in `human-study/`. The verifier checks that the participant image is byte-identical to B and that the displayed prompt matches the evaluated prompt. The response sheet is empty; no human trials have been conducted. This optional study is distinct from the previously prepared envelope study.

## Originality review

The 112 prompts in the [public HFE split](https://www.kaggle.com/datasets/deepmind/hfe-public), accessed through a [mirror](https://huggingface.co/datasets/nielsr/hfe-public), were searched for cup, mug, handle and spoon; no equivalent prompt was identified. The downloaded CSV's SHA-256 is `1f474f4ae917a7e474323d945002774b07ba3cc8fb8560fed69727d8c51630fd`, matching the previously reviewed Kaggle file. Task 18 counts mugs without steam; Task 234 asks the color of a mug at a specified position. Their images (`cca1dffec9bdde2d_0.jpg` and `f591489d6ee846fa_0.png`) were visually inspected and do not ask about spoon/handle alignment. This is a targeted review, not a complete semantic comparison of all public images.

Spatial relationships involving cup handles and spoon parts appear in prior [perception research](https://link.springer.com/article/10.1007/s00426-020-01296-2), and [earlier visual reasoning work](https://cogaffarchive.org/talks/whatsai.openday.pdf#page=8) depicts cup-and-spoon configurations. A [coffee-service etiquette guide](https://cartica.ru/en/brendy-i-sorta/podacha-chaya-kofe.html) describes putting a spoon on the same side as the cup handle, though it is not the present visual counting question. Targeted searches did not identify this exact counting prompt, but that does not prove novelty or rule out private HFE tasks or other submissions.

## Reproduction

On Windows with Python and Pillow, run `python experiments/cup-spoon-sides/generate.py` and `python experiments/cup-spoon-sides/test.py`. The PowerShell evaluator reads `GEMINI_API_KEY` and sends real requests subject to the configured project tier and quotas. Check the tier before running; free-tier terms may allow submitted content to be used to improve products.
