# Faithful reduction and the two Reiten--Ringel towers

Date: 2026-08-10T14:50:50+09:00
Agent: codex

## Result

Let `A` be a finite-dimensional algebra, let `(T,F)` be a torsion pair in
`mod A`, and put

```text
I = t(_A A),        B = A/I,
T_B = T intersect mod B,
```

where `t` is the torsion radical. Then `(T_B,F)` is a faithful torsion pair
in `mod B`. The passage from `A` to `B` preserves and reflects each of the
following properties:

```text
T is compact;
T is cocompact;
T is bicompact;
T is functorially finite.
```

If `(T,F)` is faithful and `T` is compact, the following are equivalent:

1. `T` is functorially finite;
2. the large HRS heart in `D(Mod A)` is locally noetherian;
3. the cotilting module inducing the large torsion pair is
   `Sigma`-pure-injective;
4. there is no infinite strict chain

   ```text
   Y_0 < Y_1 < Y_2 < ...
   ```

   in `F` such that `Y_{i+1}/Y_i` belongs to `T` for every `i`.

Consequently, any bicompact non-functorially-finite torsion pair has, after
the canonical faithful reduction, such a monomorphism ray. If
`T=T(M)`, the ray may be refined so that every nonzero cokernel is a quotient
of the one fixed finite-dimensional module `M`; in particular its dimensions
are uniformly bounded by `dim M`. Dually, a bicompact counterexample also
has an epimorphism coray inside `T` whose nonzero kernels lie in `F` and are
submodules of one fixed finite-dimensional cogenerator of `F`.

This does not prove Asai's conjecture: the remaining issue is whether the two
bounded towers can coexist. It replaces the former qualitative “infinite
composition process” by a concrete pair of module-theoretic obstructions.

## Canonical faithful reduction

The torsion radical `I=t(_A A)` is a two-sided ideal. It is a left ideal by
definition, and naturality of `t` with respect to all right-multiplication
endomorphisms of `_A A` makes it stable under right multiplication.

Every `Y in F` is annihilated by `I`. Indeed, for `y in Y` the map

```text
I -> Y,       a |-> ay
```

is `A`-linear, and it is zero because `I in T` and `Hom_A(T,F)=0`. Moreover,
`B=A/I` is the torsion-free quotient of `_A A`, hence belongs to `F`. It
follows that `(T_B,F)` is a torsion pair in `mod B` and is faithful because
`_B B in F`.

### Compactness

Suppose first that `T=T_A(M)`. If `X in T_B`, choose a filtration of `X`
whose factors lie in `Fac_A M`. Every intermediate term is a submodule of
the `B`-module `X`, hence is a `B`-module. A factor annihilated by `I` of a
finite sum of copies of `M` is already a factor of the corresponding sum of
copies of `M/IM`. Thus

```text
T_B = T_B(M/IM).
```

Conversely, suppose `T_B=T_B(L)`. For `X in T`, the submodule `IX` is a
factor of a finite direct sum of copies of the finite module `I`, while
`X/IX` lies in `T_B`. Hence

```text
T = T_A(I direct-sum L).
```

This proves that compactness is preserved and reflected.

### Cocompactness

The category `F` is the same full subcategory whether it is regarded inside
`mod A` or `mod B`. If `F=F_A(N)`, then `IN=0`, and a filtration of an object
of `F` by submodules of sums of copies of `N` is already a filtration in
`mod B`. Conversely the same filtration in `mod B` is one in `mod A`.
Therefore

```text
F=F_A(N)  if and only if  F=F_B(N).
```

This proves the assertion for cocompactness and hence for bicompactness.

### Functorial finiteness

For an `A`-module `X`, set

```text
X[I] = {x in X | Ix=0}.
```

Every morphism from an object of `F` to `X` factors through `X[I]`. Hence a
right `F`-approximation of the `B`-module `X[I]` is a right
`F`-approximation of `X` in `mod A`. The converse follows by restricting to
`B`-modules. Thus `F` is contravariantly finite in `mod A` if and only if it
is contravariantly finite in `mod B`. Smalo's torsion-pair symmetry now gives
the equivalence of functorial finiteness of `T` over the two algebras.

