# Exact Hom matrix for the shared kernel-three source

Date: 2026-10-25T05:35:11+09:00
Agent: /root; module-action encoding by /root/geometric_orientation
Status: verified-computationally, over GF(7) for the eight specified modules

## Scope and construction

The [ordinary source and shared evaluators](../../threads/cartan-determinant-counterexample/notes/2026-10-25-053511-a-three-dimensional-coefficient-kernel-restores-the-negative-cartan-unit.md)
specify T, R, B and G=P0+P1+P2+Z+S2+E1+E2'+A. The computation
constructs those eight actual right B-modules, validates their actions,
and computes all 64 Hom dimensions. This is a single structurally
specified input, with no search over sizes or parameters.

QPA constructs the 11-dimensional coefficient quotient T, performs its
products, constructs the ordinary multiplication-table quotient B,
validates the modules and computes their Hom spaces. Python assembles
the stated structure coefficients and literal graph bases. It supplies
no independent Hom solver, kernel algorithm or module decomposition.

Products of paths follow traversal order. Matrices act on right modules
by row vectors. The source-Hom matrix has source objects in rows;
transposing to the thread's other Cartan convention leaves its determinant
unchanged. Split basicness is supplied by the constructing proof, not
inferred from matrix size.

B is represented using three vertex idempotents and one redundant arrow
for each of its 113 nonidempotent basis vectors. The 4206 composable
quadratic multiplication relations include linear terms. This exact
finite quotient has dimension116; this redundant presentation is not
claimed admissible. No resolution algorithm requiring admissibility is
used in this computation.

## Reproduction

- Program: [2026-10-25-kernel-three-shared-hom.py](../../experiments/cartan-determinant-counterexample/2026-10-25-kernel-three-shared-hom.py)
- Backend: qpa-rust 0.2.1, Python 3.12.11
- Field: exact GF(7); deterministic input, no random seed
- Command from repository root:

```text
uv run python experiments/cartan-determinant-counterexample/2026-10-25-kernel-three-shared-hom.py
```

The program writes and checks the full computed matrix, saving it before
an agreement assertion can fail. Integer fraction-free elimination on
that matrix computes its determinant. The promoted program completed
successfully in approximately 1.3 seconds on 2026-10-25T05:33:39+09:00.

## Output and decisive invariants

Local output: `data/cartan-determinant-counterexample/2026-10-25-kernel-three-shared-hom.json`.
SHA256: `8fbbdc39a2f27b2d5edf4306a12a74eadab246dc8a0553ce06a56284cfc8659e`. The timestamp field changes on regeneration; compare
the mathematical invariants rather than requiring a byte-identical file.

The module dimensions in the displayed order are
40,37,33,2,1,46,35,11, summing to205. All 64 entries equal the symbolic
matrix in the source note. Their sum is536 and the determinant is−1.
The output also records dimension vectors, presentation size, engine
version, field and exact scope. No separate data input is required to
regenerate it.

## Consequence and limitation

This verifies the stated Hom matrix over GF(7). It does not compute global
dimension. The [symbolic return argument](../../threads/cartan-determinant-counterexample/notes/2026-10-25-053511-the-common-domain-row-and-first-source-force-an-infinite-resolution.md)
separately proves infinite global dimension over Q and GF(7), at status
proved/agent, not independently audited or owner-checked. Thus this
negative-unit algebra is not a counterexample to CDC.
