Date: 2026-09-07T18:10:37+09:00
Agent: Codex
Status: proved/agent

# Relative Frobenius models for periodic deletions

## 1. Result and its scope

Let A be a finite-dimensional representation-finite algebra over a field
k. Let T be any union of complete cycles of the Auslander–Reiten
translation on indecomposable A-modules. Let G contain one representative
of each indecomposable outside T, and write [G] for the ideal of maps
factoring through add G. In particular G contains a projective generator
and an injective cogenerator. No algebraic-closedness or characteristic
hypothesis is needed in this note.

Declare a short exact sequence of right A-modules

```text
xi: 0 -> X -> Y -> Z -> 0                              (1)
```

to be F-exact when Hom_A(G,Y) -> Hom_A(G,Z) is surjective.
Then the following assertions hold.

1. F-exactness is equivalent to surjectivity of
   Hom_A(Y,G) -> Hom_A(X,G). These sequences give a Frobenius exact
   structure on the underlying abelian category mod A. Its projective
   and injective objects are exactly add G.
2. Its stable category is the additive completion of the literal
   object-deletion quotient of ind(mod A) by the objects outside T.
   Its indecomposables are exactly T, and its almost split sequences
   are the ordinary ones ending in T. Relative extension duality is
   given by (5) below.
3. Put B=End_A(G), with ordinary functional composition as its algebra
   multiplication, so H=Hom_A(G,-) takes values in right B-modules by
   precomposition. Then H identifies this Frobenius category exactly
   with the category GP(B) of finitely generated Gorenstein-projective
   B-modules, with its inherited short exact sequences. The algebra B
   has injective dimension at most two on both sides and dominant
   dimension at least two on both sides. It has finite GP type.
4. B is self-injective if and only if G is projective over A. Otherwise
   both its injective and dominant dimensions are exactly two, on
   both sides. If T is the entire periodic part, B is self-injective
   if and only if A is self-injective.

Thus a realizable periodic deletion has more structure than a stable
mesh presentation satisfying deletion-brick: it has a finite Frobenius
model whose underlying category is an actual finite module category.
The corresponding endomorphism algebra has the two homological
dimension bounds in assertion 3. Merely finding a Frobenius model,
without this abelian finite-module structure, does not establish the
required realization.

This reconstructs the relevant relative-homology argument in the
program's accepted AR and elementary homological baseline. It is not
a new classification of Frobenius categories. In particular it does
not yet eliminate any of the residual D/E models or determine the
marking of the explicit multiplicative algebra S(P).

## 2. Equality of the two exactness conditions

We use the ordinary AR equivalence and its natural perfect pairing

```text
tau: underline(mod A) -> overline(mod A),
Ext^1_A(Z,X) x overline Hom_A(X,tau Z) -> k.            (2)
```

The underline kills maps through projectives and the overline kills
maps through injectives. This is textbook AR duality, not a mesh
normalization assertion. Translation carries the nonprojective
summands of G onto its noninjective summands: the complement T is a
union of complete translation cycles. Equivalently,

```text
tau(underline add G)=overline add G.                  (3)
```

Pullback of xi along f:U->Z vanishes for every U in add G exactly
when xi is F-exact. By naturality and nondegeneracy of (2), these
pullbacks vanish exactly when xi annihilates all composites

```text
X -> tau U --tau f--> tau Z
```

in the costable category. Fullness of the AR equivalence says that,
as f varies, its translated class gives every costable map
tau U->tau Z. Therefore these composites span precisely the ideal
of maps factoring through tau(underline add G).

On the other hand, every pushout of xi along X->V, V in add G,
vanishes exactly when xi annihilates the ideal of maps X->tau Z
factoring through add G. Such vanishing is equivalent to every
map X->G extending to Y. The two ideals agree by (3). This proves
the equivalence of the two exactness conditions. Projective summands
of Z cause no exception, since their extension groups vanish.

