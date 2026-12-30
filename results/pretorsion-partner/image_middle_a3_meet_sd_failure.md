# Image-middle meet-semidistributivity failure in linear A3

Date: 2026-07-12

## Command

```text
bash tools/uv-run python experiments/pretorsion-partner/image_middle_a3_meet_sd_failure.py
```

## Conventions and scope

- Algebra: equioriented (A_3), (1\to2\to3), over (mathrm{GF}(2)).
- Convention: right-module intervals (M[a,b]).
- Stored mask order:
  (M[3,3],M[2,2],M[2,3],M[1,1],M[1,2],M[1,3]).
- Source: the complete stored pretorsion relation in
  `data/pretorsion_residual_qpa.json`; its 56 overlap masks are exactly the
  image-closed subcategories.

## Result

For

\[
a=\operatorname{add}M[2,2],\qquad
b=\operatorname{add}M[2,3],\qquad
c=\operatorname{add}M[1,2],
\]

the verifier checks

\[
a\wedge b=0=a\wedge c,
\qquad
b\vee c=\operatorname{add}(M[2,2],M[2,3],M[1,2]),
\]

and hence

\[
a\wedge(b\vee c)=a\ne0.
\]

The closure forcing (M[2,2]) is explained by the nonzero map
(M[2,3]\to M[1,2]), whose image is (M[2,2]).  Thus the image-closed
middle convex geometry need not be meet-semidistributive.

All checks passed.  The machine-readable certificate is
`data/pretorsion-partner/image_middle_a3_meet_sd_failure.json`.
