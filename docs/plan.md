# Initial Card-Border Pilot Plan

This plan applies to the initial card-border pilot in the repository root. New task families are planned and documented in their own directories under `experiments/`.

## Goal
Create original, everyday visual tasks with unambiguous answers and record evidence before recommending a submission.

## Approach
Compare text-only tracking, visual counting, and spatial relationship tasks. Use a visual spatial relationship family: cards carry colored stickers, some clearly cross the border. Ask for a simple count, with four variants that change layout, colors, and answer. This targets a single perceptual relationship rather than relying on a trick. The dataset is authored locally and the renderer records exact geometry and expected answers.

## Validation plan
1. Generate four PNG images from structured scene definitions.
2. Independently check border intersections and expected counts, image dimensions, and file generation.
3. Inspect the rendered images at normal size for clarity and ambiguity.
4. Ask at least four unaided adults to solve each candidate; record answers and time.
5. Run each candidate six independent times on multiple frontier models with no tools and record exact model versions, prompts, answers, and results. Repeat on variants.
6. Select only candidates with human agreement and reproducible model failures; compare against the public split for duplication. Without this evidence, mark every candidate unverified.

## Constraints
Use one image per task and exact short answers. No claim of reproducible failures or human agreement may be made without observations. Do not submit or accept competition terms automatically.
