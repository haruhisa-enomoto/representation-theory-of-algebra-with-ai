# Fibers of complete determiner rows and finite tests for joins

Date: 2026-12-31T18:06:06+09:00
Agent: Codex (constructing agent)
Status: proved/agent, without independent audit or owner check

Let A be a finite-dimensional algebra over a field k, with finite-dimensional
left modules unless specified otherwise. Use [Claim 1](2026-10-23-083140-exact-deflation-intervals-and-finite-detection.md).
For an exact structure E, observing the Auslander interval at (C,Y) means
knowing its lower endpoint P_E(C,Y), the maps lifting through every
E-deflation ending in Y. A row fixes C and varies Y through all finite
modules. A finite family of rows is equivalent to one row at the direct
sum, since P_E is an additive ideal.

Two results address different amounts of information.

1. Each nonempty fiber of a row is a closed order interval of exact
   structures. We describe its endpoints in the Ziegler spectrum, with a
   particularly simple formula for finitely generated rows.
2. A list of interval observations suffices to recover the (C,Y) interval
   of every binary join exactly when for each indecomposable Z carrying a
   nonzero stable composite C → Z → Y, some observed pair has Z as a
   summand **on both sides**. Thus there is an exact finiteness criterion
   even for representation-infinite A.

## 1. The geometry of the lower endpoint of the fiber

