# Finite checks for a nonprojective elliptic attachment

Date: 2026-09-23T10:55:45+09:00
Agent: /root
Status: verified-computationally over Q, for the two specified algebras

The [proof note](../../threads/brick-semibrick-bicompact/notes/2026-09-23-105317-formal-path-ratios-and-uniserial-canonical-labels.md)
defines an algebra A by adjoining a:0->1 and b:0->2 to the
36-dimensional singular elliptic encoding, with b e_2=a s_1 s_2.
Contracting the invertible arrow a gives C' with an extra arrow
w:1->2 and relation w e_2=s_1 s_2. The verifier constructs both
quotient algebras and the indicated modules using QPA.

| Invariant | A | C' |
|---|---|---|
| Dimension | 71 | 42 |
| Indecomposable projectives | (1,1,7,26), (0,1,6,21), (0,0,1,6), (0,0,0,1) | (1,7,26), (0,1,6), (0,0,1) |
| Cover kernel K of the thin augmentation brick | (0,0,6,25) | (0,6,25) |
| Top of K | (0,0,6,0) | (0,6,0) |
| dim End(B), dim Ext^1(B,B) | 1, 4 | 1, 4 |
| Images of the four basis maps K->rad B | (0,0,1,1) each | (0,1,1) each |

The attaching module has old dimension vector (1,7,26) and is
nonprojective. For the displayed module U of dimension vector
(1,1,1,5), the calculation gives End(U)=Q and

    Hom(B,U)=Ext^1(B,U)=Ext^1(U,U)=0,
    dim Hom(rad B,U)=1,
    Hom(rad B_0,U)=0.

It also checks Hom(K_0,Q)=Hom(rad P_1,Q)=0, Hom(K,Q)=Q,
Hom(M,B_0)=Q and Ext^1(M,B_0)=0, in the note's notation. The
kernel of P_0->U has dimension vector (0,0,6,21).

All coefficients are exact rationals. Modules are right modules, matrices
act on rows, and paths multiply in traversal order. Vertices are ordered
0,1,2,3 for A and 1,2,3 for C'. Backend: QPA Rust port through
`qpa-rust` 0.1.0; Python 3.12.11. The QPA preflight passed. One complete
deterministic run finished on 2026-09-23 at 10:49:00 JST. There is no
module enumeration or random input.

Regenerate from the repository root:

```bash
uv run python experiments/brick-semibrick-bicompact/verify_nonprojective_elliptic_attachment.py
```

Program: [verify_nonprojective_elliptic_attachment.py](../../experiments/brick-semibrick-bicompact/verify_nonprojective_elliptic_attachment.py).
Local output: `data/brick-semibrick-bicompact/nonprojective-elliptic-attachment.json`.
This ignored data file is not needed to recover the expected results:
the program includes all presentations and asserts every recorded invariant.

The finite check does not establish the complete model, its domain property,
or absence of arbitrary bicompact completions. Those conclusions use the
separate proof over C. No counterexample to a campaign target is certified.
