# Finite checks for the triangular Boolean-lattice counterexample

Date: 2026-09-25T11:33:29+09:00
Agent: /root (Codex)
Status: verified-computationally, in the finite scope below

## Mathematical role

The [symbolic proof](../../threads/reflexive-categories/notes/2026-09-25-113329-seven-dimensional-boolean-counterexample.md)
constructs a seven-dimensional algebra A over any characteristic-two field
whose reflexive completion is infinite and whose full representative poset
is a complete Boolean lattice. This computation checks the presentation,
dual conventions, periodicity, and Hom formulas on specified inputs over F₂.
It neither enumerates all modules nor verifies the infinite lattice statement.

The algebra has vertices 1,2, loops x,y at 1 and a:2→1, with relations
x²=y²=0, xy=yx, ax=0. All modules are right modules; vectors act as rows
and path multiplication follows traversal order.

## Exact scope and outcome

The algebra has dimension 7, with indecomposable projective dimension
vectors (4,0) and (2,1).

For a finite F₂[t]-module V of dimension d with t-matrix T, L(V) has
dimension vector (2d,0), with x-matrix [0 I;0 0] and y-matrix [0 T;0 0].
The eight inputs are:

| Primary polynomial p | Exponents n in V=F₂[t]/(p^n) | Dimensions d |
| --- | --- | --- |
| t | 1,2,3 | 1,2,3 |
| t+1 | 1,2,3 | 1,2,3 |
| t²+t+1 | 1,2 | 2,4 |

For all eight:

- the regular dual has dimension vector (2d,d);
- the double dual has dimension vector (2d,0) and is isomorphic to L(V);
- the first syzygy is isomorphic to L(V);
- Ext¹ to both indecomposable projectives is zero;
- the stable endomorphism space has dimension 2d.

All 64 ordered pairs satisfy

    dim Hom_A(L(V),L(W)) = (dim V)(dim W) + h,
    dim Hom̲_A(L(V),L(W)) = 2h,

where h=deg(p) min(n,m) in the same primary component and h=0
between different components. The factoring-through-projectives space
is computed by QPA, separately from the Hom space.

Three additional modules have unequal module and double-dual dimension
vectors:

| Module | Dimension vector | Double-dual dimension vector |
| --- | --- | --- |
| Simple at 1 | (1,0) | (3,1) |
| Simple at 2 | (0,1) | (0,0) |
| Old-vertex B/(x) | (2,0) | (6,2) |

The isomorphism check for the positive examples is not a stand-alone test
of canonical evaluation. The symbolic proof establishes reflexivity by
calculating the evaluation itself and by totally acyclic resolutions.

## Reproduction and certificate

Program:
[verify_triangular_tube_lattice.py](../../experiments/reflexive-categories/verify_triangular_tube_lattice.py)

Run from the repository root:

    uv run python tools/research_preflight.py --profile qpa
    uv run python experiments/reflexive-categories/verify_triangular_tube_lattice.py --write-certificate
    uv run python experiments/reflexive-categories/verify_triangular_tube_lattice.py

Local, untracked certificate:

    data/reflexive-categories/triangular-tube-lattice.json

SHA-256 for this run:

    bf8f1684717e829c308295389f3eb5485dcdb020b0f0382c9a44fa90ef77aae1

The JSON contains the presentation, all operator matrices, package metadata,
dual and syzygy invariants, and all three 8×8 dimension tables. The default
verifier validates those fixed inputs and checks the certificate against
QPA. It performs no search. All stated expected formulas are also asserted
when creating the certificate.

Backend: source-faithful QPA Rust engine via Python, package qpa-rust 0.1.0;
Python 3.12.11; exact GF(2). The QPA preflight, certificate generation,
and certificate verification passed. Agreement with the symbolic calculation
is the mathematical cross-check; no claim of a separate independent software
implementation is made.
