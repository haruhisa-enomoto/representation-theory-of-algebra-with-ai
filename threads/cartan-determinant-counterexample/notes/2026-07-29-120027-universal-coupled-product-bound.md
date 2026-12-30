# A universal coupled cubic-child product bound

Date: 2026-07-29T12:00:27+09:00

Agent: codex, with proof development by `e12_rank73`, a proof refinement
by `e11_residuals`, and independent audits by `e23_residual` and codex

Status: proved/agent; verified-computationally for the recorded finite
integer sanity checks

## Statement

Let `X,Y` be finite-dimensional vector spaces over a field, let

```text
A<=X tensor Y,       C<=Y tensor X,
A intersect tau(C)=0,
```

and take compatible children

```text
E<=(A tensor X) intersect (X tensor C),
F<=(C tensor Y) intersect (Y tensor A).
```

Put

```text
W0=(E tensor Y) intersect (X tensor F),
W1=(F tensor X) intersect (Y tensor E).
```

Then, over every field,

```text
dim W0+dim W1<=dim(E)dim(F).                         (1)
```

The reusable new input is the following support--rank--defect lemma. Work
after scalar extension to an algebraic closure, as in the preceding
boundary-contraction results, and recompute ranks and defects there. Suppose

```text
H<=V tensor k y tensor Q,       dim Q=2,
```

every last-factor contraction of `H` has rank at most `b`, and the actual
expansion defect of the first-factor contraction family is `d`. Then

```text
dim H<=b+d.                                           (2)
```

It implies the support threshold

```text
S_b(D)=b+ceil(3D/2).                                  (3)
```

Namely, for `b>=3` and `D>=1`, no `N`-dimensional compatible child can
have one reduced boundary of defect at most `D`, the opposing boundary of
upper rank at most `b`, and

```text
N>=S_b(D).                                            (4)
```

## The support--rank--defect lemma

For a parameter subspace `L<=V*`, let `rho_H(L)` be the rank of simultaneous
first-factor contraction

```text
H -> L* tensor k y tensor Q.
```

Thus

```text
d=max_L(rho_H(L)-dim L).
```

Put `m=dim H`. Regard the contractions by a basis of `Q*` as a pencil of
maps `H->V tensor k y`, and choose a member `a` of maximal rank `r<=b`;
write `c` for an independent member. The maximal-rank pencil lemma gives

```text
c(ker a)<=im a.                                      (5)
```

Indeed, after putting `a` in rank-normal form, a nonzero block from
`ker a` to the cokernel of `a` would make an `(r+1)`-minor of `a+t c` a
nonzero polynomial in `t`. Over the algebraic closure some member of the
pencil would then have rank greater than `r`.

Choose an `r`-plane `L<=V*` whose evaluation map `V->L*` is injective on
`im a`. Simultaneous first-factor contraction by `L` is injective on `H`.
To see this, if both coordinate images of `z in H` vanish, injectivity on
`im a` first gives `a(z)=0`; then (5) and the second coordinate give
`c(z)=0`. The pair `(a,c)` is the two-coordinate embedding of
`H<=V tensor k y tensor Q`, so `z=0`. Consequently

```text
rho_H(L)=m,
d>=m-r>=m-b,
```

which proves (2). Both pencils are literal contractions in the two outer
tensor factors, so the argument preserves the compatibility needed by
maximal-kernel descent.

## The support threshold

Let a compatible child `M` have dimension `N`. Suppose a selected reduced
boundary has actual upper rank `r`, actual defect `d<=D`, and opposing
upper rank at most `b>=3`. A rank-`r` member already gives
`d>=r-1`, so `r<=D+1`.

If `r<=2`, the reduced upper-rank-two classification gives only the
following branches:

- a compression whose dimension exceeds `b` under (4);
- the primitive alternating space, whose source dimension is three;
- an essential target of dimension at most two.

