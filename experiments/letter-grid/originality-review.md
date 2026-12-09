# Public HFE prompt comparison

## Scope and method

On 2026-12-09, downloaded `hfe_public_112.csv` from the official [Kaggle public split](https://www.kaggle.com/datasets/deepmind/hfe-public) using its single-file public dataset download endpoint. The file contained 112 rows (64 multimodal, 48 text-only) and had SHA-256 `1F474F4AE917A7E474323D945002774B07BA3CC8FB8560FED69727D8C51630FD`. Compared the candidate's exact prompt against all 112 prompt strings; no exact match was found. Searched prompts for terms relating to counting, letters, characters, symbols, and grids, and reviewed the relevant hits and related family descriptions.

Downloaded the public split archive and confirmed that all 65 distinct image paths referenced by the CSV were present: one of the 64 multimodal prompts uses two images. Reviewed all 65 images visually using six labeled contact sheets containing up to 12 images per sheet. The overview images were scaled down for inspection; this review is not a pixel-level comparison or a full semantic audit. No image showing a comparable E/F letter-counting grid was identified. The closest visual material includes multicolored letters in Task 208 and a letter-matching worksheet in Task 230, whose prompts ask different questions.

## Related examples

- Task 29, `12f98c9aa8b6c6d8`, asks for a total number of letters in selected words of a text-only question. It shares letter counting, but not the image grid or the selection of an individual symbol.
- Task 495, `7553216063b95ce2`, asks for the number of words containing a given letter in text. The other members count repeated words or number words. This shares counting text features but uses text, not visual F/E discrimination.
- Task 18 contains visual questions counting everyday objects without a specified feature. Task 41 counts visible anatomical features. These share visual counting but do not ask for the number of a given letter in a grid.
- Task 208 asks for colors of selected letters in visual text. It shares visual letter recognition, but asks for colors rather than a count.

## Related work outside HFE

- The [Letter Matrix Worksheet](https://www.lenny.com/material/letter-matrix-worksheet-3177) describes a randomized 6-by-6 letter grid and asks learners to tally and count each letter. Its specific symbols and prompts differ, but the format and core counting activity are close to our candidate.
- The [GRIDS Test presentation, page 12](https://files.alz.washington.edu/presentations/2020/spring/Au.pdf#page=12) shows an array composed of E and F letters with an instruction to tap the Fs. This is a very similar visual discrimination stimulus, although the requested action is selection rather than reporting a numerical total.
- [BlindTest research](https://www.nature.com/articles/s44488-026-00020-0) evaluates counting rows and columns in text-containing grids and identifying a circled letter. These are related visual abilities but are not the same task as counting a selected letter in a grid.

## Conclusion and limits

No exact prompt duplicate or visually equivalent E/F counting grid was identified in the public HFE split. Nevertheless, the external letter matrix and E/F discrimination examples show that this general task pattern already exists and create a significant near-duplicate risk. The candidate was independently generated, but its originality and eligibility are not established. Recommend treating it as an exploratory benchmark result, not a leading competition submission, until the organizers' novelty criteria are satisfied or a more distinctive task is found. The 432 private holdout prompts, other submissions, and all prior art were not available for complete review.
