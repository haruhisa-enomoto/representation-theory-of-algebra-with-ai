# Cyclic defect sharpens every odd line-parent transition

Date: 2026-07-29T20:33:21+09:00

Agent: codex, with independent proof audit by `residual_structure_audit`

Status: proved/agent; the stated `GF(2)` D29/G6 impact is
verified-computationally

## Outcome

The transversality-free line-parent inequality becomes strict whenever the
preceding even layers have no common rotation-fixed cyclic tensor. Claim 45
bounds exactly that defect by the cumulative lower-degree cyclic-trace budget.
Together these give a characteristic-free, constant-time profile screen at
every odd line-parent layer.

The screen closes five of the current 101 exact D29/G6 residual profiles. It
also shows that the former special profile P3208 is incompatible with finite
global dimension, strictly strengthening and subsuming its old
global-dimension-five exclusion.

## Tensor theorem

Let `X,Y` be finite-dimensional vector spaces over an arbitrary field, let
`m>=1`, and put

```text
P_m=(X tensor Y)^m,       Q_m=(Y tensor X)^m.
```

Choose even parent spaces `A<=P_m`, `C<=Q_m` and compatible odd children

```text
E <= (A tensor X) intersect (X tensor C),       dim E=r>=1,
F <= (C tensor Y) intersect (Y tensor A),       dim F=1.
```

Their next universal spaces are

```text
W0=(E tensor Y) intersect (X tensor F),
W1=(F tensor X) intersect (Y tensor E).
```

Let actual next children `G_i<=W_i` have dimensions `u,v`. Let
`rho:Q_m -> P_m` be one-step left rotation, and let `theta:P_m->P_m` be
two-step left rotation. Define

```text
c_m=dim(A intersect rho(C) intersect Fix(theta)).
```

Then

```text
u+v <= r+min(1,c_m).                                  (1)
```

The source-exchanged statement is identical. No finite-global-dimension or
transversality hypothesis is used in this tensor theorem.

## Periodicity lemma

Let `Z` be a vector space, let `x,y` be nonzero vectors in `Z`, and let
`0!=w in Z^m`. If

```text
x tensor w = w tensor y,
```

then `x,y` span the same line and `w` is proportional to `x^m`.

Indeed, choose `lambda in Z*` with `lambda(x)=1`. Contracting the first
factor writes `w=w' tensor y`. Substitute this expression, cancel the final
nonzero factor `y`, and apply induction. The argument uses no averaging,
sign, or division.

## Proof of the tensor theorem

Claim 53's existing line-parent theorem gives

```text
dim W0+dim W1<=r+1,       dim W0,dim W1<=r.
```

It is therefore enough to prove that equality `u+v=r+1` forces `c_m>0`.
That equality also forces `G_i=W_i`, so in particular `u,v>0`. Write
`F=kf`. There are unique subspaces `H,K<=X` such that

```text
W0=H tensor F,       W1=F tensor K,
dim H=u,             dim K=v.
```

Let `C_f<=C` be the span of the terminal-`Y` contractions of `f`, and let
`A_f<=A` be the span of its initial-`Y` contractions. Put
`q=dim C_f>=1` and `p=dim A_f>=1`. Compatibility gives

```text
H tensor C_f <= E,       A_f tensor K <= E.
```

For a fixed nonzero `a in A_f`, contraction at a nonzero first boundary
slice of `a` shows

```text
dim((H tensor C_f) intersect (k a tensor K))<=q.
```

The source-exchanged contraction gives the analogous bound with `p`.
Consequently,

```text
r >= (u-1)q+v,       r >= u+(v-1)p.                  (2)
```

Assume first that `u,v>1`. Since `r=u+v-1`, (2) forces `p=q=1`. Write

```text
f=c tensor y=y' tensor a
```

with `0!=c in C`, `a in A`, and `y,y' in Y`. The subspaces
`H tensor c` and `a tensor K` of `E` have dimensions summing to `r+1`, so
there are nonzero `h in H`, `k in K` with

```text
h tensor c=a tensor k.
```

Combining this equality with the two expressions for `f` gives

```text
(h tensor y') tensor a = a tensor (k tensor y).
```

Apply the periodicity lemma in `Z=X tensor Y`. It follows that

```text
a proportional to (h tensor y')^m,
c proportional to (y' tensor h)^m.
```

