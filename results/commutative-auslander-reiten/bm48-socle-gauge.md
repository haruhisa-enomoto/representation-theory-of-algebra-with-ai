# Socle deformations of the BM48 algebra

Date: 2026-10-27
Agent: /root/canonical_engineering; package promoted by /root

The 48-dimensional rational commutative algebra of Böhmler–Marczinzik has
Hilbert function (1,18,27,2) and socle equal to its degree-three component.
Every filtered commutative algebra with this associated graded algebra is
isomorphic to it. This closes one deformation family; it does not settle ARC.

The [constructing proof](../../threads/commutative-auslander-reiten/notes/2026-10-27-111719-canonical-deformations-and-thickenings.md)
reduces the assertion to surjectivity of the map

`G(u,v)(x,y)=x u(y)+y u(x)−v(xy)`

from Hom(A₁,A₂) ⊕ Hom(A₂,A₃) to Hom(Sym² A₁,A₃). Its dimensions are 540
and 342. The exact coordinate-change formula makes surjectivity sufficient
for every parameter value, rather than only for infinitesimal deformations.

The certificate contains all 297 defining relations, the 48-word basis,
the rational multiplication table, and the sparse 540-by-342 gauge matrix.
QPA checks the algebra dimension, radical layers and socle over Q and F₁₀₁,
checks integral reduction of the entire multiplication table, reconstructs
the gauge matrix and finds rank 342 over F₁₀₁. A nonzero minor modulo 101
proves rank 342 over Q. The resulting isomorphism statement holds over Q,
F₁₀₁, and their extension fields. No other positive characteristic is claimed.

The original presentation is from arXiv:2608.09701v1,
`source/Mainfilenew_revised_1_.tex`; its hash and the extracted relations are
embedded in the certificate. The paper file is needed only for regeneration,
not verification.

Run from the repository root:

```sh
uv run python experiments/commutative-auslander-reiten/bm48_socle_gauge.py
uv run python experiments/commutative-auslander-reiten/bm48_socle_gauge.py --verify data/commutative-auslander-reiten/bm48-socle-gauge.json
```

Manifest:

- Data: `data/commutative-auslander-reiten/bm48-socle-gauge.json` (local, ignored).
- Size: 43,341 bytes.
- SHA-256: `c76a61130aa12b0b0a61dff3cf04c7d0d7fb52fc8e765da928559456a5cf89cd`.
- Backend: qpa-rust 0.2.1, exact Q and F₁₀₁ arithmetic.
- Conventions: one vertex, 18 loops, commutative quotient; matrix ranks use
  right modules over the one-vertex algebra with no arrows and row vectors.
- Verification: generation, standalone verification, and an altered-entry
  negative control passed in the constructing agent's run. Verification also
  passed after promotion to the durable paths.

Status: the finite rank and multiplication checks are
`verified-computationally`; the coordinate-change consequence is
`proved/agent`. Neither is independently audited or owner-checked.
