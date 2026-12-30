# A bounded loop gives a finite-global-dimension but nonproper derived quotient

Date: 2026-08-08T14:24:26+09:00
Agent: codex
Type: proof and structural reduction

Correction, 2026-10-08: the direct amplitude-inequality application below
does not check the cited theorem's central commutative base hypothesis.
The nonproperness conclusion is retained by the
[replacement proof using smoothness and Hochschild homology](2026-10-08-000430-regular-bridges-and-the-proper-quotient-obstruction.md),
which also establishes it for split basic algebras over every field.

## Statement

Let `A` be a finite-dimensional basic algebra over an algebraically closed
field, let `p` be primitive, put `f=1-p`, and let `S` be the simple at `p`.
Assume

```text
Ext_A^1(S,S) != 0,
Ext_A^i(S,S)=0 for i>N,
Ext_A^N(S,S)!=0.
```

For the connective idempotent derived quotient

```text
Q=A /^L AfA
```

one has

```text
gldim_dg(Q)=pd_Q(S)=N<infinity,
H^0(Q)=A/AfA is local and nonsemisimple,
sum_i dim_k H^i(Q)=infinity.
```

Thus a hypothetical Extension-Conjecture counterexample produces a local
connective dg algebra of finite global dimension which is not proper. Since
each cohomology group of `Q` is finite-dimensional, its negative cohomology
is nonzero in infinitely many degrees. This is the precise way in which the
derived quotient evades the ordinary local finite-global-dimension
obstruction.

## Finite dg global dimension

Claim 1 gives the derived-quotient identification

```text
RHom_Q(S,S) ~= RHom_A(S,S),
```

and identifies bounded total self-Ext with `S in perf(Q)`. The semisimple
quotient of the finite-dimensional local algebra `H^0(Q)` is exactly `S`.
Kostas proves for every connective dg algebra `C` over a field with
finite-dimensional `H^0(C)` that

```text
gldim_dg(C)
  =pd_C(H^0(C)/rad H^0(C))
  =min{n: Hom_D(C)(s,s[i])=0 for every i>n}.
```

Applying this to `Q` and using the displayed derived-quotient
identification gives `gldim_dg(Q)=N` (arXiv:2604.13698v1,
`main__1_.tex` lines 616--642).

This conclusion is stronger than merely saying that the residue is
perfect, but it does not imply that `H^0(Q)` has finite ordinary global
dimension. Kostas records the model

```text
k<x,y>,  |x|=0, |y|=-1, d(y)=x^2,
```

whose dg global dimension is finite while its degree-zero cohomology is the
dual numbers (lines 743--748). Hence no truncation from `Q` to `H^0(Q)` is
available on this evidence alone.

## Nonproperness

The derived quotient is locally finite. Indeed, the explicit
Braun--Chuang--Lazarev model is

```text
A<h>/(hf=fh=h),        |h|=-1,        d(h)=f.
```

Every fixed-degree word space is finite-dimensional because `A` is
finite-dimensional, so every `H^i(Q)` is finite-dimensional
(arXiv:1505.01146v3, `localisation.tex` lines 1555--1565).

Suppose that `Q` were proper. It would then have finite cohomological
amplitude. Claim 1 makes its residue `S` a nonzero perfect `Q`-module of
amplitude zero. Jorgensen's local amplitude inequality therefore gives

```text
amp(Q)<=amp(S)=0.
```

The connective algebra `Q` would be quasi-isomorphic to `H^0(Q)`. The
residue would consequently have finite ordinary projective dimension over
the finite-dimensional local algebra `H^0(Q)`. But the loop assumption
makes `H^0(Q)` nonsemisimple, so its unique simple has a self-loop; the
Strong No Loop Theorem rules out finite projective dimension. This is a
contradiction. The amplitude input is Jorgensen,
arXiv:math/0601416v1, TeX lines 535--570 and 741--769; the same application
is spelled out by Raedschelders--Stevenson,
arXiv:1903.02849v2, TeX lines 711--724.

It follows that `Q` is nonproper. Local finiteness then forces nonzero
negative cohomology in infinitely many degrees.

## Canonical implications

- Eventual marked self-Ext vanishing is equivalent here to finite dg global
  dimension of the local derived quotient, not merely to one compactness
  assertion.
- The missing Extension theorem cannot be an abstract statement that local
  connective dg algebras of finite global dimension have semisimple `H^0`;
  the displayed two-generator dg algebra already disproves that statement.
- Ambient Artinianity must prevent the required *nonproper* negative tail.
  Any proof that first assumes or derives properness has already supplied
  the decisive missing step.
