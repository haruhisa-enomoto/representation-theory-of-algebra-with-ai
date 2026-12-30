# Centrally finite generics cannot be approximation limits

Date: 2026-09-12T04:55:50+09:00
Agent: /root
Status: proved/agent

Let k be uncountable and algebraically closed, A a finite-dimensional
k-algebra, and R⊆mod A a full additive summand-closed contravariantly
finite subcategory with at most countably many indecomposable
isomorphism classes. Modules are right A-modules. Write lim R for
filtered colimits of objects of R, and Add Q for summands of arbitrary
direct sums of a finite module Q.

**Theorem.** Let E be a local k-algebra with central k and residue
division ring D=E/rad E. Suppose D has finite left dimension over
a commutative subfield F containing k; in particular this holds when
D is finite-dimensional over its center. Let N be a left E, right A
bimodule of finite length as an E-module. If its underlying A-module
belongs to lim R, then it belongs to Add Q for some finite Q∈R.

**Corollary.** If G∈lim R is indecomposable and endofinite, and
End_A(G)/rad End_A(G) is finite-dimensional over its center, then
G is finite-dimensional and belongs to R. Consequently lim R
contains no generic with such a residue division ring.

No rigidity or covariant finiteness is assumed in these statements.
When R is also covariantly finite, Def R=lim R, so the same exclusion
holds in its definable closure. For an AUS-036 category C it applies
to both relative families, by Claims 35–37.

The theorem does not lift F to a subfield of E. This distinction
allows it to exclude the rigid generic with residue field k(x,y)
constructed in the
[preceding note](2026-09-12-043457-a-rigid-generic-without-a-commutative-field-realization.md),
where such a field lift need not exist.

## Approximation categories with division-ring coefficients

For a k-algebra T with central k, let R[T] denote the category of
left T, right A bimodules T⊗_k X with X∈R, using finite direct
sums and a skeleton. Maps are T-linear and A-linear. For a left T,
right A bimodule M, set

```
H_M^T(X) = Hom_(T-A)(T⊗_k X,M) ≅ Hom_A(X,M).             (1)
```

