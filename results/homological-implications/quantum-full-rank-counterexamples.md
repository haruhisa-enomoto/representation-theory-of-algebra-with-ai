# QPA verification of two quantum full-rank counterexamples

Date: 2026-09-11T10:17:10+09:00
Agent: /root
Status: verified-computationally over Q through self-Ext degree twelve

The [proof note](../../threads/homological-implications/notes/2026-09-11-101710-quantum-full-rank-self-orthogonal-counterexamples.md)
proves all-degree self-orthogonality, failure of the Wakamatsu-tilting
property for the first module, and nonfaithfulness of the second. The
finite computation checks the concrete rational witnesses; infinite
projective dimension and all-degree vanishing are symbolic conclusions.

Engine: Rust QPA through its Python binding, distribution `qpa-rust` 0.1.0.
The session's `qpa` preflight passed. Field: Q, q=2,t=1. There are no
random inputs. Modules are RIGHT modules, matrices act on row vectors,
and paths multiply in traversal order.

The builder encodes left modules over
S=k<x,y>/(x^2,y^2,xy+2yx) as right modules over S^op, with relation
yx+2xy=0. QPA's native endomorphism output uses traversal-order
composition, opposite to ordinary composition. At t=1 the anti-involution
x<->y induces a duality fixing the isomorphism classes of S and C(1),
so End_S(S direct_sum C(1)) is isomorphic to its opposite, preserving
the two summand idempotents. Thus its native output represents the
same two-vertex construction up to this isomorphism. The later triangular
algebra and its modules are constructed directly on that output.

The ten-dimensional presentation has vertices v1,v2 and arrows

    a1:v1->v1, a2:v1->v2, a3:v2->v1,

with the following relations:

    a1^2,
    2*a1*a2*a3+a2*a3*a1,
    -1/2*a1*a2+a2*a3*a2,
    a3*a1*a2,
    1/4*a3*a1+a3*a2*a3.

The fourteen-dimensional presentation adds a vertex new, an arrow
b0:new->v1, and relations b0*a1*a2 and b0*a2*a3.
In this presentation the annihilator of Z is exactly k*(b0*a2).

| Quantity | B and T | Gamma and Z |
|---|---:|---:|
| Algebra dimension | 10 | 14 |
| Number of simples | 2 | 3 |
| Module dimension | 7 | 14 |
| Nonisomorphic indecomposable summands | 2 | 3 |
| Annihilator dimension | 0 | 1 |
| Each self-Ext dimension, degrees 1--12 | 0 | 0 |

The summand dimension vectors are (4,2),(0,1) over B and
(4,2,0),(0,1,0),(4,2,1) over Gamma. The verifier also checks that the
first B-summand is projective, injective and faithful, and that Hom
vanishes in both directions between the two B-summands. It checks that
the one-dimensional annihilator in the second example squares to zero.

The builder computes a minimal left add(T)-approximation of B, checks
that it is monic, takes its three-dimensional cokernel U, and computes
the next approximation g. It checks that the target is isomorphic to P
and that ker g has dimension one. The presentation of Gamma is obtained
with QPA's annihilator computation on its faithful regular representation.
The verifier then reloads just the saved quivers, relations and summand
matrices and checks the displayed finite invariants. This reload uses the
same QPA engine; it is not an independent mathematical implementation.

Exact commands from the repository root:

```sh
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/homological-implications/quantum_full_rank_counterexamples.py --build > data/homological-implications/quantum-full-rank-verification.json
uv run python experiments/homological-implications/quantum_full_rank_counterexamples.py
```

Both generation with verification and the separate saved-certificate
verification passed. The local output manifest is:

- `data/homological-implications/quantum-full-rank-counterexamples.json`:
  exact rational presentations and module matrices, the approximation
  data, conventions, bounded scope, and runtime engine version.
- `data/homological-implications/quantum-full-rank-verification.json`:
  verification output with the invariants in the table and all twelve
  self-Ext dimensions for each witness.

Both files are ignored local data. The tracked builder regenerates them
from the stated inputs. Its default invocation verifies the saved
certificate without rerunning the endomorphism-algebra construction.
