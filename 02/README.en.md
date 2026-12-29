# 02 · Glimmer

The first attempt keeps the count and breaks the order. Expect [3, 1, 2]. The exercise is deterministic. See [Strata](Strata/README.en.md) for a live reviewer. The log is historical.

[Video](https://youtu.be/dt7BVrXU7lE) · [Español](README.md)

## Review the failure with two models

Run the commands below from folder 02 with Python 3.8 or later. The exercise works offline without model weights. For a live manual review, follow these steps.

1. Ask Qwen to remove duplicates from `[3,1,3,2,1]` in first-seen order. If it succeeds, use the example failure in `reto.py`.
2. Give Glimmer only the goal, input, expected output and actual output. Ask for one short hint.
3. Bring the hint back to the same Qwen conversation. Check for `[3,1,2]`. Repeat with `[9,4,9,1]` and expect `[9,4,1]`.

~~~powershell
python reto.py
python reto.py revisar
python reto.py corregir
~~~

## Upstream projects

- [Niko1221/Strata](https://github.com/Niko1221/Strata)
