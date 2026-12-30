# Fixed-T meet-semidistributivity failure in fork A3

Date: 2026-07-12

## Command

```text
bash tools/uv-run python experiments/pretorsion-partner/fixed_t_fork_meet_sd_failure.py
```

## Conventions and scope

- Quiver: \(1\to2\), \(1\to3\), over \(\mathrm{GF}(2)\).
- Stored module-mask order:
  \(S_3,S_2,S_1,M_{13},M_{12},P_1\).
- Fixed first half:
  \(\mathcal T=\operatorname{add}(S_1,M_{13},M_{12},P_1)\), mask `60`.
- Source: the complete stored fork-\(A_3\) pretorsion relation in
  `data/pretorsion_residual_qpa.json`.

## Result

The fixed-\(\mathcal T\) partner lattice has fourteen elements.  For middle
masks

\[
a=32=\operatorname{add}P_1,\quad
b=8=\operatorname{add}M_{13},\quad
c=16=\operatorname{add}M_{12},
\]

the exact lattice calculation is

\[
a\wedge b=0=a\wedge c,
\qquad
b\vee c=56=\operatorname{add}(M_{13},M_{12},P_1),
\]

and therefore

\[
a\wedge(b\vee c)=a\ne0.
\]

The verifier also checks the vertexwise diagonal monomorphism
\(P_1\hookrightarrow M_{12}\oplus M_{13}\) that explains why the relative
submodule closure of \(b\cup c\) contains \(a\).

All checks passed.  The machine-readable certificate is
`data/pretorsion-partner/fixed_t_fork_meet_sd_failure.json`.
