# Inverted label pilot plan

Draw ten upright jars with identical, large printed labels. Some labels are rotated 180 degrees while the jars remain upright. Ask for the number of upside-down labels, with four different layouts and totals. Keep the labels readable and distinguish them from the jars' orientation.

Verify the rotation of each rendered label independently from image pixels and inspect the image. Screen free-tier Gemini with isolated image-and-prompt calls; repeat errors and rewordings only if warranted, and test a stronger model before recommending the task. Search for related rotation benchmarks and public HFE overlap, and conduct independent human trials before considering submission.

After the initial screen revealed a large wording effect, compare two controlled prompt edits: remove `HONEY` from the original wording and add `HONEY` to the alternate wording. Keep the image and all other text unchanged within each comparison, and record each request and response. This is exploratory and does not replace independent held-out prompts or stronger-model evaluation.
