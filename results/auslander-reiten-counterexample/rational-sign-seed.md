# Rational sign-twisted seed and its bound-quiver presentation

Date: 2026-10-09T08:53:42+09:00
Agent: /root
Status: verified-computationally, for the finite scope below

The rational algebra C⋉(DC)_beta at q=2 has the following presentation.
There are two vertices e,f, loops x,w at e, and arrows u:e→f, t:f→e.
Paths multiply in traversal order. The relations are

    x²=0,  w²=0,  wx+2xw=0,
    utu−3xu=0,  tut−6tx=0,  utw+2wut+6xw=0.

The quotient has dimension 20 and Loewy length 6. Its presentation map
to the structure-constant algebra sends w to z* and has rank 20.
The full table, sign involution and basis comparison are specified in
[the indexed construction](../../threads/auslander-reiten-counterexample/notes/2026-10-09-085342-indexed-tachikawa-quivers-over-q.md), Section 2.

## Manifest

- Program: `experiments/auslander-reiten-counterexample/check_rational_sign_seed.py`.
- Local output: `data/auslander-reiten-counterexample/rational-sign-seed.json`
  (ignored by Git).
- Exact invocation from the repository root:

  ```text
  uv run python experiments/auslander-reiten-counterexample/check_rational_sign_seed.py --output data/auslander-reiten-counterexample/rational-sign-seed.json
  ```

- Backend: Python QPA binding, `qpa-rust` 0.1.0; Python 3.12.11.
- Run: 2026-10-09T08:48:38+09:00. Python QPA preflight passed in this session.
- Field: Q, with exact rational arithmetic. Parameter q=2. No random input.
- Ordered table basis: `e,x,y,z,u,v,t,j,f,n`, followed by its dual basis.
  The sign involution on the first ten coordinates is
  `(1,−1,−1,1,1,−1,−1,1,1,−1)`.
- Products, quotient reduction, dimension and matrix ranks are computed by
  the Python QPA binding. No GAP call is part of this verifier.

The successful output records all nonzero structure constants, the six
relations, the quotient's canonical path basis and its images in the table
basis. The checks are:

1. All 8,000 associativity triples and the multiplicative identity.
2. Multiplicativity of the sign involution on C.
3. All 400 Frobenius identities t(ab)=t(b nu(a)), where t(a,phi)=phi(1).
4. Rank 20 of the Frobenius pairing; multiplicativity of nu and nu²=1.
5. Zero trace of beta on all four C-corners.
6. Vanishing of the six defining relations under x↦x,u↦u,t↦t,w↦z*.
7. Quotient dimension 20 and rank 20 of the images of its canonical basis,
   certifying that the presentation map is an isomorphism.

The canonical path basis returned by QPA is

    e, f, x, u, t, w, xu, xw, ut, tx,
    tu, tw, wu, xut, xwu, utw, txw, twu, xutw, txwu.

This verifies the auxiliary algebra only. The final eight- and nine-vertex
algebras, connecting bimodule, counterexample module and Ext groups have not
been materialized. Their indexed definitions and all-degree justification
are mathematical arguments in the linked note and its cited proof records.