Thus `rho(c)` is proportional to `a`, and `a` is fixed by `theta`. Hence
`0!=a in A intersect rho(C) intersect Fix(theta)`.

If `u>1,v=1`, then `r=u` and (2) forces `q=1`; write `f=c tensor y`.
Now `E=H tensor c`. For a generator `k` of `K`, the other child inclusion
has the form

```text
c tensor (y tensor k)=z tensor c
```

for some `0!=z in Y tensor H`. Periodicity in `Z=Y tensor X` gives
`c` proportional to `(y tensor k)^m` and forces `k in H`. Contracting the
last factor of `k tensor c in E<=A tensor X` puts
`(k tensor y)^m` in `A`. This is the rotation of `c` and is
`theta`-fixed. The case `u=1,v>1` is source-dual.

Finally, if `u=v=r=1`, the nonzero inclusions
`H tensor C_f<=E` and `A_f tensor K<=E` force `p=q=1`. Both resulting lines
equal `E`, so the first periodicity argument applies. Thus equality always
forces `c_m>0`, proving (1).

The proof is characteristic-free. In particular, `Fix(theta)` is the literal
fixed space of a permutation, so characteristic two causes no issue.

## Finite-global-dimension profile corollary

For a split-basic loopless rank-two algebra, let `H_d^s` be its source-`s`
degree-`d` quotient-dual radical layer. Let the two arrow dimensions be
`p,q`, put `N=pq`, and define the necklace dimension

```text
nu_j(N)=(1/j) sum_(d|j) phi(d) N^(j/d).
```

Claim 45 gives, under finite global dimension,

```text
0<=c_m<=B_(m-1),

B_(m-1)
 =sum_(j=1)^(m-1)
    (2N^j-h_(2j)(0)-h_(2j)(1)-nu_j(N)).
```

Therefore, if the odd layer `H_(2m+1)` has dimensions `(r,1)` in either
orientation and the next even layer has dimensions `(u,v)`, then

```text
u+v<=r+min(1,B_(m-1)).                               (3)
```

At `m=1`, `B_0=0`, so (3) recovers and subsumes the former strict
opposite-cubic-line total. The theorem is specific to odd line-parent degree;
the general `r+1` and two-step parts of Claim 53 still apply in every degree.

## P3208 consequence

For P3208,

```text
h1=(3,3), h2=(4,5), h5=(1,1), h6=(1,1).
```

Here `N=9` and

```text
B_1=18-4-5-nu_1(9)=0.
```

Equation (3) requires the degree-six total to be at most one, whereas P3208
prescribes total two. Hence every algebra with the P3208 radical profile has
infinite global dimension over every field. The former separate claim that
only excluded global dimension at most five is no longer a strongest
prerequisite claim.

## Exact D29/G6 replay and implementation

The maintained Route-1 certificate evaluates `B_(m-1)` directly from the
profile and checks every odd line parent before constructing numerical
systems. Route-1 schema `v14` invalidates earlier numerical artifacts. The
obsolete P3208-specific production branch and its old claim attribution have
been removed.

The exact input is the complete 101-profile residual produced by the
gap-forced backward-saturation audit:

```text
data/cartan-determinant-counterexample/
  backward-saturation-gap-d29-g6-20260729/audit-110-to-101.json
```

Replay:

```bash
PYTHONPATH=. uv run python \
  experiments/cartan-determinant-counterexample/\
verify_line_parent_cyclic_defect.py
```

There are 37 old-bound equality events on 36 profiles. The new theorem closes
exactly five profiles:

```text
D29-S039-(3,2)-P434
D29-S039-(3,2)-P461
D29-S039-(3,2)-P662
D29-S039-(3,2)-P672
D29-S043-(4,2)-P799
```

Thus the exact residual becomes `96`. The optional all-degree
syzygy-socle incidence theorem closes the disjoint profile P757, giving a
joint experimental residual of `95`; it remains disabled for its measured
hot-path cost.

## Canonical implications

- Strengthen Claim 53 by (1) and its finite-global-dimension form (3), adding
  Claim 45 as a dependency.
- Remove Claim 52's now-redundant strict line-total and equality clauses while
  retaining its independent arrow-dimension cap.
- Delete the subsumed P3208 global-dimension-five claim and production stage.
- Update the current D29/G6 exact residual from 101 to 96 without advancing
  the certified no-counterexample frontier.
