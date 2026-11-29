# Verification records

- `final.local.out` is the unedited output of the local Lean 4.36.0 check-only run. `printed-types.json` records the printed type of each of the 17 audited theorems. `return-replay.log` reports an exact packet, type and permitted-axiom comparison.
- `lake-build.log` records the local package build. Mathlib's module-system compatibility warnings do not replace or invalidate the individual kernel results.
- `validation.csv` reports 451 deterministic finite, symbolic, integrity and record checks across all 44 targets. `python-replay.log` counts them by target. Open research obligations are identified in the exercise.
- `chains_L*.log`, `weak_su*.log`, the spectra and slice logs and `arithmetic.log` record the experiment invocations. Complete numerical results, parameter settings and seeds are in the data directory.
- GitHub <https://github.com/teknoquants/W2c-Z-Integrated> and DOI <https://doi.org/10.5281/zenodo.24647933> are the release identifiers. A separate author-hosted transcript is pending. A hosted return can be checked using `scripts/check_return.py` without replacing the retained local record.