The first branch contradicts the opposing upper rank, and the second is
too small because `N>=b+2>=5`. In the essential-target branch, an
injective opposing evaluation has rank `N>b`. Otherwise the target is
`k y tensor Q` with `dim Q=2`, by the rank-one operator-space dichotomy
and its zero common kernel. Equation (2) gives

```text
N<=b+d<=b+D<S_b(D),
```

again a contradiction.

Now take `r>=3`. If `d=r-1`, the minimal-defect compression theorem
produces an `(N-r+1)`-dimensional compression. Since `r<=D+1`,

```text
N-r+1
 >=b+ceil(3D/2)-D
 =b+ceil(D/2)>b,
```

so this branch is also impossible.

It remains that `d>=r`. Descend through a rank-`r` member. Its maximal
kernel is a compatible child of dimension `N-r`, and its induced selected
boundary has defect at most

```text
d-r+1<=D-r+1.
```

For `3<=r<=D`, the exact ceiling recurrence

```text
S_b(D)-r>=S_b(D-r+1)                                 (6)
```

follows from

```text
ceil(3D/2)-r>=ceil(3(D-r+1)/2).
```

Strong induction on `D` therefore makes the maximal-kernel branch
impossible. This proves the threshold (4). The reduced upper-rank-two
classification, minimal-defect compression theorem, and exact
maximal-kernel defect descent are the already audited structural inputs
recorded in
[`2026-07-29-113238-coupled-product-through-dimension-eighteen.md`](2026-07-29-113238-coupled-product-through-dimension-eighteen.md).

## Universal closure

Put `e=dim E`. Let the two reduced `E`-boundary upper ranks be `r,s`, with
actual defects `delta,epsilon`. The preceding parts of Claim 52 already
give (1) if:

- either upper rank is at most two;
- either defect is minimal; or
- `delta+epsilon>=e`.

Assume none applies. Then

```text
r,s>=3,
delta>=r,       epsilon>=s,
delta+epsilon<=e-1.                                  (7)
```

Write

```text
x=delta-r,       y=epsilon-s.
```

If `x=0`, the rank-`r` maximal kernel has dimension `k=e-r`, and (7)
gives

```text
k>=s+1>=4,       s<=k-1.
```

The balance-free asymmetric rank-slice theorem proves (1). The same
argument handles `y=0`.

It remains that `x,y>=1`. Exchange the two boundaries if necessary so
that `x<=y`, and descend through a rank-`r` member. Its maximal kernel has
dimension

```text
N=e-r,
```

its selected induced defect is at most `D=x+1`, and its opposing upper
rank is at most `s`. Equation (7) gives

```text
N-s=e-r-s
 >=x+y+1
 >=2x+1
 >=ceil(3(x+1)/2).                                   (8)
```

Thus `N>=S_s(D)`, contrary to the support threshold. Every numerical
boundary case is now closed, proving (1). Since dimensions and
transversality are preserved by scalar extension, the dimension inequality
over the algebraic closure is the required inequality over the original
field.

## Exact integer sanity check

The deterministic exact-integer verifier is
[`coupled_product_defect_descent_sieve.py`](../../../experiments/cartan-determinant-counterexample/coupled_product_defect_descent_sieve.py).
It checks the ceiling recurrence, the elementary inequality (8), the
former finite-rung frontier, and all rank/defect rows through its recorded
finite bound. From the repository root:

```bash
uv run python \
  experiments/cartan-determinant-counterexample/coupled_product_defect_descent_sieve.py
```

The universal conclusion comes from the proof, not extrapolation from that
finite check.

## Canonical implications

- Replace Claim 52's finite `min(dim E,dim F)<=18` frontier and its
  dimension-nineteen residual by the universal product inequality (1).
- Retain (2)--(4) as the reusable structural mechanism.
- Add the unconditional radical-layer screen
  `h_4(0)+h_4(1)<=h_3(0)h_3(1)` to future rank-two profile processing.
