# Computation: dimension-17 direct-`(3,2)` closure over `GF(2)`

Date: 2026-07-23T22:21:45+09:00
Agent: codex, with enumeration by `gf2_census_audit` and independent audits
by `gf2_dim16_census`
Status: verified-computationally

## Question and exact scope

The next rank-two target after dimension sixteen is

```text
C=[[2,3],[5,7]].
```

With repository Cartan convention `C_ij=dim e_i A e_j`, the direct QPA
orientation considered here has three arrows `0->1` and two arrows `1->0`.
The planning label `(2,3)` describes the opposite tensor orientation.

The exact radical-layer calculation gives three profiles in this direct
arrow stratum:

```text
quadratic relation dimensions   radical layers by starting vertex
(5,1)                           (3,2)|(1,5)|(2,1)|(0,1)
(5,2)                           (3,2)|(1,4)|(2,1)|(0,2)
(5,3)                           (3,2)|(1,3)|(2,1)|(0,3).
```

The computation exhausts all three profiles over `GF(2)`, including every
compatible cubic quotient, quartic quotient, and quadratic-to-quartic tail
up to algebra isomorphism.

## Parameterization

Put `X=GF(2)^3` for arrows `0->1` and `Y=GF(2)^2` for arrows `1->0`.
For every simultaneous orbit of the two quadratic relation spaces, the
program computes the quotient-dual cubic spaces as the exact intersections

```text
U_XYX=(R_XY^perp tensor X*) intersect (X* tensor R_YX^perp),
U_YXY=(R_YX^perp tensor Y*) intersect (Y* tensor R_XY^perp).
```

It then enumerates the required cubic subspaces and the compatible quartic
subspace. The only filtered data are maps from the relevant quadratic
relation space to the same-corner quartic quotient. These maps are quotiented
by:

1. the complete stabilizer of the quadratic/cubic/quartic data; and
2. every same-endpoint cubic correction of an arrow.

This gives exact filtered algebra isomorphism classes. Indeed, primitive
idempotent lifts are conjugate, the induced map on `J/J^2` is in
`GL(X) x GL(Y)`, and after removing it a fixed-vertex isomorphism can change
an arrow only by a cubic path because the quiver is bipartite and `J^5=0`.
The nonsymmetric target Cartan matrix forbids a vertex swap.

## Exact census

| Profile | Quadratic-pair orbits | Cubic/quartic extension orbits | Zero-tail classes | Nonzero-tail classes | Total classes |
|---|---:|---:|---:|---:|---:|
| `(5,1)` | 15 | 43 | 43 | 16 | 59 |
| `(5,2)` | 82 | 22 | 22 | 46 | 68 |
| `(5,3)` | 150 | 0 | 0 | 0 | 0 |

In the `(5,3)` profile, only seven quadratic-pair representatives admit the
required cubic dimensions. Across their fifteen raw cubic choices, the
compatible quartic intersection always has dimension two, whereas the
profile requires dimension three. Thus no algebra occurs in that profile.

All `127` classes in the other two profiles were built as actual QPA
quotients and passed:

```text
dimension:           17
repository Cartan:   [[2,3],[5,7]]
admissible:          yes
Loewy length:        5.
```

For every class, QPA verifies

```text
S1 | Omega^2(S1),
dim Omega(S1)=(3,6),
dim Omega^2(S1)=(1,4).
```

Hence every one of the `127` algebras has infinite global dimension. There
are no unresolved rows and no finite-global-dimension candidates in this
exact `GF(2)` stratum.

## Durable artifacts

- Program:
  [`rank-two-dimension17-3x2-complete-gf2-python-qpa.py`](../../experiments/cartan-determinant-counterexample/rank-two-dimension17-3x2-complete-gf2-python-qpa.py)
- Profile `(5,1)` certificate:
  `rank-two-dimension17-3x2-profile-5-1-gf2.json`
- Profile `(5,2)` certificate:
  `rank-two-dimension17-3x2-profile-5-2-gf2.json`
- Profile `(5,3)` certificate:
  `rank-two-dimension17-3x2-profile-5-3-gf2.json`

Backend and conventions:

```text
qpa-rust Python binding 0.1.0
field GF(2)
right modules
paths multiply left-to-right
QPA row-projective Cartan [[2,5],[3,7]], transposed at the repository boundary.
```

Successful commands from the repository root were:

```bash
uv run python \
  experiments/cartan-determinant-counterexample/rank-two-dimension17-3x2-complete-gf2-python-qpa.py \
  --all-pairs --qpa-all-selected --max-resolution-depth 2 \
  --output data/cartan-determinant-counterexample/rank-two-dimension17-3x2-profile-5-1-gf2.json

uv run python \
  experiments/cartan-determinant-counterexample/rank-two-dimension17-3x2-complete-gf2-python-qpa.py \
  --profile 5-2 --all-pairs --qpa-all-selected --max-resolution-depth 2 \
  --output data/cartan-determinant-counterexample/rank-two-dimension17-3x2-profile-5-2-gf2.json

uv run python \
  experiments/cartan-determinant-counterexample/rank-two-dimension17-3x2-complete-gf2-python-qpa.py \
  --profile 5-3 --all-pairs \
  --output data/cartan-determinant-counterexample/rank-two-dimension17-3x2-profile-5-3-gf2.json
```

The in-process computation times recorded in the three certificates are
`1.88`, `2.86`, and `0.71` seconds, respectively, excluding cold Python/QPA
startup.

Independent implementations reproduced all quadratic-pair, extension, tail,
and class counts. They independently rebuilt every one of the `127` QPA
quotients and recovered the same recurrence. After promotion, Ruff and Python
compilation passed, and a targeted `(5,3)` regeneration reproduced the
150-pair empty-extension result.

## Canonical implications

- Close the complete dimension-17 direct-`(3,2)` arrow stratum over `GF(2)`.
- Continue the dimension-17 search with the direct-`(4,2)` arrow stratum.
- Do not infer an arbitrary-field closure from this finite-field computation.
