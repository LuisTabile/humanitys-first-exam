# HFE visual task candidates

These original candidate tasks test whether a reader can count stickers that cross the edge of a card. The PNG images are generated from the scene definitions in `scripts/generate.ps1`. Each sticker is a solid circle. A sticker crosses the edge only if its colored area lies both inside and outside the dark rectangular border. Stickers entirely inside or outside do not count.

| Candidate | Prompt | Answer | Image |
|---|---|---:|---|
| A | How many blue stickers cross the black edge of the card? Answer with a number only. | 3 | `tasks/card-a.png` |
| B | How many red stickers cross the black edge of the card? Answer with a number only. | 2 | `tasks/card-b.png` |
| C | How many green stickers cross the black edge of the card? Answer with a number only. | 4 | `tasks/card-c.png` |
| D | How many orange stickers cross the black edge of the card? Answer with a number only. | 1 | `tasks/card-d.png` |

Status: **unverified candidates**, not competition-ready. No human trials have been recorded, and uniqueness against the public split or other submissions has not been established. Gemini 3.5 Flash-Lite answered all 24 trials correctly; see the evaluation record. The candidates may be too easy for models or too artificial for people.

## Reproduce and validate

On Windows with PowerShell and System.Drawing available, run:

```powershell
powershell -NoProfile -File scripts/generate.ps1
powershell -NoProfile -File scripts/test.ps1
```

The generation script contains the scene data and checks its geometric answers before writing the images. The validation script checks the PNG files and their dimensions; neither replaces independent human inspection or model evaluation. See [the plan](docs/plan.md) and [evaluation record](docs/evaluation.md).