These are contravariant functors on R[T]. Defining the category by
bimodules fixes multiplication order when T is not commutative.
For higher Ext, exact induction likewise identifies
Extⁿ_(T-A)(T⊗_k X,M) with Extⁿ_A(X,M); this supplies the
R[T]-functor structure used below.
The Hom groups between its objects are obtained by tensoring the
finite k-dimensional Hom groups in R with T; endomorphism coefficients
act with the opposite multiplication under the usual composition
convention. A quotient T→T' therefore gives a quotient functor
R[T]→R[T'] that is surjective on Hom groups.

First consider T=D, and use the commutative subfield F in the
theorem; it need not be central in D. By
[Claim 35](2026-09-11-234508-countable-approximation-categories-and-geometric-limits.md#arbitrary-scalar-extension-of-countable-subcategories),
R_F=add{F⊗_k X:X∈R} is contravariantly finite in mod A_F.

The category R[D] is contravariantly finite among bimodules
of finite left D-dimension. Indeed such a bimodule M has finite
left F-dimension by hypothesis. Take a right R_F-approximation
Q_F→M after forgetting the D-action. Adjunction gives a map

```
D⊗_F Q_F → M.
```

Every map D⊗_F X_F→M is adjoint to an A_F-map X_F→M,
so factors through this map. Thus it is a right R[D]-approximation.
Taking an approximation of a kernel also gives weak kernels in
R[D]. Its category of finitely presented contravariant functors
is consequently abelian.

Summands cause no additional objects: for an indecomposable X∈R,
End_A(X)/rad End_A(X)=k. After D-extension the endomorphism ring
is local with residue D^op, and distinct indecomposables remain
distinct. Krull–Schmidt therefore identifies the summand completion
with finite sums of the objects already used.

For any bimodule M of finite D-dimension and any n≥0, the functor

```
X ↦ Extⁿ_A(X,M)                                         (2)
```

is finitely presented on R[D]. First restrict it to R[F]. Exact
induction adjunction identifies this restriction with
Extⁿ_(A_F)(F⊗_k−,M). The restricted Hom functor of a finite
A_F-module has a presentation using two right approximations.
A finite segment of a finite-dimensional injective A_F-resolution
of M therefore computes the restricted functor (2) inside the
abelian category mod R[F]. In particular that restriction is
finitely presented.

To pass back to R[D], observe that an R[D]-representable restricts
to Hom_(A_F)(−,D⊗_k Q)|R[F], which is finitely presented by
the finite left F-dimension of D⊗_k Q. Generators of (2) on
R[F] also generate it on R[D], giving an epimorphism from a
finite R[D]-representable sum. After restriction, its kernel is
finitely presented on R[F], since mod R[F] is abelian. A finite
set of generators for this kernel on R[F] also generates it on
R[D]. This supplies the required finite presentation on R[D].

The R[D]-functor structure on (2) comes from precomposition on
X and the commuting D-action on M. No centrality of F in D
or finite-dimensional injectives over D⊗_k A^op are needed.

## Finite filtrations of functors

We use the following elementary observation about an abelian category.
Suppose W is a full additive subcategory closed under kernels and
cokernels of maps between its objects. Let Filt W consist of finite
extensions of objects of W. Then Filt W is also closed under kernels,
images and cokernels of maps between its objects, as well as extensions.

Here is a proof that does not assume closure under arbitrary subobjects.
First let f:W→Y with W∈W and Y∈Filt W. Induct on a filtration
of Y, writing 0→Y'→Y→V→0 with V∈W. The map W→V has
kernel K, image I and cokernel C in W. The induced K→Y' is
handled by induction. Its kernel is ker f; its image extends to
im f with quotient I; and its cokernel extends to coker f with
quotient C. All three therefore belong to Filt W.

For general f:X→Y, induct on a filtration of X, writing
0→X'→X→W→0. Apply induction to f|X', then apply the case
just proved to W→Y/im(f|X'). The usual kernel and image
sequences and the equality of the final cokernels give the result.
This proves the observation.

Apply it in Mod R[E]. Let W be the finitely presented R[D]-functors,
inflated through E→D. This is a full subcategory closed under
kernels and cokernels, because mod R[D] is abelian and inflation
is fully faithful and exact. Hence Filt W has the closure properties
just proved.

Every object of W is finitely generated as an R[E]-functor:
a finite sum of R[D]-representables surjects onto it, and those
representables are quotients of the corresponding R[E]-representables.
Finite extensions preserve finite generation, so every object of
Filt W is finitely generated on R[E]. We do not assert that all
subfunctors of finitely presented functors are finitely presented,
or that mod R[E] is abelian.

## Use the endomorphism-coefficient filtration

Put J=rad E. Since N has finite E-length, J^l N=0 for some l.
Its radical filtration is stable under A, because the E and A
actions commute. Each layer

```
J^i N / J^(i+1) N
```

is a finite-dimensional left D, right A bimodule. By (2), all
its restricted Ext functors belong to W after inflation.

Inducting through the filtration and using the long exact Ext
sequences proves

```
Extⁿ_A(−,N)|R[E] ∈ Filt W             for every n≥0.     (3)
```

The connecting maps are R[E]-linear: multiplication by each
element of E is an A-endomorphism of the filtered sequence.
For each short exact sequence of adjacent filtration terms, the
middle Ext functor is an extension of a cokernel and a kernel
of maps between Ext functors of shorter filtered modules. The
closure properties of Filt W therefore justify (3).

In particular H_N^E is finitely generated. Choose a finite Q∈R
and an epimorphism of functors

```
R[E](−,E⊗_k Q) → H_N^E.
```

By Yoneda this is induced by a bimodule map u:E⊗_k Q→N.
Thus every A-map from an object X∈R to N factors through u.
As an A-module E⊗_k Q is a direct sum of copies of Q. Since
X is finite, its map to this sum factors through finitely many
copies. Consequently every map from R to N factors through
an object of add Q.

Now use N∈lim R. Every map from a finite A-module U to N
factors through an object of R, and hence through add Q. The
[filtered-colimit factorization criterion](2026-09-12-002624-relative-families-are-functorially-finite.md#the-filtered-colimit-closure-is-definable)
therefore gives N∈lim add Q.

Finally lim add Q=Add Q. Indeed Hom_A(Q,−) sends a filtered
colimit of objects of add Q to a flat module over End_A(Q).
That ring is finite-dimensional and hence perfect, so the flat
module is projective. Evaluation, first on add Q and then on
its filtered colimits, recovers N as a summand of a sum of Q's.
This proves the theorem. ∎

## Generic exclusion and the preceding example

For an indecomposable endofinite G, E=End_A(G) is local and G
has finite length as an E-module. Apply the theorem with its
natural left E-action. If the residue division ring is finite over
its center, G∈Add Q for finite Q∈R. Projective modules over
End_A(Q) decompose into finitely generated indecomposable
projectives, so indecomposability makes G a finite summand of
Q. Since R is summand-closed, G∈R. This proves the corollary.

The local-endomorphism fact was checked in Crawley-Boevey,
*Tame algebras and generic modules*, Proc. London Math. Soc.
(3) 63 (1991), printed page 243, theorem after Lemma 1.1;
see the [source record](2026-09-12-043457-a-rigid-generic-without-a-commutative-field-realization.md#a-sufficient-residue-division-ring-condition).
The argument above is an agent proof, with no claim of an
independent or owner check.

Over an uncountable algebraically closed field of characteristic
zero, Claim 44's generic has residue division ring k(x,y).
The corollary therefore excludes it from lim R for every countable
contravariantly finite R. In particular it cannot lie in Def R
for any functorially finite rigid R, since rigidity supplies
countability and covariant finiteness gives Def R=lim R.
Apply the right-module argument to the opposite algebra for
the left-module construction in that claim.

The earlier example remains a valid obstruction to lifting a
commuting field from the residue ring. The present proof uses
finite filtrations instead of such a lift and resolves its previously
open closure-membership question in this field scope.

## Canonical implications

Claim 36 now excludes every generic with residue division ring
finite over its center, replacing the narrower sufficient condition
of finite dimension over an embedded k(t). Claim 44 records the
resulting exclusion of its generic from the relevant closures.
The geometric theorem's stronger conclusion N≅K⊗Q as an
A_K-module remains separately useful; the present theorem asserts
Add Q membership of the underlying A-module.

For a hypothetical infinite relative family over these fields,
generic existence in its definable closure remains unproved.
If such a generic exists, its residue division ring must be
infinite-dimensional over its center. The present proof does
not transport approximations to arbitrary division-ring coefficients:
the restriction-to-F step uses finite left F-dimension of D. Removing that step,
or proving finiteness without a generic, remains necessary for
a general resolution. AUS-036 and the full goal remain open.
No numerical computation or `data/` output was produced.
