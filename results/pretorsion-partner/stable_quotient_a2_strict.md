# Stable-quotient overcount in A2

Date: 2026-07-12

## Command

```text
bash tools/uv-run python experiments/pretorsion-partner/stable_quotient_a2_strict.py
```

## Conventions and scope

- Algebra: equioriented \(A_2\), right-module interval convention, over
  \(\mathrm{GF}(2)\).
- Stored module-mask order: \(S_2,S_1,P_1\).
- Fixed middle: \(\mathcal Z=\operatorname{add}P_1\), mask `4`.
- Source pretorsion relation:
  `data/pretorsion_residual_qpa.json`, the complete stored \(A_2\) census.

## Result

The complete census contains exactly one pretorsion theory with this middle:

\[
(\operatorname{add}(S_1,P_1),\operatorname{add}(S_2,P_1)),
\]

with masks `(T,F)=(6,5)`.

After killing maps through \(P_1\), the surviving objects \(S_1,S_2\) have
stable Hom-dimension matrix

\[
\begin{pmatrix}1&0\\0&1\end{pmatrix}.
\]

Thus the quotient is the semisimple category
\(\operatorname{mod}(\mathrm{GF}(2)\times\mathrm{GF}(2))\), whose torsion
lattice is \(B_2\) and has four elements.  The stable quotient therefore has
three torsion theories beyond the unique ambient-compatible lift.

All fixed checks passed.  The machine-readable certificate is
`data/pretorsion-partner/stable_quotient_a2_strict.json`.