The same annihilator argument retains the exact quotient, giving
the natural isomorphism

```text
D F(Z,X) = Hom_A(X,tau Z)/[G](X,tau Z).               (4)
```

Here F(Z,X) denotes the vector subspace of Ext^1_A(Z,X) represented
by F-exact sequences and D=Hom_k(-,k). The costable quotient in
(2) disappears from (4) because G already contains every injective.
Translation descends to an equivalence on mod A/[G], again by (3).
Writing Hom_T for morphisms in that quotient, (4) is

```text
D F(Z,X) = Hom_T(X,tau Z).                           (5)
```

## 3. The Frobenius structure and the surviving almost split sequences

The relative deflations are ordinary epimorphisms for which Hom(G,-)
is surjective. They are closed under composition and ordinary
pullback. By Section 2, the relative inflations are ordinary
monomorphisms for which Hom(-,G) is surjective; these are closed
under composition and ordinary pushout. Split sequences and
isomorphic copies are included. These facts verify the exact-category
axioms directly inside mod A.

For any X, choose bases of the finite-dimensional spaces Hom(G_i,X)
and take their evaluation map G_X->X, where G_X is a finite sum
of summands of G. It is an epimorphism because G contains a
projective generator; by construction it is a right add G
approximation. Its kernel sequence is F-exact. Consequently there
are enough relative projectives, and every relative projective is
a summand of such a G_X, by splitting that sequence.

Dually, the coevaluation map X->G^X obtained from bases of
Hom(X,G_i) is a monomorphism and a left add G approximation.
Its cokernel sequence is F-exact by Section 2. This proves that
there are enough relative injectives and that they too are exactly
add G. The resulting exact category is Frobenius.

Its stable quotient kills precisely [G], so assertion 2's identification
of additive categories is literal. An indecomposable outside G
survives with a local endomorphism ring: every endomorphism factoring
through G is radical, since an invertible such map would make that
indecomposable a summand of G. Distinct surviving indecomposables
remain distinct by the same lifting-of-inverses argument. Their
direct sums supply the additive completion.

For Z in T, its ordinary almost split sequence

```text
0 -> tau Z -> E_Z -> Z -> 0                           (6)
```

is F-exact. No map from G to Z is a retraction, since Z is not
a summand of G. Every such map therefore factors through the
right almost split map in (6). Sequence (6) remains
nonsplit and retains its ordinary left and right almost split
factorization properties. Thus it is a relative almost split
sequence as well.

Deleting its G summands gives the stable mesh. Between surviving
indecomposables, [G] is contained in the square of the ordinary
categorical radical: a factorization through an indecomposable G_i
uses two radical maps. Therefore passing to the quotient neither
creates nor removes irreducible arrows between surviving objects.
Its translation is the original tau.

For clarity, its suspension can also be obtained without a
triangulated-category classification. Choose an F-exact sequence
0->X->G^X->Sigma X->0. Extension and lifting through relative
injectives define Sigma on the stable quotient. Relative projective
approximations define the inverse Omega; comparing the two
sequences by pushout and pullback gives Sigma Omega X and
Omega Sigma X isomorphic to X modulo add G. The connecting map
for the chosen sequence identifies

```text
Hom_T(Z,Sigma X) = F(Z,X).                           (7)
```

Indeed every F-extension pushes out trivially into the relative
injective G^X, so it comes from that connecting map. Its kernel
is exactly [G]: maps factoring through a relative projective lift
through G^X->Sigma X. Combining (5) and (7) gives Serre duality

```text
D Hom_T(Z,Y) = Hom_T(Y,Sigma tau Z).                 (8)
```

Only the explicit Frobenius model and these elementary quotient
constructions are needed here; no classification of finite
triangulated or self-injective categories is used.

## 4. A finite algebra recording the nonperiodic attachments

