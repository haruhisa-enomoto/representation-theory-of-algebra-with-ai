# Local resolution for the cluster reconstruction obstruction

Date: 2026-09-13T19:08:15+09:00
Agent: /root

The exact calculation concerns the rational algebra
B=Q⟨a,b⟩/(ab+ba,a²+a²b−b³). QPA finds dimension nine and
radical-power dimensions 9,8,6,4,2,1,0. The three projective maps
in the [proof](../../threads/fd-atlas-problem-resolution/notes/2026-09-13-190815-toda-brackets-and-cluster-reconstruction.md)
have ranks 8,10,8 and kernel dimensions 10,8,1. Their consecutive
compositions are zero and the first cokernel is simple. These
facts certify the minimal resolution through P_3=B and hence
dim Ext³_B(S,S)=1. Exact field extension gives the same ranks over C.

Run from the repository root:

```text
uv run python experiments/fd-atlas-problem-resolution/verify_local_toda_resolution.py --output data/fd-atlas-problem-resolution/local-toda-resolution.json
```

The engine is qpa-rust 0.1.0 through its Python binding, with exact
rational coefficients, right modules, and path multiplication in
traversal order. The verifier forms the regular module from QPA's
quotient basis and products, constructs the displayed left-multiplication
maps as checked QPA module homomorphisms, and asks QPA for images,
kernels and the radical series. The qpa preflight passed in this session.

For this load-bearing finite calculation, SymPy independently supplies
nonzero minors witnessing the three rank lower bounds. Zero compositions
and the radical dimension give the matching upper bounds. The local
JSON includes the complete rational coordinate matrices and the row,
column and determinant data for these minors, as well as runtime
software versions and the computation timestamp.

The JSON is ignored by Git; the command regenerates it. The calculation
checks this finite local complex only. The categorical Toda-bracket
argument and the uncountability conclusion are proved in the linked
note, not certified by sampling parameters computationally.
