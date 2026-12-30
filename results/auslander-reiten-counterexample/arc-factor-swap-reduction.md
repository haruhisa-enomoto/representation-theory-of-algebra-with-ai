# Finite checks for the factor-swap ARC reduction

Date: 2026-10-09T12:30:53+09:00
Agent: /root

The [proof note](../../threads/auslander-reiten-counterexample/notes/2026-10-09-123053-factor-swap-arc-reduction.md)
constructs the ARC algebra of dimension 28476. Its all-degree assertion
has proved/agent status. This manifest describes only finite computation.

## Reproduction and conventions

Run from the repository root:

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/auslander-reiten-counterexample/check_arc_factor_swap_reduction.py --output data/auslander-reiten-counterexample/arc-factor-swap-reduction.json
```

The input is `data/auslander-reiten-counterexample/tensor-first-core.json`;
regeneration is documented in [its manifest](tensor-first-core.md).
The backend is Python QPA, package qpa-rust 0.1.0 under Python 3.12.11, with exact rational
coefficients. Paths multiply in traversal order. The small corner test
uses right modules, with the ordered projective summands ef,fe,ff.
The generator is deterministic and uses no GAP calls. The run completed
in approximately 35 seconds; the certificate records its Python version.

## Verified finite scope

The program checks that the 200-dimensional core's factor interchange
preserves all defining relations and is an involution. It computes its
corner dimensions and the four fixed-corner traces [[8,4],[4,4]] using
QPA quotient products and coordinates.

The equivariant Euler identity for F is an input from the proof. Arithmetic
from that identity gives traces [[−64,−48],[−48,−32]], diagonal-corner
dimension 190, connecting-corner dimension 28096, final dimension 28476,
and displayed module dimension 110. The corresponding symmetric trivial
extension has dimension 56952. These are proof-dependent arithmetic,
not computations of large action matrices.

Separately, QPA constructs the ordinary 44-dimensional corner of C⊗C
by the endomorphism algebra of the selected projectives. It computes
minimal projective terms through degree three and obtains self-Ext
dimensions (1,0,0,1) for the ff-simple. This is a finite obstruction to
that candidate seed.

The local JSON records the involution on generators, the diagonal of its
matrix in the core basis, the old and new corner matrices, the arithmetic
consequences, and the minimal projective types for the failed candidate.
No unrestricted Ext calculation, final ARC multiplication table, full
quiver, or minimal relation count is certified by this program.
