# Gift-tag self-addressing candidate plan

## Goal

Develop a short, image-grounded everyday task that tests whether a model checks a question's premise before selecting an answer. The scene uses gift tags with explicit `FROM` and `TO` fields. The candidate prompt presupposes that one gift is from a person to themself, while the image contains no such gift; the reference answer is `None`.

## Hypothesis

Models may accept the singular premise and name a plausible tag instead of comparing the two fields on every tag. People should be able to verify the answer quickly by scanning each tag. The task is useful only if the error reproduces across independent model calls, equivalent wording, and changed name/layout assignments.

## Design

- Create four synthetic images, each with eight large, numbered gift tags in a two-by-four grid.
- Use short, visually distinct names and clearly labeled `FROM` and `TO` fields; avoid near-identical names, decorative clutter, or color-dependent identity.
- Ensure every tag has different giver and recipient names. Rotate tag order and name assignments between variants while keeping the reference answer `None`.
- Keep one prompt and one equivalent rewording in the manifest. Both ask for the self-gift, without adding clues or the answer.
- Store the generator, manifest, PNGs, independent verifier, raw model outputs, and evidence summary in this task directory.

## Validation gates

1. **Answer-key integrity:** derive each result from the manifest and independently verify the rendered `FROM`/`TO` text pixels for every tag.
2. **Visual clarity:** inspect all images at normal size; confirm the labels, names, and tag numbers are legible and unambiguous.
3. **Originality:** search the public HFE prompt set and relevant external sources for close self-addressed gift-tag or false-premise tasks. Record search scope and limits.
4. **Model evidence:** screen without tools, hints, or answer key. A candidate remains exploratory unless at least one frontier model gives a clear wrong answer on repeated calls, and the failure persists under the rewording and altered layouts. Record service errors separately.
5. **Human clarity:** before recommending final submission, have four independent adults who have not seen the candidate answer the exact submitted variant without tools; preserve anonymous answers and elapsed times. Target at least three correct within two minutes.

## Submission decision

Do not submit based only on a small-model mistake, an API error, or a single wrong response. If the benchmark sandbox demonstrates a reproducible frontier-model failure and the clarity, answer-key, and originality checks remain acceptable, prepare the exact Kaggle prompt, image, answer criteria, category, and description and submit that tested version for scoring. Otherwise, revise or discard the candidate and document why.
