# Finite-dimensional realization gives a degreewise-nilpotent strict model

Date: 2026-08-08T15:48:24+09:00
Agent: codex
Type: proof and realization-sensitive reduction

Update, 2026-09-05: the strict corner construction below remains valid.
The proposed abstract dg no-loop statement based only on degreewise
nilpotence is refuted by the
[sixth-power strict dg realization](2026-09-05-103305-sixth-power-strict-dg-realization.md).
Its ordinary finite-dimensional Morita-context realization remains open.

## Statement

Let `A` be a finite-dimensional split basic algebra, let `p` be primitive,
put `f=1-p`, and let `S` be the simple at `p`. The idempotent derived quotient

```text
Q=A /^L AfA
```

has an augmented strict dg model `C` with the following properties:

```text
C^0=pAp,
C^(-n)=pAf tensor_k (fAf)^(tensor_k(n-1)) tensor_k fAp     (n>=1),
dim_k C^(-n)<infinity.
```

If `I=ker(C->k)` and `J=rad(A)` satisfies `J^ell=0`, then

```text
I^r intersect C^(-n)=0
whenever r>(n+1)(ell-1).                                  (1)
```

Thus the augmentation ideal is nilpotent in every fixed cohomological
degree, with a linear bound on its nilpotence index. This is stronger than
cohomological local finiteness and stronger than mere finite-dimensionality
of each chain group.

Consequently, a hypothetical bounded Extension pattern produces a
connective augmented dg algebra `C` such that

```text
gldim_dg(C)<infinity,
H^0(C) is finite-dimensional local and nonsemisimple,
I is degreewise nilpotent as in (1).                       (2)
```

The following dg no-loop statement would therefore prove the full Extension
Conjecture in the present field scope:

> If a connective augmented dg algebra has finite dg global dimension,
> finite-dimensional local `H^0`, and a degreewise-nilpotent augmentation
> ideal, then `H^0` is semisimple.

This statement is not proved here. The point of (1) is to isolate the strict
Artinian realization property missing from the Pagoda boundary.

## The strict corner model

Use the Braun--Chuang--Lazarev model

```text
Q_h=A<h>/(hf=fh=h),             |h|=-1,       d(h)=f.
```

Put `C=pQ_hp`, with unit `p`. A degree `-n` word in this corner has exactly
the form

```text
u h gamma_1 h ... h gamma_(n-1) h v,
u in pAf,       gamma_i in fAf,       v in fAp.
```

This gives the displayed chain spaces. In particular every chain group is
finite-dimensional.

There is a unital augmented dg map `C->Q_h`: write an element of `C` uniquely
as `lambda p+x`, with `x` in the augmentation ideal, and send it to
`lambda 1+x`. It induces the same cohomology map as the corner inclusion,
because `1-p=f=d(h)`. The cohomology of the derived quotient is supported on
the `p`-`p` corner, so this map is a quasi-isomorphism. Hence `C` is a strict
unital dg model of `Q`.

The explicit model is Braun--Chuang--Lazarev, arXiv:1505.01146v3,
`localisation.tex` lines 1555--1565; Booth gives the same model and the
corner-supported cohomology calculation at arXiv:1810.10060v3,
`dqdefm.tex` lines 792--818.

## Proof of degreewise nilpotence

The degree-zero part of `I` is

```text
I intersect C^0=pJp.
```

Also `pAf` and `fAp` lie in `J`, since their endpoint idempotents are
orthogonal. Consider a monomial occurring in a product of `r` homogeneous
elements of `I` and having total cohomological degree `-n`. After multiplying
adjacent endpoint coefficients, it is a word with `n` copies of `h` and
therefore `n+1` coefficient slots in `A`.

Every degree-zero factor from `I` contributes a radical factor to one of
these slots. Every negative-degree factor contributes radical endpoint
coefficients from `pAf` and `fAp`, and in particular contributes at least one
radical factor. Thus at least `r` radical factors are distributed among the
`n+1` coefficient slots. If

```text
r>(n+1)(ell-1),
```

some slot belongs to `J^ell=0`. Every such monomial vanishes, proving (1).

## Why the Pagoda model does not have this strict property

For the `n`-Pagoda, Booth gives the strict Koszul-dual model freely generated
by

```text
|xi|=0,       |zeta|=-1,       |theta|=-2,
d(zeta)=xi^n,       d(theta)=[xi,zeta].
```

It is quasi-isomorphic to the simpler model in which `xi` commutes with
`zeta` and `d(zeta)=xi^n`. In either model the degree-zero chain algebra is
the polynomial algebra `k[xi]`; all powers of the augmentation element `xi`
remain nonzero. Thus these displayed Pagoda models are neither
degreewise-finite in chain degree zero nor degreewise-nilpotent.

This comparison is at Booth, arXiv:1911.09626, `thesis.tex` lines
3366--3389. Degreewise nilpotence is a property of a chosen strict model,
not a quasi-isomorphism invariant, so the conclusion is deliberately only
that ordinary finite-dimensional realization supplies extra strict data
absent from the standard Pagoda model.

## Why truncation does not yet prove the dg no-loop statement

Good Postnikov truncations of `C` are finite-dimensional total dg algebras,
but perfection of the residue over `C` need not descend to perfection over a
truncation. Base-changing a finite semifree resolution creates new homology
at the lower truncation boundary. As the cutoff moves left, this error moves
to increasingly negative degrees rather than disappearing at any finite
stage. This is the same inverse-limit phantom tail that invalidates the
withdrawn proof.

The nilpotent-ideal transfer theorem of Efimov--Orlov and its dg-global-
dimension version require one globally nilpotent kernel, or a tensor-
nilpotent comparison cone. Condition (1) supplies no uniform exponent over
all negative degrees. Therefore those theorems do not close (2).

## Canonical implications

- The missing Artinian input can be stated intrinsically on a chosen strict
  derived-quotient model: its augmentation filtration is nilpotent in every
  chain degree, with a linear bound.
- The standard Pagoda dg model avoids this condition through the polynomial
  degree-zero generator `xi`, even though its `H^0` is truncated.
- A dg no-loop theorem for finite global dimension plus degreewise
  nilpotence would settle Extension; proper truncation alone does not prove
  that theorem.
