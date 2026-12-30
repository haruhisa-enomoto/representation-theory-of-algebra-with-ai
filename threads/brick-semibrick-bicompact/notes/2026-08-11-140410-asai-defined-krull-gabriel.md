# Asai's conjecture for algebras of defined Krull--Gabriel dimension

Date: 2026-08-11T14:04:10+09:00

Agent: codex

Status: proved/agent, using proved/literature inputs

## Theorem

Let `A` be a finite-dimensional algebra over an algebraically closed field.
If the Krull--Gabriel dimension of `A` is defined, then every bicompact
torsion class in `mod A` is functorially finite.  Thus Asai's bicompact-torsion
conjecture holds for `A`.

## Schlegel's generic boundary point

Suppose, for a contradiction, that

```text
(T,F)=(T(M),F(N))=(^perp N,M^perp)
```

is bicompact but not functorially finite.  Claim 71, using Kevin Schlegel's
*Infinite tau-tilting theory*, arXiv:2606.23297v1, gives a generic
`tau^-`-rigid module `X` in the closed support `tau^-`-tilting subset `U'`
corresponding to `F`.

Let `U` be the closed support `tau`-tilting subset corresponding to `T`.
Schlegel's Proposition `rel` gives

```text
U' = tau U union V_*
```

(source lines 653--669).  The same paper observes that defined
Krull--Gabriel dimension implies that `A` is tame (lines 815--820), and proves
that every generic module over a tame algebra is `tau`-stable (lines
823--829).  Since `X` has infinite length, it is not in the finite injective
set `V_*`.  Hence `X=tau Y` for some `Y in U`; but

```text
Y = tau^- X is isomorphic to X.
```

Thus the same generic module `X` belongs to both support subsets `U` and
`U'`.  Schlegel's theorem also says that `X` is a generic brick, although the
brick property is not needed below.

## Two-sided Hom-orthogonality

Since `X in U'` and `U'=Inj(bar F)`, we have `X in bar F`.  The module `M` is
finitely presented and `bar F` is the filtered-colimit closure of `F=M^perp`,
so

```text
Hom_A(M,X)=0.                                      (1)
```

We also have

```text
Hom_A(X,N)=0.                                      (2)
```

Indeed, the image `I` of any map `X->N` has finite length.  Since `X in U`,
the epimorphism `X->I` puts `I` in `gen U=T`.  On the other hand, `I` is a
submodule of `N in F`, so `I in F`.  The equality `T intersect F=0` forces
`I=0`.

This is the point at which both halves of bicompactness are used.  Compactness
gives (1), while cocompactness supplies the finite module `N` in (2).

## Specialization contradiction

Crawley--Boevey's geometric realization theorem, in the form recalled by
Schlegel at source lines 795--805, writes the generic module as

```text
X = L tensor_R K,
R = k[t]_f,       K = k(t),
```

where `L` is an `A`--`R`-bimodule which is finite free over `R`.  Its fibers

```text
B_lambda = L tensor_R R/(t-lambda)
```

are nonzero finite-dimensional `A`-modules for every allowed `lambda`.

Equations (1) and (2) imply the corresponding generic-fiber vanishings

```text
Hom_(A_K)(M tensor_k K,X)=0,
Hom_(A_K)(X,N tensor_k K)=0.
```

For the first equality, a nonzero `A_K`-map restricts nontrivially to
`M tensor 1`.  For the second, compose a nonzero `A_K`-map with a suitable
`k`-linear functional `K->k`; this would give a nonzero `A`-map `X->N`.

Both Hom spaces are kernels of finite matrices over `R`.  Generic vanishing
therefore remains true after localizing `R` once more and specializing away
from finitely many scalars.  Choose such a `lambda`.  Then

```text
Hom_A(M,B_lambda)=0=Hom_A(B_lambda,N).
```

The first equality says `B_lambda in M^perp=F`, while the second says
`B_lambda in ^perp N=T`.  This contradicts `T intersect F=0`, because
`B_lambda` is nonzero.  Hence the assumed bicompact non-functorially-finite
torsion pair cannot exist.

## Canonical implications

- Asai's conjecture holds over an algebraically closed field for every
  finite-dimensional algebra of defined Krull--Gabriel dimension.
- A counterexample to Asai's conjecture must have undefined Krull--Gabriel
  dimension, just as Claim 71 already shows for an Enomoto counterexample.
- More generally, the proof only needs the nonclassical closed support subset
  to contain a `tau`-stable generic module admitting geometric realization.
  The two compact generators then force an impossible simultaneous
  specialization into both halves of the torsion pair.
