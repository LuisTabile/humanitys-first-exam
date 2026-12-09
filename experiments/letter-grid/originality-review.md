# Public HFE prompt comparison

## Scope and method

On 2026-12-09, downloaded `hfe_public_112.csv` from the official [Kaggle public split](https://www.kaggle.com/datasets/deepmind/hfe-public) using its single-file public dataset download endpoint. The file contained 112 rows (64 multimodal, 48 text-only) and had SHA-256 `1F474F4AE917A7E474323D945002774B07BA3CC8FB8560FED69727D8C51630FD`. Compared the candidate's exact prompt against all 112 prompt strings; no exact match was found. Searched prompts for terms relating to counting, letters, characters, symbols, and grids, and reviewed the relevant hits and related family descriptions. This was a prompt-level review, not a visual inspection of all 64 images or a complete semantic similarity audit.

## Related examples

- Task 29, `12f98c9aa8b6c6d8`, asks for a total number of letters in selected words of a text-only question. It shares letter counting, but not the image grid or the selection of an individual symbol.
- Task 495, `7553216063b95ce2`, asks for the number of words containing a given letter in text. The other members count repeated words or number words. This shares counting text features but uses text, not visual F/E discrimination.
- Task 18 contains visual questions counting everyday objects without a specified feature. Task 41 counts visible anatomical features. These share visual counting but do not ask for the number of a given letter in a grid.
- Task 208 asks for colors of selected letters in visual text. It shares visual letter recognition, but asks for colors rather than a count.

## Conclusion and limits

No exact prompt duplicate was found in the 112 public prompts. The closest identified tasks share components of the idea, and generic letter counting is common, so this does not establish novelty or rule out a near duplicate. The 432 private holdout prompts, other competition submissions, all associated images, and prior art outside this dataset were not comprehensively reviewed. Uniqueness and eligibility remain for the organizers to determine.