The generator property of G makes H=Hom_A(G,-) fully faithful
on all of mod A. Here is a useful verification. A right B-linear
map H(X)->H(Y) restricts at a projective-generator summand of G
to a map X->Y under the usual Morita evaluation. Compatibility
with the maps from that generator to every summand of G forces
the entire transformation to be postcomposition with this map.
Conversely every A-linear map supplies such a transformation.
One can replace G by a finite sum containing A itself for this
argument; this only gives a matrix enlargement of B and does not
change full faithfulness.

We use the following concrete definition: a finitely generated
right B-module is Gorenstein-projective if it is a cycle in a
bi-infinite exact complex of finitely generated projectives which
remains exact after applying Hom_B(-,B).

Iterating the relative projective and injective approximations of
Section 3 gives, for each X, a bi-infinite F-exact complex with
terms in add G and with X as one of its cycles. Applying H gives
an exact complex of projective B-modules. The identification

```text
Hom_B(H(U),B) = Hom_A(U,G)                            (9)
```

and the second exactness condition of Section 2 show that its
dual complex is exact too. Thus H(X) is Gorenstein-projective.

Conversely, let V be a cycle in a totally acyclic projective
B-complex. Lift its two adjacent projectives and the differential
to a map d:G_1->G_0, using add G equivalent to proj B. If
X=ker_A d, left exactness gives

```text
H(X)=ker H(d)=V.                                     (10)
```

Hence H is essentially surjective onto GP(B), not just onto a
subcategory closed under summands. An F-exact sequence becomes
a short exact B-sequence. Conversely a short exact sequence
between H-images comes from A-linear maps by full faithfulness;
evaluation at the projective-generator summands of G makes it
an ordinary short exact A-sequence. Exactness after H makes it
F-exact. This proves the asserted equivalence of exact categories.

It follows in particular that GP(B) has only finitely many
indecomposable objects. Its underlying additive category is
equivalent to the abelian category mod A. Its inherited exact
structure is generally smaller than that abelian exact structure;
these two exact structures must not be identified.

The dimension bound needs no general Gorenstein realization
theorem. For an arbitrary finitely generated right B-module V,
take a projective presentation lifted from a map d:G_1->G_0.
It yields an exact sequence

```text
0 -> H(ker_A d) -> H(G_1) -> H(G_0) -> V -> 0.        (11)
```

The leftmost term is Gorenstein-projective. Its positive Ext
groups against B vanish, directly from its totally acyclic
complex. Dimension shifting in (11) therefore gives
Ext^i_B(V,B)=0 for i>2. Thus the right injective dimension
of B is at most two. Apply the same argument to the dual
Frobenius category: D G contains a projective generator in
mod A^op, and its endomorphism algebra is B^op. This gives
the bound on the other side.

For the dominant-dimension bound, take an ordinary injective
copresentation 0->G->I_0->I_1 of G over A. Applying H gives

```text
0 -> B -> H(I_0) -> H(I_1).                          (12)
```

Both displayed terms after B are projective because the A-injectives
belong to add G. They are also injective B-modules. For an
indecomposable A-injective D(Ae), the elementary adjunction

```text
Hom_A(G,D(Ae)) = D(Ge) = D Hom_A(eA,G)                (13)
```

expresses it as the dual of a projective left B-module, since
eA belongs to add G. The first two terms of the minimal
injective resolution of B are summands of those in (12), and
are consequently projective. This proves dominant dimension
at least two. Dualizing proves the same left-sided statement.

## 5. Why this does not automatically give a self-injective model

If B is self-injective, every finitely generated B-module is
Gorenstein-projective: ordinary projective resolutions and
injective coresolutions can be spliced, and injectivity of B
makes the dual complex exact. Section 4 then makes H an
equivalence from mod A onto all of mod B. An equivalence of
abelian categories preserves their ordinary exact sequences.
Therefore Hom_A(G,-) is exact, so G is projective over A.

