# Laundry peg pilot

## Status

This pilot did not produce an observed model-answer failure in the initial screen and is not ready for submission. The original wording says that one peg is sufficient to hold a towel, but does not explicitly say that a towel with no pegs falls. A real towel can be folded over a line, so that omission could make the counterfactual ambiguous. Any future revision should state both conditions and be evaluated as a new prompt, without attributing these results to it. No independent human trials were conducted.

## Candidate and checks

Each image depicts ten separated towels on two lines, with two red or blue pegs per towel. The tested prompt asks: “Each towel stays on the line if at least one of its two pegs remains. If all the red pegs are removed, how many towels fall? Answer with a number only.” If zero pegs means a towel falls, the intended answers to variants A, B, C and D are 3, 4, 2 and 5. The generator defines the layouts, and `test.py` independently samples the color pixels of each peg and checks the counts of towels with two red pegs. Image A was visually inspected; appearance and clarity to independent participants remain unverified.

## Model screening

One stateless, single-turn request per image was made to Gemini 3.5 Flash-Lite using temperature 1.0, with no tools or answer key. All four final numeric answers matched the intended key. The model produced explanations before its final answers despite the number-only instruction, so the strict `exact_match` field is false; this format noncompliance is not an incorrect numerical answer. Raw responses and metadata are preserved in `results.jsonl`. No alternate-prompt or stronger-model tests were performed, so no conclusion can be drawn about their reliability.

## Preliminary originality review

Targeted web searches for removing colored pegs and counting fallen towels or socks did not reveal the same question. A [classroom activity](https://blake.com.au/content/free_download/9781865092126_Exploring_Maths_Exploring-Numbers-6-10_Final.pdf#page=13) uses towels and pegs for counting arrangements, but asks a different question; it also notes that a towel can hang folded without pegs, reinforcing the ambiguity above. This pilot shares the local stamp-pair task's visual organization of two colored objects per carrier, although its intended rule and context differ. No systematic comparison with the public HFE split was performed for this pilot. Limited search cannot establish uniqueness or rule out private or other submissions.

## Reproduction

With Python and Pillow installed, run `python experiments/laundry-pegs/generate.py` and `python experiments/laundry-pegs/test.py`. The evaluation script reads `GEMINI_API_KEY` and makes real API requests subject to project tier and quotas. Check the project tier before running; free-tier terms may allow submitted content to be used to improve products.
