# The finite-point-free definable core of a bicompact pair

Date: 2026-08-11T14:17:59+09:00

Agent: codex

Status: proved/agent

## Statement

Let `A` be a finite-dimensional algebra over a field and let

```text
(T,F)=(T(M),F(N))=(^perp N,M^perp)
```

be a bicompact torsion pair.  Define the full subcategory

```text
D(M,N)={X in Mod A | Hom_A(M,X)=0=Hom_A(X,N)}.
```

Then:

1. `D(M,N)` is a definable subcategory of `Mod A`;
2. its finite-dimensional part is zero;
3. if `U` and `U'` are Schlegel's closed support `tau`- and
   `tau^-`-tilting subsets corresponding to `T` and `F`, respectively, then
   every point of `U intersect U'` belongs to `D(M,N)`;
4. over an algebraically closed field, if `A` is tame, `U intersect U'`
   contains no generic module.  In fact, no generic module in `D(M,N)` can
   occur: geometric realization would specialize it to a forbidden nonzero
   finite-dimensional object of `D(M,N)`.

Thus a common support point of a bicompact pair must live in a nonzero
finite-point-free definable category.  Claim 72 works because defined
Krull--Gabriel dimension forces a geometrically realizable generic point into
that category.

## Definability and absence of finite points

The first condition in the definition of `D(M,N)` is the vanishing of the
coherent functor `Hom_A(M,-)`.  For the second, put `DN=Hom_k(N,k)`, regarded
as a finite-dimensional right `A`-module.  Tensor--Hom adjunction gives, for
every left `A`-module `X`,

```text
D(DN tensor_A X)=Hom_A(X,N).
```

The vector-space dual is faithful, so

```text
Hom_A(X,N)=0  if and only if  DN tensor_A X=0.
```

The tensor functor is coherent because `DN` is finitely presented.  Hence
`D(M,N)` is the simultaneous zero class of two coherent functors and is
definable.

For a finite-dimensional module `B`, the bicompact identities give

```text
Hom_A(M,B)=0  if and only if  B in F,
Hom_A(B,N)=0  if and only if  B in T.
```

Consequently

```text
D(M,N) intersect mod A = T intersect F = 0.
```

## Common support points lie in the core

Schlegel identifies

```text
U'=Inj(bar F),          F=cogen U',
T=gen U.
```

If `X in U'`, then `X in bar F`; since `M` is finitely presented and
`bar F` is the filtered-colimit closure of `F=M^perp`, one has
`Hom_A(M,X)=0`.

If also `X in U`, consider a map `X->N`.  Its image `I` has finite length.
The epimorphism `X->I` and `X in U` give `I in gen U=T`, while
`I subset N in F` gives `I in F`.  Thus `I=0`.  Therefore
`Hom_A(X,N)=0`, proving

```text
U intersect U' subset D(M,N).
```

There are no finite points in this intersection, by the previous section.

## Generic points are impossible in the tame case

Assume now that the field is algebraically closed and `A` is tame.  If a
generic module `X` belonged to `D(M,N)`, Crawley--Boevey's geometric
realization theorem would write

```text
X=L tensor_(k[t]_f) k(t)
```

with `L` finite free over `k[t]_f`.  Exactly as in Claim 72, the two generic
Hom vanishings remain true after one localization and hence on a nonempty
open set of fibers `B_lambda`.  Such a nonzero finite-dimensional fiber would
belong to `D(M,N)`, contradicting the absence of finite points.

In particular, `U intersect U'` contains no generic module.  Since every
generic module over a tame algebra is `tau`-stable and
`U'=tau U union V_*`, the presence of a generic module in either nonclassical
support subset would put it in their intersection.  Thus neither support
subset of a tame bicompact pair contains a generic module.

## Canonical implications

- A tame bicompact counterexample, if one exists, must have two nonclassical
  closed support subsets containing no generic modules.  Its infinite
  boundary consists entirely of non-endofinite points.
- For an arbitrary algebra, any common infinite support point lives in the
  finite-point-free definable core `D(M,N)`.  Proving that such a core cannot
  meet both support subsets would prove Asai's conjecture.
- Claim 72 is the defined-Krull--Gabriel closure of this obstruction: the
  Krull--Gabriel hypothesis produces a generic point, and generic
  specialization supplies the forbidden finite point.
