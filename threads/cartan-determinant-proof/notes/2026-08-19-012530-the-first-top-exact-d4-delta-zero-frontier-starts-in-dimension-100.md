# The first top-exact `D=4`, `Delta=0` frontier starts in dimension 100

Date: 2026-08-19T01:25:30+09:00

Agent: codex, with an independent audit by `audit_rank2_threshold`

Status: proved/agent

## Theorem

Let `A` be a split-basic algebra over `C` with two simple modules,

```text
gldim A=4,                 det C(A)=-1.
```

Use the fixed reconstruction-compatible minimal Yoneda model and canonical
adapted terminal cuts from Claims 49--51.  Assume that one right cut is
top-exact and that the Claim-51 data satisfy

```text
p=2,              r=s=1,              Delta=0.
```

Then, up to simultaneously exchanging the two vertices,

```text
C(A)=C_n=[[n,n+1],[n+1,n+2]].                     (1)
```

No member with `n<=23` can occur.  Equivalently, this entire canonical
top-exact branch is impossible through total algebra dimension `96`.

The first numerical prefixes not excluded by the resulting cap-free
inequalities occur at `n=24`, where

```text
C_24=[[24,25],[25,26]],       dim_C A=100.          (2)
```

They are only numerical Yoneda and radical-layer prefixes, not algebra
realizations.  In every such prefix, one selected Yoneda multiplication

```text
e_d E^2 e_a -> e_a E^3 e_a                         (3)
```

is an isomorphism, the other selected multiplication onto
`e_d E^3 e_d` is surjective, and the active cubic radical layer on the
opposite side has dimension one.

The argument after the canonical-cut hypothesis is characteristic-free.  The
statement is made over `C` because Claims 46 and 49 presently construct and
identify the required canonical reconstruction model in that scope.

## The `Delta=0` Cartan family

Write

```text
C(A)=[[A,B],[C,D]].
```

For `p=2` and `r=s=1`, the Claim-51 equation `Delta=0` says

```text
A+D=B+C.                                             (4)
```

The determinant identity used in Claim 51 also gives

```text
0=C(B+C-A-D)=(C-D)(C-A)+1.
```

The two integral factors are therefore `1` and `-1`.  After exchanging the
vertices if necessary, `B=C=n+1`, `A=n`, and `D=n+2`, proving (1).  Put

```text
N=n+1.
```

Order the vertices as `(a,d)`, where the unique top corner is
`e_a E^4 e_d`, and set

```text
q = dim e_d E^1 e_a,
u = x_2,                     v = y_2,
z = dim e_a E^2 e_a,        z' = dim e_d E^2 e_d.
```

Here `u,v` are the two relevant degree-two radical-layer dimensions in the
terminal orientation.  Euler and the exact last terms of the two terminal
simple resolutions give

```text
dim e_d E^2 e_a=N+q,
dim e_a E^3 e_a=N+2+z,
dim e_d E^3 e_d=N+z',
dim e_a E^4 e_d=m.                                  (5)
```

## The selected-predecessor isomorphism

For `r=s=1`, Claim 44 gives the exact terminal complex

```text
W --(rho,lambda)--> U direct_sum V --(L-R)--> T -> 0, (6)
```

where

```text
W=e_d E^2 e_a,     U=e_d E^3 e_d,
V=e_a E^3 e_a,     T=e_a E^4 e_d.
```

Its numerical shadow is

```text
dim U+dim V-dim T <= dim W.                          (7)
```

Claim 51's one-sided top exactness says that `L:U->T` is an isomorphism;
in particular `m=dim U`.  Equations (5)--(7) therefore give

```text
z<=q-2.                                              (8)
```

The initial quadratic relation space at `a` has dimension `2q-u`, and the
minimal-relation interpretation of `E^2` gives

```text
z>=2q-u.                                             (9)
```

Thus

```text
u>=q+2.                                             (10)
```

There is more map information than (8) records.  Claim 46 makes
`ker rho intersect ker lambda=0`, and Claim 44 gives

