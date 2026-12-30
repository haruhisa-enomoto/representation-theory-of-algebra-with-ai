# Finite hypotheses for the localized Sklyanin boundary obstruction

Date: 2026-09-23T05:04:42+09:00
Agent: /root
Status: verified-computationally for the two specified Q-algebras

This closed verification computes path-space dimensions and the top of
the last injective for the algebras A^+ and A^± in the
[mathematical note](../../threads/brick-semibrick-bicompact/notes/2026-09-23-050442-localization-encodings-and-short-boundary-completions.md).
Both have four vertices and arrows e_i,x_i,y_i,v_i:i->i+1.
The complete relations and their deterministic construction are in
the note and the verification program. Modules are right modules,
with row-vector action and traversal-order path products.

The calculation is over Q. Exact base change transports the displayed
finite-dimensional linear-algebra data to C, as explained in the note.
It does not establish the same ranks in positive characteristic.
The all-dimension exclusion of the proposed torsion class is a separate
mathematical argument, not a module enumeration.

## Reproduction manifest

From the repository root:

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/brick-semibrick-bicompact/verify_localized_sklyanin_boundary.py
```

Backend: QPA Rust port through the Python binding, distribution
`qpa-rust` version `0.1.0`; Python `3.12.11`. The preflight passed.
The complete run was on 2026-09-23 at 05:04:05 +09:00.
There is no random input or search cutoff.

Local machine-readable output, ignored by Git:
`data/brick-semibrick-bicompact/localized-sklyanin-boundary.json`.
The program regenerates this file and asserts the hypotheses of the
obstruction. QPA performs the quotient, module, top, Hom and Ext operations.

Expected values:

| Invariant | A^+ | A^± |
| --- | --- | --- |
| Algebra dimension | 71 | 64 |
| dim P_1 | (1,4,12,31) | (1,4,11,26) |
| dim P_2 | (0,1,4,12) | (0,1,4,11) |
| dim P_3 | (0,0,1,4) | (0,0,1,4) |
| dim P_4 | (0,0,0,1) | (0,0,0,1) |
| dim I_4 | (31,12,4,1) | (26,11,4,1) |
| dim top I_4 | (31,0,0,0) | (26,0,0,0) |
| dim Hom(B,S_2) | 0 | 0 |
| dim Ext^1(B,S_2) | 3 | 3 |
| dim Hom(S_2,I_4), dim Hom(I_4,S_2) | 0, 0 | 0, 0 |

The corner C on vertices 1,2,4 has a=4 arrows at its first step,
p=31 or 26 independent paths from 1 to 4, and q=12 or 11 paths from
2 to 4. The note proves, using the computed top, that the last
C-injective I has dim Ext_C^1(I,S_2)=ap-q, giving 112 and 93.
These derived Ext values are not reported as independent QPA Ext
computations. The required inequality is 3(ap-q)>10 in both cases.
