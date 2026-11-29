# Lean project

Use the precise toolchain in `lean-toolchain` and the pinned Mathlib release and dependency commits in `lake-manifest.json`. With elan and network access on a new machine, run the following inside this directory.

```sh
lake exe cache get
lake build
lake env lean CheckOnly.lean
```

From the release root, `python scripts/formal_audit.py --run` rebuilds and records the stand-alone local run. `python scripts/formal_audit.py` replays the retained record without invoking Lean. `statements/` holds locked theorem headers, definitions, structures and imports with a marker per proof body. The replay restores those markers and checks exact bytes and SHA-256. A preliminary statement draft used the reserved token lambda as an identifier. The typechecked frozen version uses `lam` with the same algebraic statement.

| Module | Checked theorems | Scope |
|---|---:|---|
| Geometry | 6 | Finite-energy positivity, Bass quadratic and reciprocal factor, primitive-error estimate, trial-energy and variance algebra |
| Arithmetic | 3 | Finite plateau lower bound and two actual Chebyshev error equivalences |
| Embedding | 5 | Local limit from bad-ball proportions, collapse and zero-free implications, canonical factor, weighted zero sum |
| Transfer | 3 | Asymptotic plateau obstruction, actual zeta exclusion under the postulate, and existence equivalence |

The arithmetic half-plane product identity and nonvanishing are explicit inputs. The packet audits all 17 theorems for standard kernel axioms. The probability laws, graph counting and analytic identifications established in the written exercise are indicated in its proof index. A hosted transcript may be added under its own filename after an author-run hosted check.

From the release root, export the packet with `python scripts/make_packet.py --out W2cZ-packet.lean`. Check any saved return using `python scripts/check_return.py YOUR-RETURN.out --packet W2cZ-packet.lean`. The validator compares every printed type with the kernel-produced types retained in `records/printed-types.json`.
