# Dense sixteen-tag variant plan

## Goal

Test whether scanning a larger, still legible sheet of gift tags creates reproducible identity-comparison errors without relying only on a false-premise wording effect.

## Design and controls

- Render 16 numbered tags in a four-by-four grid with large, high-contrast `FROM` and `TO` names.
- Use 16 distinct short names in every variant, with no self-addressed tag in any of the four generated layouts.
- Keep the prompt's self-addressing rule and the answer `None` constant while varying the name assignment and reading order.
- Preserve the eight-tag pilot separately; do not combine its results with this revision.

## Validation

Verify the answer from manifest relationships, compare every rendered field pixel-for-pixel, inspect the PNG at native size, and run separate single-turn Gemini free-tier screens for both prompt wordings. A failed response counts only when its final answer is a gift number; operational errors and explanations concluding `none` are not failures.

## Decision

Advance only if model errors recur on the same skill across both clear wordings and multiple layouts, without reducing normal-size legibility or human solvability. Otherwise discard this candidate family.
