# Weave Over-Under Task Plan

## Objective

Evaluate a short visual counting task that asks how many crossings in a woven mat show the red strand passing over the blue strand. The candidate targets local over-under interpretation followed by systematic counting.

## Design

- Render four deterministic, labeled diagrams of a simple red-and-blue weave.
- Keep a fixed grid size across variants while changing the over-under arrangement and correct total.
- Use a consistent, explicit rule: at each crossing, the strand drawn continuously across the other is on top.
- Ask for one integer, with a concise prompt and one semantically equivalent rewording.
- Avoid perspective, shadows, decorative clutter, and small labels near crossings.

## Validation sequence

1. Implement and review this plan before writing the generator or evaluator.
2. Generate the diagrams and manifest from a seeded configuration.
3. Independently verify every crossing against rendered pixels and the source matrix.
4. Review all variants at native size for legibility and one-answer clarity.
5. Screen the original and equivalent wording with repeated, stateless Gemini free-tier calls. Preserve raw responses and separate service errors from wrong answers.
6. If a clear error appears, repeat it on held-out layouts and wording. If the model solves every version, do not submit this candidate as a model-failure task.
7. Compare the task with the public HFE split and outside precedents, and record the limits of the originality search.
8. Submit to Kaggle scoring only if the candidate shows repeatable errors without confusing human readers; then inspect the official model results.

## Risks and constraints

- Counting line crossings and tracing strings are established visual reasoning tasks. The weaving setting and over-under judgment make this candidate distinct in surface form, but do not establish a novel capability or global uniqueness.
- The public HFE split contains 112 prompts; private tasks and other submissions cannot be checked.
- Synthetic renderings establish answer-key consistency, not human clarity. An independent four-person study is still required before treating the candidate as ready.
- Gemini API screening is not equivalent to the frontier-model Kaggle evaluation.
