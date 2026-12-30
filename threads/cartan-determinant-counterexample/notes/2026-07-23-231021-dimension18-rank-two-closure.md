# Dimension-18 rank-two closure

Date: 2026-07-23T23:10:21+09:00
Agent: codex, independently audited by `dim17_4x2_theory_audit` and
`gf2_dim18_recon`
Status: proved/agent

## Outcome

There is no split basic algebra over any field with exactly two simple
modules, dimension `18`, finite global dimension, and Cartan determinant
`-1`.

The exact arithmetic frontier has, up to opposition and simultaneous vertex
interchange,

```text
C=[[3,2],[8,5]]
```

and direct arrow counts

```text
(3,1), (4,1), (5,1), (6,1), (7,1).
```

The necessary radical-layer profile counts are respectively

```text
4, 9, 7, 6, 3,
```

for a total of `29`. They admit the following mutually exclusive closure
partition.

| Closure | Profiles |
|---|---:|
| Cubic tensor capacity impossible | 6 |
| Quintic line overlap impossible | 2 |
| Direct unique-arrow quadratic split | 16 |
| Opposite unique-arrow quadratic split | 1 |
| Direct unique-arrow quartic split | 2 |
| Positive grading | 2 |
| **Total** | **29** |

The maintained profile enumerator and an independent budget enumeration
produce the same list. The durable checker and certificate are:

- [`rank-two-dimension18-profile-audit.py`](../../../experiments/cartan-determinant-counterexample/rank-two-dimension18-profile-audit.py)
- `rank-two-dimension18-profile-audit.json`

Run from the repository root:

```text
uv run python \
  experiments/cartan-determinant-counterexample/rank-two-dimension18-profile-audit.py \
  --output data/cartan-determinant-counterexample/rank-two-dimension18-profile-audit.json
```

## Tensor exclusions

Let the direct arrows be

```text
X=k^m:0->1,             Y=k*y:1->0,
```

and put `V=X*`. In quotient-dual notation, write

```text
E=H_XY subset V,        F=H_YX subset V,
P=H_XYX,                Q=H_YXY.
```

Ideal closure gives

```text
P subset E tensor F,    Q subset E intersect F.
```

Thus `dim P<=dim(E)dim(F)`, which excludes six profiles.

In two more profiles `E=Q` is a line and the cubic data force
`P=Q tensor L`. The nonzero quartic spaces then have the form

```text
W_0=Q tensor Q,         W_1=Q tensor ell.
```

Their universal quintic overlap is

```text
(W_0 tensor V) intersect (V tensor W_1)
  =Q tensor Q tensor ell,
```

which has dimension one, whereas both profiles require dimension two.

## Unique-arrow syzygy splitting

Let `T=S_1` be the right simple at the source of the unique arrow. Its
minimal resolution begins

```text
P_0 -> P_1 -> T -> 0,
```

and

```text
K=Omega_A^2(T),         dim K=(3,8)-(2,4)=(1,4).
```

Two independent minimal self-relations at vertex one give a two-space in
the top of `K e_1`. Multiplication by the unique outgoing arrow maps it into
the one-dimensional space `K e_0`. A nonzero top vector is therefore killed
by the radical and splits:

```text
T | Omega_A^2(T).
```

This closes sixteen profiles directly. In the single required opposite-side
case, the analogous second syzygy has dimension `(6,3)`; four independent
self-relations map into its three-dimensional opposite component and give
the same split.

Two direct-`(4,1)` profiles initially have only one or zero quadratic
self-relations. Their universal quartic quotient-dual spaces at vertex one
have dimensions three and four, while their actual quartic spaces have
dimensions one and zero. The resulting two or four new minimal quartic
self-relations also lie in the top of `K`, so the same splitting applies.
All higher filtered tails are retained because only the independent leading
minimal-relation classes enter the argument.

## The two graded profiles

The sole tensor-surviving direct-`(3,1)` profile is

```text
(3,1)|(2,3)|(5,1)|(0,1)|(0,0)|(0,0).
```

Its only quadratic relation is based at vertex zero, where the quartic and
sextic layers vanish; cubic relations have no quintic tails. Hence all
relations can be chosen homogeneous in path length.

The final tight direct-`(4,1)` profile is

```text
(4,1)|(2,3)|(4,1)|(0,1)|(0,0)|(0,0).
```

Its only possible inhomogeneous term is a tail

```text
y*x+p_4
```

in the sole vertex-one quadratic relation. Write `p_4=y*c_3` and replace
the arrow lift `x` by `x+c_3` with the appropriate sign. The induced term
`c_3*y` lies in the zero vertex-zero quartic layer, and all other changes
have length at least five and vanish. Thus this profile also has a
path-length-homogeneous presentation.

Giving every arrow weight one provides a positive grading in both cases.
Claim 10 then forces Cartan determinant one at finite global dimension,
contrary to `det C=-1`.

## Canonical implications

- Close the complete dimension-18 split-basic rank-two frontier over every
  field.
- Move the finite-field-first rank-two search to dimension `19`.
- Retain the arbitrary-field dimension-17 direct-`(3,2)` stratum and the two
  dimension-16 residual cells as unresolved.
