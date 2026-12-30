# Computation: exact span ranks in the ARC certificates

Date: 2026-10-10T03:26:59+09:00
Agent: /root
Status: verified-computationally over Q in the stated finite scope

QPA's `module.element_space(vectors).basis()` discards zero vectors but
does not remove dependencies between the entered generators. Five ARC
programs used its length as a rank. They now use
`lib/module_linear_algebra_qpa.py`, which selects independent vectors
through QPA's exact span-membership solver. This was a caller error, not
a defect in the Python QPA engine. No GAP call was made.

The corrected programs passed the following checks, from the repository root:

```bash
uv run pytest -q tests/test_module_linear_algebra_qpa.py tests/test_two_term_complexes_qpa.py
uv run python experiments/auslander-reiten-counterexample/check_arc_8536_quotient.py --verify data/auslander-reiten-counterexample/arc-8536-quotient.json
uv run python experiments/auslander-reiten-counterexample/check_arc_7708_quotient.py --verify data/auslander-reiten-counterexample/arc-7708-quotient.json
uv run python experiments/auslander-reiten-counterexample/check_stable_transport_bounds.py --verify data/auslander-reiten-counterexample/stable-transport-bounds.json
uv run python experiments/auslander-reiten-counterexample/check_weak_compatible_boundaries.py
uv run python experiments/auslander-reiten-counterexample/check_stable_mutation_row_dimensions.py --output data/auslander-reiten-counterexample/stable-mutation-row-dimensions-rank-recheck.json
```

The reusable-library tests passed in all 15 cases. They include dependent
nonzero generators, rational and prime coefficients, zero-dimensional
vertices, the distinction between a vector span and a generated submodule,
and a null-homotopy parameterization with dependent nonzero images.
The shared two-term-complex helper now uses the same span routine when
preparing its null-homotopy ideal.

The 8536 and 7708 certificate verifiers passed in 29.84 and 327.65 seconds.
Both socle-action ranks are still one. The 7708 calculation has just one
input vector, so dependence could not affect its original assertion.
The two transport-bound certificates are unchanged. The outgoing arrow
in the arbitrary-boundary calculation still has rank six.

The full fourteen-mutation calculation passed in 483.46 seconds. After
omitting its `date` and `elapsed_seconds` fields, its output is exactly
equal to the original JSON, including every stored matrix and invariant.
The lower bounds therefore retain their original scope: fourteen specified
unquotiented transports, not all possible mutations or reductions.

New local output:
`data/auslander-reiten-counterexample/stable-mutation-row-dimensions-rank-recheck.json`.
Size: 49591 bytes. SHA-256:
`c11031266370807d50195c029aa3e4ff24c3a462105250bdec8d8863b8374a75`.
The regenerated `weak-compatible-boundaries.json` is described in its
[updated manifest](weak-compatible-boundaries.md). The two ARC certificates
and the original transport and mutation data were not overwritten.

Backend: Python QPA (`qpa-rust` 0.1.0), Python 3.12.11. Right modules,
traversal-order paths, and exact rational coefficients are used in the
research calculations. The helper tests also use GF(2) and GF(5).
These finite checks do not replace the all-degree mathematical arguments
or constitute an independent audit.