```text
ker L=rho(ker lambda),       ker R=lambda(ker rho).
```

Since `ker L=0`, the first identity and the common-kernel vanishing imply
`ker lambda=0`.  Inequality (7), after `dim U=dim T`, now combines with the
injectivity of `lambda` to force equality.  Consequently

```text
lambda:W ~= V,             z=q-2,
rho:W ->> U,               z'<=q,
dim ker rho=dim ker R=q-z'.                         (11)
```

This is the realization constraint that survives after the scalar
inequalities.

## Exclusion through dimension 96

The depth-two restriction of the opposite terminal injection gives

```text
N(N-q) <= (N+q)(N-2-u).                             (12)
```

Using (10),

```text
q(N-q)>=4(N+q).                                     (13)
```

Put `k=q-4`.  Then `k>0` and (13) becomes

```text
N>=k+12+32/k.                                       (14)
```

The right side has integral ceiling at least `24`; hence `N>=24`.

At `N=24`, equality analysis in (12)--(14) leaves exactly

```text
q in {8,9,10,11,12},             u=q+2.             (15)
```

Let

```text
delta_R=(N+q)(N-2-u)-N(N-q).
```

For the five values in (15), respectively,

```text
delta_R=0,3,4,3,0.                                  (16)
```

The other depth-two terminal inequality forces `v<=q+3`, while the
opposite quadratic relation floor gives

```text
z'>=2q-v>=q-3.                                      (17)
```

The remaining even radical budget is positive.  Degree-one generation
therefore makes the first active cubic layer `x_3` nonzero.  Restricting the
same terminal injection one radical power farther gives

```text
z' x_3<=delta_R.                                    (18)
```

Equations (16)--(18) would require `q-3<=delta_R`, which fails for each of
the five values in (15).  Thus `N=24`, equivalently `n=23` and dimension
`96`, is impossible.  All smaller `N` were already excluded by (14).

## The first numerical residual

At `N=25`, the exact integer solutions of (8)--(13), both quadratic floors,
both depth-two terminal inequalities, and both next-layer propagation
inequalities are

| `q` | `u` | possible `v` | `delta_R` |
|---:|---:|---:|---:|
| 9 | 11 | 10, 11, 12 | 8 |
| 10 | 12 | 10, 11, 12, 13 | 10 |
| 11 | 13 | 12, 13, 14 | 10 |

In every row,

```text
z=q-2=2q-u,
2q-v<=z'<=min(q,delta_R).                           (19)
```

The lower bound in (19) and the displayed value of `delta_R` make (18)
force

```text
x_3=1.                                              (20)
```

The map `lambda` in (11) is always an isomorphism.  The map `rho` is an
isomorphism exactly when `z'=q`, which is possible in this first residual
only in the `q=10` rows.

The first unresolved realization problem is therefore not another scalar
Cartan or radical-profile enumeration.  It is whether a finite-dimensional
ordinary algebra can realize the simultaneous multiplication rigidity
(11), the saturated quadratic corner in (19), and the one-dimensional cubic
layer (20) while terminating at global dimension four.

## Evidence and scope

The proof uses:

- Claim 44 and its selected common-kernel identities;
- Claim 46's common-kernel injectivity for a one-sided top-exact prefix;
- Claim 51's equality `m=r dim(e_dE^3e_d)`;
- the quadratic relation floors and actual radical-power restrictions of the
  terminal projective injections from the rank-two counterexample campaign.

The arithmetic, orientations, the symmetric next-layer restriction, and the
dimension-100 boundary were independently audited.  In particular, stopping
after (14) would incorrectly leave the dimension-96 member; equation (18) is
load-bearing.

## Canonical implications

- Add Claim 57 with the exact canonical-cut hypothesis.
- Move the first numerical frontier in this branch from dimension `48` to
  dimension `100`.
- Use the isomorphism (3), not a larger radical-profile census, as the next
  realization target.
