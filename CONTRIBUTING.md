# Contributing

This repository documents exploratory work toward original tasks for the Kaggle Humanity's First Exam benchmark. Contributions should make task evidence clearer and more reproducible; an image or model error alone does not establish that a task is suitable for submission.

## Task organization

- Create a separate directory under `experiments/` for each task family.
- Write an English plan before implementing a new generator or evaluator.
- Keep prompts, expected answers, and scene metadata together in a manifest where practical.
- Store generated images, independent verifiers, raw model responses, human-study materials, and the experiment README with that task.
- Keep participant-facing files separate from facilitator protocols and answer keys.

## Validation and reporting

- Derive answer keys independently from the rendered pixels or scene geometry; test the actual output image, not just the generator's internal count.
- Inspect images at normal viewing size and record any unresolved ambiguity.
- Record model provider, exact model/version, prompt, settings, time, response, and usage metadata. Keep operational errors separate from model mistakes.
- Report denominators, wording and image variants, and whether samples were selected after earlier results. Do not generalize exploratory samples into reliability estimates.
- Do not claim human agreement without independent, eligible participants and recorded response times.
- Search public HFE prompts and relevant external sources; state the scope and limits of each originality review.
- Before recommending submission, address human clarity, unique answer, repeated frontier-model failures, surface variation, image quality, and originality.

## Documentation and commits

Write code comments and project documentation in English. Keep the root README concise and point detailed methods and results to the task folder. Use semantic commit messages in English, such as `feat: add a new visual candidate` or `docs: summarize originality review`.

## Credentials and external services

Do not commit API keys, identity documents, participant names, or other private information. Evaluators should read credentials from environment variables. Before running an external model evaluation, check the provider's current tier, quota, and data-use terms, and document which prompt and image were sent.
