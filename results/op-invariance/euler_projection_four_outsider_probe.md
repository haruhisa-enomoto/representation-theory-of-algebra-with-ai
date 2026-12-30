# Euler projection and four-outsider controls

Exact command:

```bash
bash tools/uv-run python experiments/op-invariance/euler_projection_four_outsider_probe.py
```

Conventions: right modules; `Phi=I-Theta_plus+Tau_plus`; Q uses
`alpha_D^T Phi_D^{-1}>0`; S uses `Phi_D^{-1} beta_D>0`.
All arithmetic is exact over `Fraction`.

For every deleted size, the script verifies

```text
sum_D det(Phi_D) (alpha_D^T Phi_D^-1) h_D
  =
sum_D det(Phi_D) h_D^T (Phi_D^-1 beta_D).
```

The last two diagnostic columns show that deleting the height/determinant
weights or restricting the sum to accepted cells is not a valid proof step.

| control | n | subsets | outsider r | r<=4 | unweighted moment differs? | accepted height mass differs? |
|---|---:|---:|---:|:---:|:---:|:---:|
| A3_fork | 6 | 64 | 3 | yes | no | yes |
| D4_star | 12 | 4096 | 8 | no | no | yes |
| lollipop_dual | 7 | 128 | 3 | yes | yes | yes |
| crossing | 13 | 8192 | 6 | no | no | no |

Total subsets checked: `12480`.
The ordinary and faithful Q/S profiles agree on every fixed control;
these profile checks are diagnostics and are not used to prove the
four-outsider induction theorem.
