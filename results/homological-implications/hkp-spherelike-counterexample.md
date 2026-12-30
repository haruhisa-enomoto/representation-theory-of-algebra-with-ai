# Finite certificate for the spherelike-recognition counterexample

Date: 2026-09-27T15:08:36+09:00
Agent: /root/homological_candidates; source manifest integrated by /root

Constructing author: `/root/homological_candidates`, 2026-09-27.

Two connected gentle algebras on ten vertices have dimensions36 and33, global
dimension2, equivalent integral Euler forms, and different Arf invariants.
These finite facts accompany a separate proof that their spherelike-object
sets admit Serre-equivariant bijections over the algebraic closure of F_2.
The certificate alone does not establish the categorical bijections.

The program and local output are:

- `experiments/homological-implications/verify_hkp_spherelike_counterexample.py`
- `data/homological-implications/hkp-spherelike-counterexample/certificate.json`

Regenerate from the repository root:

```sh
uv run python experiments/homological-implications/verify_hkp_spherelike_counterexample.py
```

The author ran this fixed-instance certificate successfully. It uses the
source-faithful `qpa-rust` Python package, version0.1.0, over F_2. Quotients,
Cartan matrices, global dimensions, and gentle ribbon data are calculated by
QPA. SymPy performs only exact integer matrix operations. The QPA preflight
passed. No independent mathematical audit or owner checking was performed.

Modules are right modules, paths are multiplied in traversal order, Cartan
rows are dimension vectors of right projectives, and the Euler basis consists
of right simple modules. A zero triple `(a,b,c)` supplies two separately named
arrows `a→b→c` with zero composite. Different triples retain distinct arrows,
even when endpoints coincide. Both algebras have the three zero triples

    (1,2,5), (1,6,5), (7,6,2)

and an additional arrow7→8. The first algebra adds

    (4,8,9), (9,10,3), (10,3,4),

while the second adds

    (8,9,4), (3,9,10), (3,4,10).

The common surface has genus2, one boundary, and seven marked points. The
symplectic-basis winding pairs are `((0,−2),(0,0))` and `((0,0),(0,0))`;
the Arf invariants are1 and0. QPA's boundary word has winding+6. The certificate
also records its reversed word, of winding−6, which agrees with the APS
Poincare–Hopf convention that the surface lies to the right of the boundary.
The complete permutation, mark, boundary, and basis data are in the JSON output.

The Euler congruence uses the map U that fixes e1,e2,e5,e6,e7 and satisfies

    U(e3)  = e4 − e10,
    U(e4)  = e10,
    U(e8)  = e3 + e4 + e8 + e10,
    U(e9)  = −e3 − 2e4 + e9,
    U(e10) = e3 + e4.

The program checks det(U)=1 and U^t E_0 U=E_1, as well as C_i E_i=I. The
displayed quadratic monomial relations do not overlap, so their simple-module
projective resolutions have length at most2 over any field. Nonzero paths form
a field-independent basis. This explains the extension of the finite algebra
and Euler data to the algebraic closure. The surface data are integer
combinatorics and likewise do not depend on the field.

The non-equivalence uses the complete gentle derived classification of
Amiot–Plamondon–Schroll1904.02555v3. The separate categorical argument uses
OPS1801.09659v7's arc and band model and Lekili–Polishchuk1801.06370v5's
classification of line fields. The exact target is the formal conjecture in
Hochenegger–Kalck–Ploog1502.06838v4, `spherelike-rt.tex:222–240`.

## Proof record and output manifest

The [full constructing proof](../../threads/homological-implications/notes/2026-09-27-150836-counterexample-to-spherelike-derived-recognition.md)
is preserved without an independent audit or lead mathematical recheck.
The frozen author proof has SHA256
`1aa92587edb721fa1fec577b47c3a5d0a963a95c2afdcf01b05ae939a68f74cf`.

All local outputs are under
`data/homological-implications/hkp-spherelike-counterexample/`:

| File | SHA256 |
|---|---|
| `certificate.json` | `6870571d06aa2496d701197fba4944d751d0d77f5d6028daa58fb6daf5dc91b7` |
| `citations-initial.json` | `bc7937c863185e36e3d89ea204393a5302f82fa2918d93da88f28d3fa960e242` |
| `citations-openalex-corrected.json` | `9b9d9c3b6ba4bb73eea9dc1a59e2a28fada5c45f0d822d530306f3991d626889` |

The two citation outputs were copied from the earlier same-day discovery
queries. Their generation commands are:

```sh
uv run python tools/reference_citations.py arxiv:1502.06838 --json
uv run python tools/reference_citations.py doi:10.1007/s00209-018-2075-4 --provider openalex --json
```

The initial query resolves Semantic Scholar correctly (12/12), but its
OpenAlex identity and DOI are wrong and must not be used as evidence.
The second query repairs OpenAlex to W1511658005 (6/6). Both snapshots
are retained to make that correction explicit. The full note records
the later primary sources screened and remaining coverage limits.