Conversely, if G is projective, it is a projective generator
containing an injective cogenerator. Every indecomposable
A-injective is then projective. There are equally many
indecomposable injectives and projectives, so A is self-injective.
The algebra B is Morita equivalent to A and is self-injective.
This proves assertion 4's equivalence for arbitrary T.

If T is all periodic indecomposables and A is self-injective,
tau permutes the finite set of nonprojective indecomposables.
All of them are periodic. Hence G is exactly an additive
generator of proj A, proving the last assertion in Section 1.

For completeness, the dimension bounds are sharp whenever B
is not self-injective. If its right injective dimension were
at most one, its finite injective resolution would have only
the first two injectives, which are projective by (12).
Splitting from the terminal projective term would make B
injective. Similarly, if its dominant dimension exceeded two,
its injective resolution of length at most two would consist
entirely of projectives; splitting backwards gives the same
contradiction. Thus both dimensions are two. The left-sided
argument is identical.

In particular the explicit construction generally produces a
Gorenstein algebra of dimension two, rather than a self-injective
algebra. A reduction of a periodic component to the ordinary
stable module category of a representation-finite self-injective
algebra would require an additional theorem. This construction
does not justify the frequency or projective-count restrictions
from such a classification.

## 6. Application to the characteristic-two program

Apply the theorem first with T equal to the full periodic part,
and, when needed, with T consisting of one of its components.
The quotient is exactly the periodic deletion category used in
the [intrinsic-marking theorem](2026-09-07-150607-intrinsic-periodic-marking-in-characteristic-two.md),
including its retained deformation parameter. Thus each such
local category has the Frobenius and Gorenstein realization
described above, with the same ordinary almost split translation.

This is a necessary additional realization condition on the
[remaining abstract models](2026-09-07-173938-exact-deletion-brick-boundary-for-residual-models.md).
No converse has been established: a supplied abstract model need
not have a finite Frobenius model whose underlying category is
an abelian finite module category. Likewise the existence of an
algebraic triangulated enhancement alone would not verify this
more specific hypothesis.

For a fixed graded module category C that is already realized,
the [all-support theorem](2026-09-07-154130-binary-mesh-forms-and-split-prime-field-models.md)
makes every binary marking module-realizable. Applying the present
construction to each resulting algebra proves that every one of
those forms satisfies the relative realization condition. Thus
the condition cannot separate markings within such a fixed C;
its potential role is to restrict which abstract components and
attachments can occur in the first place.

No exceptional model has been eliminated here. The marking map
of the middle-switch family, full marking of S(P), and the full
normed basis of the given deformed A remain open.

## 7. Comparison source and dependency check

The relative construction is part of Auslander–Solberg theory.
A directly checkable comparison is Osamu Iyama, Martin Kalck,
Michael Wemyss and Dong Yang, *Frobenius categories, Gorenstein
algebras and rational surface singularities*, arXiv:1209.4215v3,
local source
`references/items/arxiv/1209.4215v3/source/arxiv-source.tex`.
Lines 608–648 state and prove the Frobenius construction from
AR duality; lines 1953–1963 apply it to module categories.
Their general Gorenstein argument is at lines 395–465.

The proof above spells out the finite-module specialization:
ordinary evaluation approximations replace the general exact-
category approximation lemmas, and ordinary kernels in (11)
give the bound two directly. The retained input is precisely
textbook AR duality (2), with elementary module, duality, and
exact-sequence arguments. No result about multiplicative bases,
standardness, marked forms, coverings, or a classification of
realizable stable mesh models supplies any step. The source
comparison establishes provenance, not a claim of novelty.

## Canonical implications

Periodic deletion now has an explicit finite relative Frobenius
realization and a finite GP model over an algebra of injective
dimension at most two and dominant dimension at least two.
The proof identifies the precise abelian realization property
that is still required beyond the exhausted deletion-brick test.
It also prevents treating this relative model as automatically
an ordinary self-injective module category. The active normed-
basis goal remains unresolved; there are no manuscript edits
or computation artifacts.
