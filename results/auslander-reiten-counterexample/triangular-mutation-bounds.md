# Dimension bounds for lower-block tilting mutations

Date: 2026-10-10T06:06:36+09:00
Agent: /root
Status: verified-computationally for the fourteen proper-subset inputs and
exact rational inequalities; the tilting and dimension implications are
proved/agent in the linked note.

The fourteen proper nonempty lower-block subsets of the current
7708-dimensional triangular algebra have endomorphism-dimension lower
bounds at least **11377**. A separate full-subset inequality is strictly
greater than 7708. These are lower bounds, not the actual dimensions of
materialized tilting endomorphism algebras.

The [proof and full table](../../threads/auslander-reiten-counterexample/notes/2026-10-10-060636-lower-block-tilting-dimension-obstruction.md)
define the family and explain why residual Hom dimensions give necessary
approximation sizes. No full connecting action matrices, complete tilting
approximations, or new ARC witness were constructed.

- Program: `experiments/auslander-reiten-counterexample/check_triangular_mutation_bounds.py`.
- Input: `data/auslander-reiten-counterexample/factor-swap-core-corner.json`.
- Input SHA-256: `559e65baaaadc33ff1e0a06af1f25a148fc49d80d0bbe4afda034ff28c6e4a2f`.
- Output: `data/auslander-reiten-counterexample/triangular-mutation-bounds.json`.
- Output size: 21387 bytes.
- Output SHA-256: `3881a1c80b9e9922381844b61cb8f0387daa002f6ae986be7d00511645dbc18a`.
- Backend: Python binding to `qpa-rust` 0.1.0; Python 3.12.11; exact Q.
- Conventions: traversal-order paths; native right R^op modules represent
  mathematical left R-modules. Vertex order is (0,1,m,p).
- Native calculation: all fourteen cases completed in the discovery run,
  approximately 207 seconds. The retained output was then processed by
  the tracked program to check class matrices and rational bounds. This
  postprocessing is not an independent module calculation.

Regenerate from the repository root:

```bash
uv run python experiments/auslander-reiten-counterexample/check_triangular_mutation_bounds.py --output data/auslander-reiten-counterexample/triangular-mutation-bounds.json
```

The original checkpoint used the completed native output:

```bash
uv run python experiments/auslander-reiten-counterexample/check_triangular_mutation_bounds.py --completed-run .research-scratch/auslander-reiten-counterexample/2026-10-10-triangular-mutation/approximation_dimensions.json --output data/auslander-reiten-counterexample/triangular-mutation-bounds.json
```

The output stores the kernel vectors, approximation multiplicities, residual
Hom vectors, class-change matrices, and exact rational bounds. The expected
leading principal minors are (20,256,2048,4096); the smallest proper-subset
ceiling is 11377. The full-subset equality solution has first coordinate
-45/4, excluding a nonnegative multiplicity vector. Runtime and timestamp
metadata can change the output hash on regeneration.
