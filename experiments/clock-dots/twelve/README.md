# Twelve-clock screening

This pilot extends the eight-clock task to twelve clock faces in a three-by-four layout. Each face has a red dot and two differently sized hands. The prompt asks: “How many clocks have the long hand pointing directly at the red dot? Answer with a number only.” The reference counts for images E, F, G, and H are 5, 6, 7, and 4, respectively.

## Results and limitations

Gemini 3.8 Flash answered all four images correctly in one independent single-turn request per image, using temperature 1 and low thinking. The exact responses and usage metadata are recorded in `results.jsonl`. These four samples do not establish a failure rate and low thinking is not equivalent to a high-effort evaluation. No human trials have been conducted; visual clarity and completion time remain unverified. This pilot therefore does not provide evidence of a stronger-model failure.

The task shares the originality limitations documented in the parent directory: clock-hand reasoning is established, and searching public material cannot establish global uniqueness or rule out overlap with private submissions.

## Reproduction

Run `powershell -NoProfile -File experiments/clock-dots/twelve/generate.ps1` to regenerate the images and `powershell -NoProfile -File experiments/clock-dots/twelve/test.ps1` to independently verify the rendered counts by sampling pixels. The API evaluation script uses `GEMINI_API_KEY` and makes real requests subject to the configured project's quotas; successful responses are appended to `results.jsonl`. Check the project tier before running.
