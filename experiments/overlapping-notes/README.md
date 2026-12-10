# Overlapping note pilot

**Do not submit this pilot as a novel task.** A substantially similar published exercise already asks which colored overlapping square was placed last, and then asks for the complete order. See [OHS Puzzle of the Month, Miscellaneous Puzzle 31](https://mathsanswers.org.uk/puzzles/Miscellaneous_Puzzles.pdf#page=8). Another related exercise asks for the order of overlapping [wallpaper pieces](https://cemc.uwaterloo.ca/sites/default/files/documents/2025/2017BCCContestSolutions7_8.html). The images and labels in this pilot were generated independently, but the operative question and visual mechanism have a close precedent. No systematic comparison with the public HFE split was performed for this pilot.

## Task and validation

Each image shows six labeled notes in a chain of overlaps. The prompt asks which was placed last, assuming notes were placed one at a time and not moved. Variants A, B, C, and D have reference answers B, C, A, and D. In B and D the order of layering is reversed. The intended order is recorded in `manifest.json`; `test.py` independently reads pixels at all five overlap regions, infers the visible layer at each junction, and checks the unique uncovered note. Images A and B were inspected visually. Human clarity, solve time, and agreement remain untested.

## Screening results

Gemini 3.5 Flash-Lite received stateless, single-turn image-and-prompt requests, at temperature 1.0, with no answer key or tools. One screening request per image produced A: B (correct), B: F (incorrect), C: A (correct), D: B (incorrect). Three further requests on B each produced F, for four errors in four completed B trials. The repeated batch was interrupted after the close external precedent was found; only completed responses are counted. All raw outputs and usage metadata are preserved in `results.jsonl`. The alternate wording and stronger models were not tested. These observations do not establish a frontier-model failure or competition eligibility.

## Reproduction

With Python and Pillow installed, run `python experiments/overlapping-notes/generate.py` and `python experiments/overlapping-notes/test.py`. The evaluation script uses `GEMINI_API_KEY` and makes real API requests subject to the configured project tier and quotas. Check the project tier before running; the free service may use submitted content to improve products under its terms.
