# Binary relation deformations of the three-Kronecker orientation atom

Date: 2026-08-11T22:07:11+09:00
Agent: codex
Status: verified-computationally

## Question and exact scope

The known three-Kronecker orientation atom is a 31-dimensional basic algebra
with five simples and Cartan determinant `-1`, but a simple module has an
exact syzygy-doubling recurrence.  To test a relation-level analogue of the
local coherence twist in arXiv:2608.09777v1, independently retain or delete
the second term in each of its seven closing binomial relations.

This gives exactly `2^7=128` quotient presentations over `GF(2)`.  The
computation covers every one of those presentations; it says nothing about
other lower terms, other quivers, or other coefficient fields.

## Conventions and implementation

- Field: `GF(2)`.
- Module side: right modules.
- Path products use QPA traversal order.
- Backend: the `qpa` Python binding to the source-faithful Rust QPA port.
- QPA preflight: passed, with incidental port commit
  `d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`.
- Program:
  [`three-kronecker-atom-relation-deformations-gf2.py`](../../experiments/cartan-determinant-counterexample/three-kronecker-atom-relation-deformations-gf2.py)
- Machine-readable output:
  `data/cartan-determinant-counterexample/three-kronecker-atom-relation-deformations-gf2.json`
  (local and ignored by Git; 143656 bytes in the recorded run).
- Exact command from the repository root:

  ```text
  uv run python tools/research_preflight.py --profile qpa
  uv run python experiments/cartan-determinant-counterexample/three-kronecker-atom-relation-deformations-gf2.py --output data/cartan-determinant-counterexample/three-kronecker-atom-relation-deformations-gf2.json
  ```

The run is deterministic and uses no random seed.  The program reconstructs
all algebras and fails immediately if any dimension, Cartan matrix, or
recurrence assertion changes.

## Result

Every one of the 128 presentations is 31-dimensional and has the same Cartan
matrix

```text
2 3 0 1 1
3 2 1 1 2
0 1 1 1 0
1 1 0 1 1
1 2 2 2 1
```

whose determinant is `-1`.  Thus the whole binary coefficient cube is flat
at the level relevant to the Cartan target.

For the first simple right module `S`, every cell has

```text
dimvec Omega^2(S) = (6,2,2,2,4),
dimvec Omega^4(S) = (12,4,4,4,8),
Omega^4(S) ~= Omega^2(S) direct-sum Omega^2(S).
```

The second syzygy is nonzero and nonprojective.  Hence the displayed direct-
summand recurrence proves that `S` has infinite projective dimension in every
cell, so all 128 algebras have infinite global dimension.

## Interpretation

Switching these seven closing terms successfully preserves the negative
Cartan orientation, but it does not alter the homological transition carrying
the obstruction: the same doubling recurrence survives verbatim throughout
the parameter cube.  A successful deformation of this atom must change the
leading relative-kernel dynamics, not only the displayed lower closing terms.
