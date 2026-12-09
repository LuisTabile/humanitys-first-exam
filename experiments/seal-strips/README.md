# Paper-strip pilot

Four numbered-strip variants were screened once each with Gemini 3.5 Flash-Lite. In all four calls the model identified the correct strip. For B, C and D the model included explanatory text despite the number-only instruction, so the machine `exact_match` field is false even though the final numeric answer is correct. These were manual semantic assessments of the raw responses. No reproducible model failure was established, and no further originality review or human testing was done for this family. See `manifest.json` and `results.jsonl`.
