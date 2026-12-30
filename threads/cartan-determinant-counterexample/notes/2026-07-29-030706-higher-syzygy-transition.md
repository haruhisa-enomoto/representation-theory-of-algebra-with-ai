# Filtered projective-radical transition for higher syzygies

Date: 2026-07-29T03:07:06+09:00

Agent: codex

Status: proved/agent; exact `GF(2)` D29/G6 leverage verified computationally

## Theorem

Let `A` be a nonsemisimple finite-dimensional split-basic algebra with two
simples and finite global dimension. First work with right modules, write
`P_i=e_iA` for the indecomposable projectives, and put

```text
H_m(j,i)=dim (P_i J^m/P_i J^(m+1))e_j
```

and let `a_j` be the number of arrows from `j` to `1-j`. Define

```text
rho_(j,i) =
  min_(ell>=1) [
    sum_(1<=m<ell) H_m(j,i)
      + a_j sum_(m>=ell+1) H_m(1-j,i)
  ].                                                (1)
```

For the Betti rows of every minimal right-projective resolution,

```text
beta_(n+1) <= rho beta_n                            (2)
```

componentwise for every `n>=1`. The assertion is characteristic-free and
requires neither `det C(A)=-1` nor a coefficient-field hypothesis.
Applying the same statement to `A^op` gives the left-module inequality.

## Proof

Let `P -> M` be a minimal projective cover, set `K=ker(P->M)`, and suppose
`K` has no simple direct summand. Then `K<=R=rad P`. If `Z<=R` is semisimple,
every semisimple submodule of `K` lies in `rad K`: otherwise some simple
submodule survives in `top K`, and a maximal submodule omitting it splits it
from `K`. Hence

```text
K intersect Z <= rad K.
```

Grassmann's inequality inside `R e_j` gives

```text
[top K:S_j] <= dim R e_j - dim Z e_j.               (3)
```

Choose lifts `alpha_1,...,alpha_(a_j)` of the arrows leaving `j`. On one
indecomposable projective define

```text
Phi_(j,i):(P_iJ)e_j -> ((P_iJ^2)e_(1-j))^(a_j),
          x |-> (x alpha_1,...,x alpha_(a_j)).
```

The arrow lifts generate `J`, so the kernel is the `j`-component of
`soc(P_i) intersect P_iJ`. Apply (3) to the direct sum of these kernels in
the preceding projective cover. If
`K=Omega^(n+1)(N)` is simple-summand-free, then

```text
beta_(n+1,j)
  <= sum_i rank(Phi_(j,i)) beta_(n,i).               (4)
```

The map raises radical degree by one. Cutting the filtered domain immediately
before degree `ell`, its image is bounded by the sum of the domain layers
below the cut and the target tail strictly above it. This is exactly (1), so
(4) proves (2). Claim 44 makes every nonzero syzygy in degree at least two
simple-summand-free; therefore (2) applies for all `n>=1`. Passing to `A^op`
gives the other module side.

In repository conventions, stored arrows are `R[source][target]` and stored
radical layers are `H_m[target][projective_source]`. The direct capacity is
computed from these matrices, while the opposite-side capacity is computed
from their transposes. Route 1's matrix label `left` uses the direct
right-projective certificate, and its label `right` uses the opposite
certificate.

## Sharp finite-global-dimension boundary

Over `GF(2)`, take the two-cycle

```text
0 -a-> 1 -b-> 0
```

with relation `ab=0`. The QPA Python binding gives right global dimension two
and simple projective dimensions `[2,1]`. For the longer simple resolution,

```text
beta_1=(0,1),       beta_2=(1,0),
```

and the relevant multiplication map on `rad P_1` has rank one. Thus the
nonzero instance of (2) is equality. The `qpa` preflight smoke computation
passed for the source-faithful Rust QPA port used by the repository.

## Exact D29/G6 consequence

For the 6,004-profile complete D29/G6 one-or-two-arrow cover, the new rows
close exactly one of the 120 profiles surviving the strict opposite-line
screen:

```text
D29-S016-(3,2)-P152
C=[[4,5],[9,11]]
arrows=(3,2)
layers=((3,2),(3,3),(6,3),(0,7)).
```

The direct and opposite capacity matrices are

```text
rho    = [[3,5],[3,3]],
rho_op = [[3,9],[2,3]].
```

The former exact system has terminal tuple `(6,5,6,5)` and forces, in the
affected local system,

```text
beta_2=(1,3),       beta_(3,1)=14.
```

The new vertex-one row instead requires

```text
beta_(3,1) <= 3 beta_(2,0)+3 beta_(2,1)=12,
```

which is contradictory. The complete residual is therefore 119 profiles.
The paired exact commands are

```bash
PYTHONPATH=. uv run python tools/benchmark_cartan_route1_frontier.py \
  --pre-degree-one-simple-free \
  --pre-higher-syzygy-transition \
  --output data/cartan-determinant-counterexample/\
cartan-route1-benchmark-d29-g6-pre-higher-syzygy-transition-control.json

PYTHONPATH=. uv run python tools/benchmark_cartan_route1_frontier.py \
  --pre-degree-one-simple-free \
  --output data/cartan-determinant-counterexample/\
cartan-route1-benchmark-d29-g6-higher-syzygy-transition-production.json
```

Both computations used Python 3.12.11, `swiglpk` 5.0.13/GLPK exact rational
LP, Z3 5.0.0 `QF_LIA`, `GF(2)`, rank two, determinant `-1`, dimension 29,
and global-dimension bound six. Production changes survivors
`120 -> 119`, prescreens `2,441 -> 2,440`, and GLPK calls
`2,306 -> 2,305`; exact infeasibility audits change `992 -> 993` because
one closure moves between exact audit paths. Concurrent load makes the
recorded wall times non-evidentiary.

## Canonical implications

- Strengthen Claim 43 by the all-degree componentwise transition (2).
- Route 1 applies the two exact profile capacity matrices to every individual
  finite-projective-dimension system before prescreening.
- The current exact D29/G6 Profile/Route-1 residual is 119 profiles.