Write D for k-duality and M=DC. Use Schlegel,
[Exact Structures and Purity](https://arxiv.org/abs/2406.19952v2),
local source `references/items/arxiv/2406.19952v2/source/main.tex`,
§1.6, lines 571–594 (abelian example and theorem labelled `sum`),
783–799 (finite points), 906–967 (ideals, duality and lemma labelled
`ideal`). Apply the correspondence on the **right** module side to the
dual exact structure DE. Exact structures ordered by inclusion correspond
in reverse order to definable classes X of arbitrary right modules containing
the injectives, or to their closed sets of indecomposable pure-injectives.
A join therefore intersects these sets or classes. The duals of the individual
maps in P_E(C,Y) form

    H_X(DY) = {DY → M factoring through an object of X}.

One may equivalently allow finite sums of points in the closed set. Finite
indecomposable modules are closed and isolated points. In particular we may
use as closed sets the indecomposable injectives plus any finite collection
of finite points, and may also remove a single noninjective finite point
from the whole spectrum. These are literature inputs. The conclusions about
observations below are deductions.

Let H be a proposed additive subfunctor of Hom(−,M) on finite right
modules, containing all maps through injectives. For each finite Z use

    D Hom(Z,M) = Z ⊗_A C.

For λ annihilating H(Z), consider the image functor on right modules

    F_{Z,λ}(N) = im[Hom(Z,N) → N ⊗_A C],    a ↦ (a ⊗ 1)λ.

On finite modules it is finitely presented. Indeed tensor by the finitely
presented left module C has a finite presentation by representables from a
free presentation of C, and coherent functors on mod-A form an abelian
category. The displayed formula on arbitrary modules is its filtered-colimit
extension. Its zero class is definable. Explicitly it is closed under
products and filtered colimits by finite presentation of Z and C, and under
pure submodules by injectivity after tensoring.

Let X_max be the common zero class for all these functors. For any N, even
infinite, the linear dual of N ⊗_A C is Hom(N,M). Thus N lies in X_max iff
every Z → N → M belongs to H(Z). This proves that X_max contains the
injectives and is the greatest definable class with H_X ⊆ H. In particular

    H is realizable  ⇔  H_{X_max}=H.

When realizable, X_max gives the **least** exact structure of the fiber.
Geometrically its closed set omits exactly the union of the basic opens
F_{Z,λ} ≠ 0. This also describes the restriction imposed by a single
functional on a single pair.

## 2. The other endpoint, including infinitely generated rows

First, suppose b:N → M restricts on every finite submodule L to a map in
H_X(L). Then b factors through a member of X. Choose factorizations
L → X_L → M and an ultrafilter on the finite submodules containing all
tails {L ⊇ L₀}. Map N to the ultraproduct of the X_L by using the first
map on each L and zero off it. The resulting map is linear over A since
any finite set is eventually in L. The ultraproduct belongs to X as a
filtered colimit of products. The second maps give a map to the ultrapower
of M and the composite is the diagonal of b. This diagonal embedding of M
splits over A. In fact the ultrapower is M ⊗_k k^𝒰 by finite
dimensionality (k^𝒰 denotes the ultrapower), and a k-linear functional
sending 1 to 1 supplies the retraction.

Suppose now H_X=H_W=H. For h:Z → M in H(Z), factor it through X₁ in X.
The map X₁ → M restricts on each finite submodule to an element of H,
so by the preceding observation it factors through X₂ in W. Repeat with
X and W interchanged. The filtered colimit of

    Z → X₁ → X₂ → X₃ → ⋯

has a map to M inducing h. Both parity subsequences are cofinal, so the
colimit belongs to X ∩ W. Consequently H_{X ∩ W}=H. This argument uses
equality of the rows throughout.

For a nonempty set of classes with the same row, every finite nonempty
intersection has this row. For each such intersection choose a factorization
of h. Take the ultraproduct of the middle modules along an ultrafilter on
the finite nonempty subsets containing all tails. For each class we may
restrict the ultrafilter to the tail on which all factors are in that class.
Hence the ultraproduct belongs to the whole intersection, and the same
retraction as above yields a factorization of h. There is only a set of
definable classes, by the closed-set description. Thus X_min, the
intersection of all classes realizing H, realizes H. It gives the
**greatest** exact structure of the fiber. Monotonicity now gives precisely
the closed order interval with these endpoints.

Suppose H is generated by one right-minimal map g:B → M, so
H=im Hom(−,g). This includes finite generation by taking a sum and removing
redundancy. Then X_min is the definable closure of B and the injectives.
Indeed, in any realizing class write g=ba via N in that class. Each finite
restriction of b factors through g. The ultraproduct argument, now with
constant middle module B and a retraction of its ultrapower, gives b=gc.
Thus g=gca, so ca is invertible by minimality and B is a summand of N.
Conversely B and the injectives in the realizing class suffice to produce
all of H. The closed set for X_min consists just of the indecomposable
summands of B and the indecomposable injectives.

In finite representation type every row is finitely generated by taking
bases at the finitely many indecomposables. In left-module notation take
a left-minimal generator C → B' for P_E(C,−). The possible sets of
nonprojective indecomposable E-projectives are **all** subsets between

    {nonprojective indecomposable summands of B'}
    and
    {nonprojective indecomposable Z with P_E(C,Z)=Hom(C,Z)}.

Indeed the second set is the finite-point condition for X_max, by
postcomposition, and all choices of finite points are closed. In this
finite-type assertion there are no extra infinite points, for example
because the definable closure of the finite additive generator contains
all filtered colimits of finite modules and its finite set of points is
already closed. The fiber is therefore Boolean.

## 3. Exactly which tests suffice for joins

Fix finite C,Y. Put R=R(C,Y), the isomorphism classes of finite
indecomposables Z for which some composite C → Z → Y does not factor
through an ordinary projective. Call such a composite stably nonzero.
An observation at (U,V) means the **actual** submodule P_E(U,V), or
equivalently the actual Auslander interval, for each input E.

**Theorem.** Consider the condition that each Z in R occurs as a direct
summand of both U_i and V_i for some i in a fixed list of pairs (U_i,V_i).
The property to be tested is whether the observations on the two inputs
determine P_{E ∨ E'}(C,Y) for all E,E'.

- For **finite R** the property is equivalent to that condition for lists
  of any size.
- For **arbitrary R** the simultaneous summand condition is necessary.
  A fixed **finite** list works if and only if it satisfies that condition,
  which already forces R finite.

For necessity take the split exact structure (all points), and the structure
obtained by omitting just DZ. They have equal observations on every pair
not containing Z on both sides. To see this, decompose each side into
indecomposables. In each block some endpoint differs from Z, so every map
factors through that endpoint and belongs to both ideals. For the other
input use just the injective points and DZ. Intersecting retains DZ for
the first choice and loses it for the second. The output ideals differ at
(C,Y) by the definition of R.

Here is the finite-support argument needed for sufficiency. Suppose R is
finite, and use Z₀=DY. For every λ annihilating the maps Z₀ → M through
injectives, the functor F_{Z₀,λ} of §1 on finite right modules vanishes
on all indecomposables except possibly DZ for Z in R. This follows by the
tensor pairing. Hence it has finite length in the functor category:
the sum of the dimensions of its values on this finite list bounds the
length of any strict chain. Its simple factors are the simple tops

    S_L = Hom(L,−)/rad(L,−),     L=DZ for Z in R.

Indeed any simple factor receives a nonzero map, necessarily epic, from a
representable at one of these indecomposables, whose unique simple quotient
is the displayed top.

The filtered-colimit extension of S_L vanishes on any module N without
a summand L. Otherwise some map L → N, given at a finite stage, represents
a nonzero class in the colimit. It splits into every finite overmodule of
that stage, since a nonsplit inclusion or map out of indecomposable L is
radical there. The retractions assemble into a retraction N → L by the
tail-ultraproduct argument of §2. This contradicts the assumption. Since
filtered colimits are exact, F_{Z₀,λ} also vanishes on every indecomposable
point outside the indicated finite list. In particular no infinite point
can contribute a stably nonzero composite. This step is necessary even
though C and Y are finite.

For an exact structure E write J(E) for the Z in R with 1_Z in P_E(Z,Z).
Equivalently DZ is a point of its closed set, by factorization of the
identity and summand closure. A test containing Z on both sides recovers
this bit by projection and inclusion. Schlegel's factorization lemma and
the preceding vanishing result now give

    P_{E ∨ E'}(C,Y)
      = [proj](C,Y) + ∑_{Z ∈ J(E) ∩ J(E')} [add Z](C,Y),

where brackets mean the subspace of maps factoring through the indicated
category. This proves the precise assertions. When R is finite and nonempty
one pair (⊕R,⊕R) suffices. When R is empty the result is constant.

The same formula holds on a family whose closed sets consist of the
injectives and points from a known finite pool, with R first intersected
with that pool. In that case the finite-support argument is unnecessary.

### Sharpness for diagonal observations

If R is infinite, even **all indecomposable projectivity bits** fail together.
Indeed some single λ annihilating [inj](Z₀,M) makes F_{Z₀,λ} nonzero
at infinitely many distinct DZ by taking a basis of the annihilator.
Take a nonprincipal ultraproduct N of these DZ. A finitely presented
functor, extended by filtered colimits, commutes with ultraproducts by
its finite presentation by representables. Hence F_{Z₀,λ}(N) ≠ 0.
On the other hand every simple S_L for finite noninjective L has zero
value there, since it is finitely presented using a left almost split
map and is nonzero on at most one factor. In particular N has no such
summand. The definable class of modules without finite noninjective
summands corresponds to the structure generated by all AR sequences
(Schlegel, cited source lines 1031–1043, label `alm`). Its row therefore
contains a stably nonzero map at our pair. The ordinary abelian structure
has none. They agree on all the indicated diagonal tests as regards
**membership of identities**, though their whole endomorphism subspaces
may differ. Joining either with the split structure changes neither one.
Thus even the complete list of finite relative projective objects works
exactly in the finite-R case.

## 4. Complete rows can still lose joins

In the [type A₃ example](2026-10-23-083140-exact-deflation-intervals-and-finite-detection.md)
let C=[1,2] and Y=S₁. The projection C → Y is stably nonzero, since
Hom(C,[1,3])=0 and [1,3] covers Y. Thus Y belongs to R but is not a
summand of C. The necessity proof already gives indistinguishable first
inputs for **every** target in the C-row, with different joins at (C,Y).
Equivalently one can use the split structure and the structure generated
by the AR sequence ending in Y, with the second input having just Y as
extra projective. Closed fibers need not be a lattice congruence.

## Canonical implications

The row fibers, the finite-test problem for a specified output, and the
relation with closed loci are settled as above. No priority claim is made.
All examples are analytic. No computational data were used.
