# Finite inputs for the localized mixed-boundary obstruction

Date: 2026-09-23T07:13:51+09:00
Agent: /root
Status: verified-computationally for two specified Q-algebras

The [mathematical note](../../threads/brick-semibrick-bicompact/notes/2026-09-23-071351-mixed-end-labels-force-large-extension-families.md)
defines A^+, A^±, the proposed lower labels B,P_L,I_R, and
R=ker(I_4^4->I_3), where the four components form a basis of Hom(I_4,I_3).
The finite verification constructs exactly these objects. It does not
enumerate upper modules. The all-dimension exclusion is proved separately
in the note from the following finite inputs.

## Reproduction

From the repository root:

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/brick-semibrick-bicompact/verify_localized_mixed_boundary.py
```

Backend: the source-faithful QPA Rust port through Python `qpa`,
distribution `qpa-rust` version `0.1.0`; Python `3.12.11`.
The QPA preflight passed. The run completed on 2026-09-23 at
07:09:21 +09:00, with every assertion passing. No random choices,
search cutoff or floating-point computations enter the verification.
The field is Q; modules act on row vectors, and products follow traversal
order. Exact extension of scalars gives the displayed data over C.
No positive-characteristic rank claim is made.

Local machine-readable output, ignored by Git:
`data/brick-semibrick-bicompact/localized-mixed-boundary.json`.
The program regenerates that output. QPA constructs the quotients,
modules, injectives, morphisms, kernel, cokernel, tops, Hom and Ext groups.

| Invariant | A^+ | A^± |
| --- | --- | --- |
| Algebra dimension | 71 | 64 |
| dimvec I_3 | (12,4,1,0) | (11,4,1,0) |
| dimvec I_4 | (31,12,4,1) | (26,11,4,1) |
| dim Hom(I_4,I_3) | 4 | 4 |
| dimvec coker(I_4^4->I_3) | (0,0,0,0) | (0,0,0,0) |
| dimvec R | (112,44,15,4) | (93,40,15,4) |
| dimvec top R | (112,0,0,0) | (93,0,0,0) |
| dim Hom(B,R) | 3 | 3 |
| dim Hom(B,I_3), dim Hom(B,I_4) | 1,1 | 1,1 |
| dim Hom(S_2,R), dim Hom(B,S_2) | 0,0 | 0,0 |
| dim Ext^1(B,S_2) | 3 | 3 |

The lower-label dimension vectors are (1,1,1,1), (1,4,0,0),
(0,0,4,1), with Hom matrix the 3-by-3 identity, for both algebras.
The output field `derived_Ext1_R_S2` is 4 dim R_1 - dim R_2,
giving 404 and 332. These values use the separate extension-coordinate
proof in the note; they are not independent QPA calculations of that
large Ext group. Likewise Ext^1(B,R)=0 and End(R)=k are proved in
the note rather than reported as additional backend computations.
