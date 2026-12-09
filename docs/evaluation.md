# Evaluation record

No model evaluations or human trials have been performed. There is no evidence yet that any candidate causes a reproducible model failure or satisfies the human agreement criterion.

## Protocol

- Use the exact prompt and its corresponding PNG; do not include the answer or supporting documentation in the model input.
- Record provider, exact model/version, reasoning settings, timestamp, and six independent responses per candidate; preserve raw outputs. Do not use search, code, calculators, or other tools during a run.
- Mark each response against the numerical answer. Report failures and total runs for each model and candidate; do not infer reproducibility from a single failure.
- Repeat using the four variants and verify that the errors persist. Images have different correct answers.
- Separately recruit four adults, provide only the prompt and image, record answers and solve times, and investigate disagreement. Target at least three correct responses without tools.
- Compare candidate concepts against the public HFE split; document the search and retain only sufficiently distinct work.

## Observations

| Candidate | Human trials | Model trials | Uniqueness review | Decision |
|---|---|---|---|---|
| A | Not run | Not run | Not completed | Do not submit yet |
| B | Not run | Not run | Not completed | Do not submit yet |
| C | Not run | Not run | Not completed | Do not submit yet |
| D | Not run | Not run | Not completed | Do not submit yet |

## Public exposure and preliminary comparison (2026-12-09)

The candidate prompts, answers, and images are publicly available in the project repository. This creates a possible contamination risk; there is no evidence that any model was trained on them. The competition seeks fresh, unseen tasks, so do not represent these candidates as uncontaminated. Publication alone does not establish disqualification; consult the competition rules or organizers for eligibility.

A preliminary inspection of the Kaggle public split's browser preview showed object-counting examples involving sundaes without cherries, chimney pots without sweeps, coffee mugs without steam, and plants without red flowers (family Task 18). These differ in visible prompt wording and subject matter from counting colored circles crossing a card boundary. This was a partial preview, not a complete image or semantic duplicate audit; no uniqueness conclusion is justified. Source: https://www.kaggle.com/datasets/deepmind/hfe-public?select=hfe_public_112.csv

The public split describes six independent single-turn samples at temperature 1.0 per prompt. Four human raters and model testing remain outstanding. No inference provider credentials were present in the process environment on this date.
