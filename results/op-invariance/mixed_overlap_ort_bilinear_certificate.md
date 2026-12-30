# Mixed-overlap ORT bilinear certificate

Date: 2026-07-13 11:10 JST

Script: `experiments/op-invariance/mixed_overlap_ort_bilinear_certificate.py`.

Scope: all 31 oriented type-A overlaps on 1<=e<=5 vertices. Conventions: right modules; ORT complement convention |C_w|=D-length(w); R boundary is boundary->z1, L boundary is z1->boundary; fiber exponent normalized by subtracting the overlap-state size.

All exact identities pass: **True**.

For each overlap orientation `omega`, the checked identity is

```text
sum_E q^|E| G_R(E;q)G_L(E;q) = [e+2]!_q^2/[e+1]!_q,
```

where the two fibers are enumerated by the exact ORT c-sorting
dictionary for the hereditary lines with orientations `R+omega` and
`L+omega`. The first genuinely mixed overlaps `RL` and `LR` (e=3)
both have contracted profile

`[1, 5, 14, 29, 49, 70, 86, 92, 86, 70, 49, 29, 14, 5, 1]`.

The JSON retains every profile and rank-sliced contractions for RL/LR.
This is a bounded exact Weyl-group certificate, not a proof for
arbitrary overlap length.
