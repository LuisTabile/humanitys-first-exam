# Clock and marker pilot

## Candidate and reference answers

Each image shows eight clock faces, each with one red dot. The original prompt asks: “How many clocks have the long hand pointing directly at the red dot? Answer with a number only.” The alternate prompt asks: “Count the clocks where the red dot is in the direction of the longer hand. Give only the number.” Images A, B, C, and D have reference answers 3, 4, 5, and 2 respectively. In image C, the matches are the second and third clocks in the top row and the second, third, and fourth in the bottom row.

The image generator stores hand and dot angles in `manifest.json`. The four images were inspected visually and `test.ps1` independently samples the rendered pixels at the 12 possible dot positions and long-hand directions. It verified all four counts. This does not establish human clarity or solve time.

## Model screening

Requests were stateless, single-turn, temperature 1.0, with one image and no tools or answer key. The exact responses, UTC timestamps, model versions, thinking settings when specified, and usage metadata are in `results.jsonl`. The table counts semantic final-number mistakes; explanatory responses ending in the correct number count as correct even if the strict `exact_match` field is false.

| Image | Model | Original errors | Alternate errors |
|---|---|---:|---:|
| A | Gemini 3.5 Flash-Lite | 2/3 | Not tested |
| B | Gemini 3.5 Flash-Lite | 0/1 | Not tested |
| C | Gemini 3.5 Flash-Lite | 5/6 | 6/6 |
| D | Gemini 3.5 Flash-Lite | 3/3 | Not tested |
| A and B | Gemini 3.6 Flash, default thinking | 0/1 each | Not tested |
| A, C and D | Gemini 3.8 Flash, low thinking | 0/1 each | Not tested |

The results show a repeatable failure on image C with one model and both phrasings. The stronger-model samples are too small to estimate reliability and contain no observed failure. No human trials have been conducted. An HTTP 429 interrupted a Gemini 3.6 Flash batch after A and B; the Google AI Studio dashboard showed the model near its free daily request limit, although usage may be delayed. The interruption is not an incorrect model response.

## Originality review

The [public HFE split](https://www.kaggle.com/datasets/deepmind/hfe-public) has visual pointer and direction tasks and a text-only clock-dial rotation task (family 308), but an exact search of its 112 prompts found no matching question. Earlier contact-sheet inspection of all 65 public image files found no equivalent multi-clock dot-counting scene. This does not cover private HFE tasks or other submissions.

Related prior work includes [ClockBench](https://clockbench.ai/), which evaluates reading analog clock times, and [It's Time to Get It Right](https://arxiv.org/abs/2603.08011), which studies spatial reasoning about clock hands. The present question counts alignment with colored dots rather than reading the time, but it uses a heavily studied visual capability. Targeted searches did not reveal this exact task; originality and eligibility remain unverified. The synthetic image and the wording should be evaluated for relatability and clarity by four independent adults before submission.

## Reproduction

Run `powershell -NoProfile -File experiments/clock-dots/generate.ps1` and `powershell -NoProfile -File experiments/clock-dots/test.ps1`. `evaluate.ps1` uses a configured `GEMINI_API_KEY`, makes real API requests subject to project quotas, and appends completed calls to `results.jsonl`. Example: `powershell -NoProfile -File experiments/clock-dots/evaluate.ps1 -Candidate c -Runs 1 -Reworded`. Check the project tier before running; the free service may use submitted content to improve products under its terms.
