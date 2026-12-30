# Tensor-overlap saturation gaps for consecutive radical layers

Date: 2026-07-28T21:07:30+09:00
Agent: codex
Status: proved/agent

## Outcome

The product bound for two overlapping tensor windows has a gap immediately
below equality. If the parent dimensions are `r,t>0`, the overlap has
dimension at most

```text
rt-min(r,t)
```

unless it is the full `rt`-dimensional product. Full saturation has a unique
aligned rectangular form and forces the opposite child to have dimension at
most one from degree three onward.

This gives a new characteristic-free restriction for arbitrary positive
rank-two radical layers, rather than only when one layer is a line.

## Boundary-contraction bound

Let `P,Q,R` be finite-dimensional vector spaces, let

```text
E subset P tensor Q,       dim E=r>0,
F subset Q tensor R,       dim F=t>0,
U=(E tensor R) intersect (P tensor F).
```

For a subspace `L subset P*`, put `m=dim L` and let

```text
c_L:E -> L* tensor Q
```

be simultaneous contraction on the first factor. If
`rho_L=rank(c_L)`, then

```text
dim U <= t(r+m-rho_L).                                (1)
```

Dually, if `M subset R*`, `m'=dim M`, and contraction of `F` on the last
factor has rank `sigma_M`, then

```text
dim U <= r(t+m'-sigma_M).                             (2)
```

For (1), the image of `U` under contraction lies in `L* tensor F`, so it
has dimension at most `mt`. Its kernel lies in the overlap formed from
`ker c_L`, of dimension `r-rho_L`, and `F`; Claim 14 bounds that kernel by
`(r-rho_L)t`. This proves (1), and reversing the factors proves (2).

Thus any `m` boundary contractions whose joint rank exceeds `m` improve the
ordinary product bound. A single injective boundary slice, for example,
gives `dim U<=t`.

## Saturation gap and equality case

Every such overlap satisfies the exact alternative

```text
dim U <= rt-min(r,t)     or     dim U=rt.              (3)
```

Equality in (3) occurs exactly when there are subspaces
`P_0 subset P`, `R_0 subset R` and one middle line `k ell subset Q` such
that

```text
E=P_0 tensor ell,       F=ell tensor R_0,
dim P_0=r,              dim R_0=t.                    (4)
```

In that case `U=P_0 tensor ell tensor R_0`.

To prove the gap when `r,t>1`, apply (1) to every one-dimensional
`L`. If some contraction has rank at least two, then
`dim U<=(r-1)t`. Otherwise the contraction maps form a linear matrix space
all of whose elements have rank at most one. Such a space has either a
common image line or a common kernel hyperplane. Indeed, fix a nonzero
rank-one map `a=phi tensor w`. For another rank-one map
`b=psi tensor z`, the map `a+b` has rank two whenever `phi,psi` and
`w,z` are both independent. Thus each `b` either has image in `k w` or
has functional proportional to `phi`. If one `b` has image outside
`k w`, comparison with every remaining element forces all their
functionals to be proportional to `phi`; otherwise all images lie in
`k w`. Applied to the contraction space `P* -> Hom(E,Q)`, the
common-kernel hyperplane would contain a nonzero tensor killed by every
functional in `P*`, which is impossible when `r>1`. Hence
`E=P_0 tensor ell`. Reversing factors gives either
`dim U<=r(t-1)` or `F=ell' tensor R_0`. The two rectangular spaces have
zero overlap unless `ell=ell'`, in which case (4) holds. Since

```text
max((r-1)t,r(t-1))=rt-min(r,t),
```

this proves (3). If one parent is a line, equality in the ordinary product
bound gives the same form directly. For example, if `r=1`, write
`E=k e` and, when `dim U=t`, write `U=e tensor R_0` for a `t`-plane
`R_0 subset R`. If `S subset Q` is the span of the first-factor
contractions of `e`, then `S tensor R_0 subset F`; hence
`(dim S)t<=dim F=t`. Thus `S` is a line, `e` is pure, and
`F=S tensor R_0`. The case `t=1` is symmetric.

## The opposite child

Let `(V_i)` be two-periodic, `V_(i+2)=V_i`, and let `n>=2`. Suppose

```text
E subset V_0 tensor ... tensor V_(n-1),     dim E=r,
F subset V_1 tensor ... tensor V_n,         dim F=t,
```

and define

```text
U_0=(E tensor V_n) intersect (V_0 tensor F),
U_1=(F tensor V_(n+1)) intersect (V_1 tensor E).
```

If `dim U_0=rt`, then

```text
dim U_1<=min(r,t)   when n=2,
dim U_1<=1          when n>=3,                        (5)
```

and symmetrically with the children exchanged.

Indeed, saturation gives `E=P_0 tensor ell` and
`F=ell tensor R_0`, where `ell` spans the common middle window. For `n=2`,
direct intersection gives

```text
U_1=ell tensor (P_0 intersect R_0) tensor ell.
```

For `n=3`, grouping the four factors into two adjacent pairs expresses
`U_1` as an intersection of two tensor products whose corresponding
factors each intersect in dimension at most one. For `n>=4`, every element
of `U_1` has the line `k ell` as both its prefix and suffix window; Claim
14's overlapping-window bound gives dimension at most one.

Writing `u_i=dim U_i` and `b=min(r,t)`, (3) and (5) give, for `n>=3`,

```text
u_i in [0,rt-b] union {rt},
u_i=rt implies u_(1-i)<=1,
u_0+u_1<=max(2(rt-b),rt+1).                           (6)
```

## Rank-two quotient-dual consequences

Let the two source-indexed quotient-dual degree-`n` layers have positive
dimensions `r,t`, and let their actual degree-`n+1` children have dimensions
`d_0,d_1`.

For every `n>=3`,

```text
d_i>rt-min(r,t) implies d_(1-i)<=1,
d_0+d_1<=max(2(rt-min(r,t)),rt+1).                    (7)
```

At `n=2`, finite global dimension gives quadratic transversality. In the
saturated normal form (4), transversality makes the opposite universal
cubic overlap zero. In the determinant-`-1` branch, Claims 10 and 14 give
positive cubic layers, so saturation is impossible and

```text
h_3(i)
 <= h_2(0)h_2(1)-min(h_2(0),h_2(1))                  (8)
```

for both sources. Formula (8) recovers the headline `(1,1)`, `(1,2)`, and
`(2,2)` consequences of Claim 47, while (7) is new for arbitrary later
positive layer dimensions.

For an opposite line, Claim 54's total bound remains stronger in some
nonsaturated strata. The saturation-gap theorem therefore strengthens
Claim 14 without replacing the line-specific Claim 54.

## Canonical implications

- Strengthen Claim 14 from the product bound to the boundary-contraction and
  saturation-gap theorem.
- Apply the dimension-only consequences (7)--(8) before Route-1 system
  construction.
- At the presentation level, use (1)--(2) when actual layer subspaces make
  their contraction ranks available.
