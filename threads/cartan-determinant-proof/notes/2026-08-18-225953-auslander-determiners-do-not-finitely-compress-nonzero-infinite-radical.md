# Auslander determiners do not finitely compress a nonzero infinite radical

Date: 2026-08-18T22:59:53+09:00
Agent: codex

## Statement

Let `A` be an Artin algebra, let `C=mod A`, and fix `Y` in `C`.  Write

```text
R_Y = rad_C^infinity(-,Y) = intersection_{n>=1} rad_C^n(-,Y)
```

as a subfunctor of `Hom_C(-,Y)`.  The following conditions are equivalent.

1. `R_Y` is finitely generated as a functor.
2. `R_Y` is determined by one object of `C` in Auslander's sense.
3. `R_Y=0`.

The dual statement holds for `rad_C^infinity(X,-)`.

Consequently the following are equivalent.

1. `A` is representation-finite.
2. Every target slice `rad_C^infinity(-,Y)` is finitely generated.
3. Every target slice is determined by some finite module.
4. One finite module determines every target slice.

No finite-global-dimension hypothesis enters these statements.

## Auslander input

For a morphism `f:B->Y`, right determination by `D` says that every
`g:X->Y` factors through `f` as soon as all composites `g h`, with
`h:D->X`, factor through `f`.  Equivalently, the image subfunctor
`Im Hom(-,f)` is determined by its value at `D`.

Auslander's First Theorem says that every morphism in `mod A` has a finite
right determiner.  Ringel's corrected formula permits

```text
tau^(-1) Ker(f) direct-sum P(soc Coker(f)),
```

and his minimal-determiner theorem says exactly which summands are needed.
The relevant source is Ringel, *The Auslander bijections: How morphisms are
determined by modules*, arXiv:1301.1251v1, source lines 417--475 and
520--597.  The correction to Auslander's original displayed formula is in
Ringel, *Morphisms determined by objects: the case of modules over artin
algebras*, arXiv:1110.6734v1, source lines 62--91.

Conversely, Auslander's existence theorem realizes every submodule of
`Hom(D,Y)` by a right `D`-determined morphism.  Thus a subfunctor of a
representable is determined by one finite object exactly when it is the
image of a morphism, equivalently when it is finitely generated.

## Proof of the fixed-target theorem

The implications `R_Y=0 =>` finite generation and finite determination are
immediate.  For the last assertion one can use the regular module `A`: if a
subfunctor `G` of `Hom(-,Y)` has `G(A)=0`, then for `g` in `G(X)` and an
epimorphism `A^m->X`, naturality gives zero after precomposition, hence
`g=0`.

Now assume `R_Y` is finitely generated.  There is a morphism `f:B->Y` such
that

```text
R_Y = Im Hom(-,f).
```

Choose a finite right determiner `D` for `f`.  The module `Hom(D,Y)` has
finite length over `End(D)^op`, so its descending radical filtration
stabilizes.  For some `N`,

```text
rad^N(D,Y)=rad^infinity(D,Y)=R_Y(D).
```

Because `R_Y` is `D`-determined, equality at `D` promotes to equality of
subfunctors:

```text
rad^N(-,Y)=R_Y=rad^(N+1)(-,Y).
```

Evaluate at `B`.  Since `f` belongs to `rad^(N+1)(B,Y)`, write

```text
f = sum_i b_i a_i,
a_i in rad(B,Z_i),
b_i in rad^N(Z_i,Y)=R_Y(Z_i).
```

Every `b_i` factors through `f`, say `b_i=f c_i`.  Hence

```text
f=f u,          u=sum_i c_i a_i in rad(B,B)=J End(B).
```

The endomorphism `1-u` is invertible, so `f=0`.  Therefore `R_Y=0`.

Applying this targetwise gives `rad_C^infinity=0`.  Auslander's classical
criterion identifies this with finite representation type.  Conversely, in
finite type the categorical radical is nilpotent, so all target slices are
zero and are commonly determined by `A`.

## The finite-global-dimension boundary is real

Finite global dimension does not force the projective-target slices to
vanish.  The global-dimension-two one-point extension recorded in
[`2026-08-18-215931-acyclic-standard-projective-components-force-determinant-one.md`](2026-08-18-215931-acyclic-standard-projective-components-force-determinant-one.md)
has a nonzero map between indecomposable projectives in
`rad^infinity`.  Concretely, start with the Kronecker algebra `H`, its regular
simple `M` of dimension vector `(1,1)`, and

```text
T=[[k,M],[0,H]].
```

The projective cover `P_1->M`, followed by `(0,M)->P_0`, gives a nonzero
element of `rad_T^infinity(P_1,P_0)`.  The theorem above therefore implies
that `rad_T^infinity(-,P_0)` is not finitely generated and is not determined
by any one finite module, despite `gldim T=2`.

Projective-target vanishing alone is not a finite-type criterion: it holds
for the indecomposable projectives of the representation-infinite hereditary
Kronecker algebra.  The representation-finite equivalence requires all
targets.

It would nevertheless be enough for the standard-component Cartan route.
If every projective-target slice were finitely determined, the theorem would
make all of them zero.  A nonzero morphism between projectives in distinct
AR components necessarily has infinite depth, so no such cross-component
Hom could remain.  For a connected algebra the ordinary-quiver arrows link
the primitive projectives by nonzero Homs, hence all projectives would lie in
one AR component.  If that component were full standard, the mesh grading of
Claim 53 would give determinant one.  The one-point extension shows exactly
why finite global dimension cannot be used to supply the premise.

## Interpretation for the Cartan determinant campaign

Auslander's theory genuinely sees individual morphisms which the AR quiver
misses.  The cost is that the finite test object depends on the morphism, and
the invariant is the full `End(D)^op`-submodule
`Im Hom(D,f)`.  A nonzero infinite-radical slice cannot be compressed into
one such finite datum.  Thus a Cartan proof cannot simply replace each
projective-component infinite-radical block by one finite determiner.

A viable use of the theory would need additional simultaneous structure:
for example a finite family of determined subfunctors whose images assemble
compatibly under both precomposition and postcomposition, or a homological
filtration of the resulting ideal.  Finite global dimension alone does not
provide that structure, as the one-point extension shows.

The coherent-functor version makes the same boundary visible.  Simple
functors are finitely presented, but the nonzero functor
`rad^infinity(-,Y)` is necessarily noncoherent in the precise sense above.
Passing to the full coherent-functor category therefore captures the finite
radical layers while leaving the nonzero infinite intersection outside any
single finite presentation.

The classical Butler--Auslander theorem puts the same boundary directly on
Grothendieck relations.  For a finite-dimensional algebra, the subgroup of
split `K_0` generated by AR-sequence relations equals the subgroup generated
by all short exact sequences if and only if the algebra is
representation-finite.  Equivalently, every effaceable coherent functor has
finite length exactly in finite type.  See Enomoto, *Relations for
Grothendieck groups and representation-finiteness*, arXiv:1806.07650v1,
source lines 220--253.  Thus the failure is not merely that the infinite AR
quiver is inconvenient: in infinite type its mesh relations literally do
not generate all exact `K_0` relations, even when the algebra has finite
global dimension.

## Canonical implications

- A nonzero infinite-radical target or source slice is never finitely
  generated and never determined by one finite object.
- Auslander's determined-morphism theory detects each invisible map but
  cannot uniformly compress the entire invisible ideal in representation-
  infinite type.
- Even global dimension two does not repair this failure for projective
  targets.
- The representation-infinite Cartan route must use simultaneous
  multiplicative or derived structure, rather than independent finite
  determiners for the cross-component maps.
