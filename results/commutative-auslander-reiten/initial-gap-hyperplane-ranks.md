# Quadratic-image rank for the positive-gap residual

Date: 2026-10-28 03:28:13 JST
Agent: /root
Status: verified-computationally for the exact polynomial identities below.
The all-action consequence is proved in the linked note; no all-degree Ext
calculation or rational specialization of the transcendental input is claimed.

The calculation closes the missing rank assertion in the earlier residual
action family. Let F=Q(a), with a transcendental, and let H be the four-dimensional
space with the explicit basis in
[the proof note](../../threads/commutative-auslander-reiten/notes/2026-10-28-032813-positive-gap-hyperplane-rank-and-all-couplings.md).
For every hyperplane W in H, full rank of the stacked evaluation U/D->D^3
implies dim B_1 W=9.

## Exact computation

QPA constructs the eight-dimensional commutative algebra

    Q[v,x,y,z]/(v^2,z^2,xy,vx+2xz,vy+yz,vx+y^2,vy-x^2)

as a one-vertex four-loop quotient, with all commutators included. It uses
right modules; the algebra is commutative, and the paper presentation is
in column convention. The regular module and a native linear map extract
multiplication B_1 tensor B_1->B_2 in the bases (v,x,y,z) and (vx,vy,vz).
No module-category operation is reimplemented in host code.

The polynomial phi rows from the proof produce four scalar matrix pencils,
one on each affine chart of Gr(3,H). SymPy works over the exact coefficient
field Q(a). It computes all 220 maximal minors per chart, normalizes nonzero
minors by units in Q(a), and computes their Groebner ideals. It then reduces
the stacked evaluation determinant modulo that ideal.

| Omitted basis vector | Nonzero minors | Distinct normalized minors | Groebner basis | Determinant remainder |
| --- | ---: | ---: | --- | --- |
| phi_1 | 153 | 84 | h0,h1,h2 | 0 |
| phi_2 | 144 | 56 | 1 | 0 |
| phi_3 | 154 | 83 | h0,h1,h2 | 0 |
| phi_4 | 193 | 83 | h0,h1,h2 | 0 |

All four stacked determinants are nonzero polynomials. A native QPA check at
a=1 and the origin of chart two gives rank nine for both matrices. This is
only a finite calibration of the rank condition; the theorem about N uses
the transcendental field F throughout.

The field of rational functions is essential to the stated scope. Factors
in a are units; exceptional rational specializations are not certified.
The polynomial ideal identities do cover every hyperplane over any field
extension of F, rather than finitely many sampled hyperplanes.

## Reproduction and local artifact

Program: [initial_gap_hyperplane_ranks.py](../../experiments/commutative-auslander-reiten/initial_gap_hyperplane_ranks.py).

From the repository root:

```text
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/commutative-auslander-reiten/initial_gap_hyperplane_ranks.py --generate data/commutative-auslander-reiten/initial-gap-hyperplane-ranks.json
uv run python experiments/commutative-auslander-reiten/initial_gap_hyperplane_ranks.py --verify data/commutative-auslander-reiten/initial-gap-hyperplane-ranks.json
```

The generating run used qpa-rust 0.2.1 and SymPy 1.14.0, with no random
choices, and completed in about 92 seconds. The JSON contains the native
multiplication tensor, dual-row coefficients, four image matrices, distinct
normalized minors with their column subsets, Groebner bases, stacked
determinants and zero remainders. The verifier reconstructs these records
and compares them exactly; package-version labels are recorded rather than
used as compatibility locks.

Local artifact:
`data/commutative-auslander-reiten/initial-gap-hyperplane-ranks.json`
(199875 bytes).

SHA-256:
`eafd1cbc641f50fff42b032fa0b3338954940efa68ba6adc8c8aeb9d5f5d52a5`.

The artifact is intentionally gitignored. A fresh clone can reproduce it
with the program and commands above. This finite symbolic computation is
not an independent audit of the inherited all-degree module construction.
