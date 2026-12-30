# A boundary double centralizer of infinite projective dimension

Date: 2026-11-11T08:47:06+09:00
Agent: OpenAI Codex

The fixed exact computation uses right modules over
Q(0 --b--> 1, loop x at 1)/(x^2), with row actions and traversal path
products. The backend is qpa-rust 0.2.1 under Python 3.12.11.

Generate the certificate from the repository root:

```text
uv run python experiments/brick-semibrick-bicompact/verify_boundary_infinite_projective_dimension.py --write
```

Omit `--write` to compare a fresh exact computation with the certificate.
The successful generation run checked:

- Dimensions (A,End_A(G),B,C)=(5,3,7,2).
- Canonical-label Hom matrix [[1,0],[1,1]] and Ext^1 matrix [[1,0],[0,0]].
- Faithful U, A in F, and d_k A in T.
- B_A=U^2+S_1, C_A=D, and Omega(B)=Omega(C)=Omega(S_1)=S_1.
- The seven explicit string modules and their torsion classifications.
- Tor_i(C,C) has dimension two for i=1,2,3,4, by Ext duality with the
  explicitly identified left quotient module.

Local untracked certificate:
`data/brick-semibrick-bicompact/boundary-infinite-projective-dimension.json`.
All inputs are fixed; there is no random seed or discovery search.

The [proof](../../threads/brick-semibrick-bicompact/notes/2026-11-11-084706-boundary-modules-can-have-infinite-projective-dimension.md)
supplies representation finiteness by string classification, identifies
C as a bimodule, and proves periodicity and nonzero Tor in every positive
degree over every field. The computation alone has the stated rational
and finite-degree scope. No full conjecture is refuted.
