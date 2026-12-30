# Computation: discrete q-Gandhi bridge linearization

Date: 2026-08-12T06:21:28.892676+09:00
Agent: codex
Status: verified-computationally

## Question and scope

For both zero-tilt latent q-Gandhi path measures, compute the exact
finite-state Doob bridge at semilengths `N=400,800,1600` and compare
bulk one-point and local-transition data on the recorded six-point
grid with the sine arch and the Green kernel of Claim 21.
Pretorsion quiver rank is `N-1`; image-closed quiver rank is `N`.

## Conventions and encoding

A down-step from height `h` has weight `alpha_h`; up-steps have weight
one. Pairing two steps gives a Motzkin transfer with
`b_r=alpha_(2r)+alpha_(2r+1)` and
`lambda_r=alpha_(2r)alpha_(2r-1)`. Exact integer checks through
`r=100` identify the two Jacobi recurrences as:

- pretorsion: continuous dual Hahn `(a,b,c)=(0,1,1)`, no shift;
- image-closed: `(a,b,c)=(1/2,1/2,3/2)` with `p(x-1/4)`.

All bridge calculations use normalized float64 log weights. There is
no randomness.

## Implementation

- Program: `experiments/type-a-pretorsion-combinatorics/discrete_bridge_linearization.py`
- Backend: NumPy float64 normalized-log weighted-path transfer
- Python `3.12.11`, NumPy `2.4.3`
- Command: `bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/discrete_bridge_linearization.py`
- Seed: none (deterministic)

## Output

| family | `N` | max drift-coefficient error | max mean/`N` error | max variance/`N` error | midpoint skewness | midpoint excess kurtosis |
|:--|--:|--:|--:|--:|--:|--:|
| pretorsion | 400 | 0.03057062 | 0.0003777245 | 0.0009058334 | -0.01648427 | -0.00481582 |
| image_closed | 400 | 0.01876365 | 0.0008331772 | 0.001159131 | -0.01647352 | -0.00480988 |
| pretorsion | 800 | 0.01578168 | 0.0001896622 | 0.00045295 | -0.01167072 | -0.00241320 |
| image_closed | 800 | 0.009845575 | 0.0004170817 | 0.0005796009 | -0.01166699 | -0.00241171 |
| pretorsion | 1600 | 0.008329216 | 9.503145e-05 | 0.0002264838 | -0.00825753 | -0.00120793 |
| image_closed | 1600 | 0.005352983 | 0.0002086645 | 0.0002898095 | -0.00825622 | -0.00120755 |

At the largest semilength, the pointwise drift comparison is:

| family | `u` | finite `N dmu/dh` | predicted `b(u)` | error |
|:--|--:|--:|--:|--:|
| pretorsion | 0.25 | -0.56644270 | -0.56544220 | -0.00100050 |
| pretorsion | 0.50 | -1.10276366 | -1.10276733 | 0.00000367 |
| pretorsion | 0.75 | -1.70142448 | -1.70089916 | -0.00052533 |
| pretorsion | 1.00 | -2.46552198 | -2.46740110 | 0.00187912 |
| pretorsion | 1.25 | -3.61293425 | -3.61424312 | 0.00130887 |
| pretorsion | 1.50 | -5.74045919 | -5.74878841 | 0.00832922 |
| image_closed | 0.25 | -0.56623266 | -0.56544220 | -0.00079046 |
| image_closed | 0.50 | -1.10254367 | -1.10276733 | 0.00022367 |
| image_closed | 0.75 | -1.70132772 | -1.70089916 | -0.00042856 |
| image_closed | 1.00 | -2.46572713 | -2.46740110 | 0.00167397 |
| image_closed | 1.25 | -3.61385104 | -3.61424312 | 0.00039208 |
| image_closed | 1.50 | -5.74343542 | -5.74878841 | 0.00535298 |

Machine-readable artifact:
`data/type-a-pretorsion-combinatorics/discrete_bridge_linearization_v1.json`.

## Result

The exact contraction supplies a continuous-dual-Hahn spectral
route for both families. On the fixed bulk grid, both finite
bridges approach the same sine-arch marginal mean, Claim 21 Green
diagonal, and the same linearized bridge drift
`b(u)=d/du log r(pi u/2)`. Midpoint skewness and excess kurtosis
also decay toward zero.

This bounded computation does **not** prove a path-field CLT.
The remaining analytic problem is a uniform asymptotic for the
continuous-dual-Hahn transition coefficients when both the
polynomial degree and moment order are proportional to `N`, plus
control of the two singular endpoint layers.
