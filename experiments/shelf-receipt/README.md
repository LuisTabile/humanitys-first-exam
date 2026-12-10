# Shelf and receipt comparison pilot

## Status

This pilot is not ready for submission. The initial model screen produced no incorrect answers, and neither human performance nor originality has been established. There is no basis to claim a reproducible model failure.

## Task and checks

Each synthetic image contains six shelf labels and a receipt with the same six items in a different order. Exactly one item has a different price. The prompt is: “Which item has a different price on the receipt than on its shelf label? Answer with the item name only.” The keys for A, B, C and D are SOAP, JAM, TEA and MILK respectively. Image A was inspected visually. Independent human clarity and solve time remain untested.

The verifier checks that each scene contains one mismatch and compares the image pixels of every rendered name and price with independently constructed text masks from the manifest's shelf and receipt fields. This checks consistency with the recorded data, but does not replace human inspection of all four images.

## Model screen

In one independent, stateless single-turn Gemini 3.5 Flash-Lite request per image, temperature 1.0 and no tools or answer key, all four answers matched the keys exactly. `results.jsonl` preserves responses and usage metadata. The alternate wording and stronger models were not tested; these four calls do not estimate overall reliability.

## Originality

Targeted web searches did not locate the exact image and question, but comparing shelf and receipt prices is an established everyday practice, and [ReceiptQA](https://www.mdpi.com/2227-7390/13/11/1760) evaluates question answering over receipts. The local diagram and exact mismatch question differ from that benchmark, but the relationship deserves further review. No systematic comparison with the public HFE split was performed for this pilot; targeted search cannot prove uniqueness or exclude private tasks and other submissions.

## Reproduction

On Windows with Python, Pillow, and the standard Consolas and Arial fonts, run `python experiments/shelf-receipt/generate.py` and `python experiments/shelf-receipt/test.py`. The PowerShell evaluator reads `GEMINI_API_KEY` and makes real API requests subject to the configured project tier and quotas. Check the tier before running; free-tier terms may allow submitted content to be used to improve products.
