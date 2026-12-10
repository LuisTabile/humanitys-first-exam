# Dense sixteen-tag screening

## Variant and answer

This is a higher-density visual revision of the [eight-tag pilot](../README.md), not independent evidence for a different task family. Each image contains 16 numbered tags. All 16 names occur once as a giver and once as a recipient, and no individual tag has the same name in both fields. The answer to each variant is `None`.

The images are 1600 × 1600 pixels. At native size, the four-by-four tag grid has distinct borders, large numbers, and readable `FROM`/`TO` fields. `test.py` derives the answer from each tag pair and checks every rendered field against the PNG.

## Results

Four independent Gemini `gemini-3.5-flash-lite` calls used the assertive prompt and four more used the equivalent giver/recipient wording. All eight final answers correctly rejected the premise; **0/8 errors** were observed. Explanations were verbose, but each concluded that no tag matched. Full responses and usage data are in `results.jsonl`.

This revision therefore did not resolve the eight-tag pilot's wording sensitivity. No stronger Gemini call completed, no Kaggle frontier-model sandbox run was made, and no human study was conducted. The candidate remains unsuitable for submission.

## Reproduction

From the repository root:

```powershell
python experiments/gift-self-addressing/dense-sixteen/generate.py
python experiments/gift-self-addressing/dense-sixteen/test.py
powershell -NoProfile -File experiments/gift-self-addressing/dense-sixteen/evaluate.ps1 -Runs 1 -Model gemini-3.5-flash-lite
powershell -NoProfile -File experiments/gift-self-addressing/dense-sixteen/evaluate.ps1 -Runs 1 -Model gemini-3.5-flash-lite -Reworded
```
