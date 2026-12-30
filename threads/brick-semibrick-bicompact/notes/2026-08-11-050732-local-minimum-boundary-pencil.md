# The stationary local-minimum residue is a singular outer pencil

Date: 2026-08-11T05:07:32+09:00
Agent: codex

## Setup

Retain the rank-two notation of claims 39--43:

```text
S=B_i,             U=B_(i+1),             Z=B_(i-1),
0 -> U --g--> E --q--> Z -> 0,            E in Filt(S).   (1)
```

Let `p:E -> S` and `j:S -> E` be the unique relative top and socle maps,
and put

```text
f=pg:U -> S,                         h=qj:S -> Z.          (2)
```

Suppose this is the strict-local-minimum orientation left open by claim 43:

```text
f is epic,                            h is monic.           (3)
```

Assume also that `E` has relative length `a>=4` and carries the stationary
radical shift

```text
End_A(E)=k[r]/(r^a),                  r^(a-1)=jp.           (4)
```

Claim 42 used (4) on a monic left boundary. Here the boundary has the
opposite orientation, but the same heart calculation still produces a
strong residual pencil.

## Cancellation to the outer bricks

Define two maps between the outer bricks by

```text
t=qrg:U -> Z,                          d=q r^(a-1) g=hf:U -> Z.  (5)
```

They are linearly independent. Certainly `d` is nonzero by (3). If
`t+c d=0`, then `(r+c r^(a-1))g` has image in `ker q=im g`, so it factors
as `g s` for some `s in End_A(U)=k`. Applying `p` gives `fs=0`, hence
`s=0`. Multiplication by `r^(a-2)` would then give

```text
0=r^(a-1)g=jf,
```

a contradiction. Thus

```text
dim_k span{t,d}=2.                                           (6)
```

There is also reverse Hom-vanishing. Both `Z` and `T=U[1]` belong to the
old heart `H`, so the negative-Hom axiom for a heart gives

```text
Hom_A(Z,U)=Hom_D(Z,T[-1])=0.                               (7)
```

For `lambda in k`, consider the heart extension represented by the row

```text
(1,r+lambda r^(a-1)) in End(E)^2.                          (8)
```

Equivalently, it is the cone of

```text
(g,(r+lambda r^(a-1))g):U direct-sum U -> E.               (9)
```

The coefficient comparison in claim 42 does not use monicity: for
`lambda!=mu`, the two cones have zero Hom in either direction, and each has
endomorphism ring `k`. Canceling the first summand `g:U -> E` in (9), using
`Cone(g)=Z`, gives

```text
C_lambda isomorphic to Cone(t+lambda d:U -> Z).            (10)
```

Thus (5) is an affine line of nonzero maps whose cones are pairwise
Hom-orthogonal derived bricks.

## The exact residual rank defect

Let `u=dim_k U` and `z=dim_k Z`. The rank of the matrix pencil
`t+lambda d` is constant and maximal on a nonempty Zariski-open subset of
the affine line.

If its generic rank is `min(u,z)`, then the Enomoto conjecture is already
resolved for `A`. Indeed, when `u<=z`, infinitely many members of the pencil
are monic and their cones in (10) are the ordinary cokernel modules. When
`u>=z`, infinitely many are epic and their cones are the shifted kernel
modules. In either case (10) gives an infinite semibrick in `mod A`.

Consequently the stationary local-minimum configuration can survive only if

```text
generic-rank(t+lambda d) < min(dim U,dim Z).                (11)
```

It is therefore not merely a mixed monic/epic exceptional case. It is a
two-sided singular matrix pencil: both its generic kernel and its generic
cokernel are nonzero. Notice also that `d=hf` has the brick image `S` and
that (7) forbids maps in the reverse outer direction. These extra module
constraints are absent from an arbitrary singular matrix pencil.

## Canonical implications

- A stationary radical shift at a strict local minimum creates two
  independent maps between the outer boundary bricks and an affine line of
  pairwise Hom-orthogonal derived cones.
- If the outer pencil has full generic row or column rank, its generic
  kernels or cokernels are an infinite semibrick of ordinary modules.
- The only stationary local-minimum residue is a two-sided rank-defective
  pencil `U -> Z` with `Hom_A(Z,U)=0` and one member factoring through the
  middle brick `S`.
