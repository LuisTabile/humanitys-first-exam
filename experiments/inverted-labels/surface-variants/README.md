# Product-label surface follow-up

This exploratory follow-up changes the label word, jar color, and inverted positions after the initial HONEY results were observed; it is not a blinded or representative test set. Images E, F, G and H use APPLE, COCOA, OLIVE and LEMON, with reference counts 4, 5, 3 and 6. The pixel verifier checks each rendered label against separately drawn upright and inverted templates. Image F was visually inspected. No independent human study was performed.

The first prompt is “Count the labels that are upside down on the upright jars. Give only the number.” The second is “How many jars have upside-down labels? Answer with a number only.” Gemini 3.5 Flash-Lite received independent, stateless single-turn requests at temperature 1.0, without tools or answer key. Raw completed responses and metadata are in `results.jsonl`.

| Image | First prompt errors | Second prompt errors |
|---|---:|---:|
| E | 0/1 | Not tested |
| F | 5/6 | 0/3 |
| G | 0/1 | Not tested |
| H | 1/1 | Not tested |

For F, the first prompt produced `4, 5, 4, 4, 4, 4`; the second produced `5` three times. Thus the previously observed error extends to another word and layout, but the small samples continue to show sensitivity to wording and image selection. These results alone do not show a reproducible failure across rewordings or frontier models. Earlier tests of related HONEY images on stronger models and originality limitations are documented in the parent README.

On Windows with Python, Pillow and Arial Bold, run `python experiments/inverted-labels/surface-variants/generate.py` and `python experiments/inverted-labels/surface-variants/test.py`. The PowerShell evaluator makes real Gemini API requests using `GEMINI_API_KEY`; check project tier and quotas before running.