## The Reiten--Ringel criterion

Assume from now on that `(T,F)` is faithful. The direct-limit extensions
`(bar T,bar F)` form the cotilting torsion pair in `Mod A` corresponding to
`(T,F)`. Apply the right-module statements below to `A^op` to match the
project's left-module convention.

Colpi--Mantese--Tonolo, *On cotilting cotorsion and torsion pairs*,
arXiv:0806.4345v2, define the Reiten--Ringel condition at source lines
323--330. Their source lines 440--447 recall the correspondence between
faithful torsion pairs in finitely generated modules and cotilting torsion
pairs in all modules. Their Theorem at lines 487--498 and Proposition at
lines 502--513 identify the following conditions over a noetherian ring:

```text
the Reiten--Ringel condition;
Sigma-pure-injectivity of the cotilting module;
absence of an infinite chain Y_0<Y_1<... in F with torsion quotients.
```

Their Theorem at lines 365--396 identifies `Sigma`-pure-injectivity with
local noetherianity of the large HRS heart.

Saorin, *On locally coherent hearts*, arXiv:1605.02658v2, Theorem at source
lines 488--500, applies to the direct-limit extension of a torsion pair in
`mod A`: the large HRS heart is locally coherent and its finitely presented
objects are exactly the small HRS heart in `D^b(mod A)`.

It remains to connect this with compactness. By the one-sided part of the
HRS characterization recorded in claim 2, compactness of `T` says that every
nonzero object of the small heart has a simple subobject. If the large heart
is locally noetherian, every object of the small heart is noetherian. A
noetherian object `X` for which every nonzero quotient has a simple subobject
has finite length: repeatedly lift a simple subobject of the current quotient
to obtain a strict ascending chain in `X`; the noetherian condition forces
the process to terminate. Thus the small heart is a length category, and
claim 2 gives functorial finiteness of `T`.

Conversely, if `T` is functorially finite, the small HRS heart is a length
category. Since it is precisely the finitely presented part of the locally
coherent large heart, all finitely presented objects are noetherian. The
large heart is therefore locally noetherian, and the cited cotilting theorem
excludes a Reiten--Ringel chain. This proves all four equivalences.

## Uniformly bounded refinement

Suppose `T=T(M)` and let

```text
Y_0<Y_1<Y_2<...
```

be a Reiten--Ringel chain. Each quotient `Y_{i+1}/Y_i` lies in
`T(M)=Filt(Fac M)`. Pull a `Fac M`-filtration of that quotient back along
`Y_{i+1}->Y_{i+1}/Y_i`. All intermediate modules remain in `F`, because
they are submodules of `Y_{i+1}`. Finally, if a factor is a quotient of
`M^r`, filter it by the images of the first `j` summands of `M^r`. Its new
successive factors are quotients of `M`. Removing zero repetitions and
concatenating these finite refinements produces another infinite strict
chain in `F` with all successive quotients nonzero factors of `M`.

For a bicompact pair write `F=F(N)`. Apply the same theorem to the dual
torsion pair `(D F,D T)` in `mod A^op`. Cocompactness of `T` is compactness
of `D F`. Dualizing the resulting monomorphism ray gives epimorphisms

```text
X_0 <- X_1 <- X_2 <- ...
```

with every `X_i in T`, every kernel in `F`, and, after refinement, every
kernel a submodule of `N`. This is the promised bounded-kernel coray.

## Canonical implications

- Asai's conjecture reduces without loss to faithful torsion pairs by the
  canonical quotient `A/t(_A A)`.
- For compact torsion classes, failure of functorial finiteness is exactly a
  Reiten--Ringel chain obstruction.
- A bicompact counterexample must support simultaneous bounded-cokernel and
  bounded-kernel towers on the two sides of its torsion pair.
