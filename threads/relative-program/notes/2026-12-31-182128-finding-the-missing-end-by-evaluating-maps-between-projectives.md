# Finding the missing end by evaluating maps between projectives

Date: 2026-12-31T18:21:28+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let A be any finite-dimensional basic algebra over an algebraically
closed field k. Fix a sincere finite right module W and put
V_W={}^⊥W, using Hom. Call a finite left module admissible if
W ⊗ d is injective for its minimal projective presentation d.

**Theorem.** If V_W is not functorially finite, then for any q
there exist q distinct admissible indecomposables for which every
surjection from any mixed finite sum to an admissible module splits.
Their lengths can be bounded independently of q.

The proof has three ingredients.

* The [trace of a cokernel](2026-12-31-181816-the-torsion-pair-obtained-by-taking-traces-of-cokernels.md)
  describes the best ranks obtainable by evaluating maps between
  two prescribed projectives.
* Below we choose the projectives and the finite modules on
  which to evaluate. The obstruction to choosing one map that
  works on all modules is visible on a pencil of short exact
  sequences. This is the longest part.
* [Moving all blocks together](2026-12-31-181035-moving-several-blocks-together-and-splitting-all-their-quotients.md)
  gives splitting in arbitrary multiplicity.

The first and third parts use the same two changes of basis
and two scalar variables. No generic matrix or external stability
result is used. In the second part we use convexity of the possible
projective multiplicities and sizes on tilted hearts. The torsion
pairs obtained from optimal maps coincide with those in numerical
stability, but the proof needs no criterion for their membership
by testing dimensions on all submodules.

## 1. Rank requests

Use the notation and conclusions of the trace argument. For an
index a=[Q]−[P] in the split projective lattice the requests
concern maps f:Pᵐ → Qᵐ and their evaluations

    f(X) : Hom(Qᵐ,X) → Hom(Pᵐ,X).

Write Fₐ, Tₐ, Jₐ for the modules X on which injection, surjection,
respectively bijection can be attained for some f. A finite list
of attainable requests can be met simultaneously. We have

    Uₐ = {}^⊥Fₐ = ⋂_f Filt Fac(coker f),       Tₐ = Uₐ ∗ Jₐ.

Here Filt means extension closure, Fac allows quotients of sums,
and ∗ puts the subobject first. The pair Uₐ,Fₐ is a torsion pair,
Tₐ is a torsion class and Jₐ is wide. The function

    a(X) = dim Hom(Q,X) − dim Hom(P,X)

is strictly positive on nonzero Uₐ, nonpositive on Fₐ and
nonnegative on Tₐ. In either Fₐ or Tₐ value zero gives Jₐ.
We identify indices with additive functions on ordinary classes
by the projective covers.

Work with rational indices by clearing denominators. Rank requests
on a finite list define closed rational polyhedral cones, and we
use their real points for compactness. Unless explicitly stated
we need the categories only at rational indices. The interior
of the cone for surjection on X means X belongs to Uₐ, and for
injection means X belongs to Tₐ^⊥. Write D(X) for the cone for
bijectivity on X.

## 2. Choosing the first modules to invert

We need a sincere S ⊆ W such that

* D(S) is contained in the cone for injection on W,
* the distinct summands Sᵢ of S are simple in Jₐ in the
  relative interior of D(S).

Start with the request for injection on W. Keep two lists of
submodules of W, one for bijection and one for injection. At
a relative interior point require the first list to consist
of distinct simple objects of Jₐ, and the second list to have
its injection requests in the ordinary interior. Initially take
a=−[A]. Replace the second list by submodules of its members
giving the same cone, minimizing the numbers in each length
from largest down. Discard zeroes.

If B remains on that list, there is a rational point at which
all requests except its own hold and injection on every proper
submodule of B is attainable, but injection on B is not. Indeed
otherwise we could replace B by proper submodules. Finitely many
would suffice by the bounded-length assertion in §3 of the trace
argument. On the segment to this point stop where B last permits
injection. The other injection requests, including those on
the proper submodules of B, are still in the ordinary interior.
Thus B lies in Fₐ but outside Tₐ^⊥ there, while all its proper
submodules are in Tₐ^⊥. Its nonzero Tₐ-part must be B itself.
Hence B is simple in Jₐ. The previous simple objects stay simple
along the open segment, by the face assertion (5) of the trace
argument. None is isomorphic to B since B was initially in Tₐ^⊥.

Move B to the first list. The dimension drops since its class
has now been killed, and by that same face assertion our point
is in the relative interior of the new cone. At termination
take S to be the sum of the first list. It is sincere because
D(S) is contained in a pointed cone and an absent vertex would
give a line. The sum embeds in W. Indeed the image of the sum
in W belongs to Tₐ as a quotient and to Fₐ as a submodule, so
is in Jₐ. Distinct simple subobjects there have direct sum.

## 3. Sizes on hearts

Use the [bicompactness criterion](../../asai-bicompact/notes/2026-12-14-121509-images-finite-length-and-asai-for-artin-algebras.md).
A torsion class U is functorially finite precisely when generated
under quotients of sums by one module, equivalently U^⊥ is
cogenerated under subobjects of sums by one module. Equivalently
the tilted heart H(U)=U^⊥[1] ∗ U has finite length. In that case
it is a finite module category. We recall the [finite tilt arguments](2026-12-31-180027-when-one-map-between-projectives-suffices-for-infinitely-many-modules.md#2-the-heart-of-a-pair-of-projectives)
we need. Classes in the tilted heart are read in the ordinary
lattice by alternating cohomology.

For a finite sum B of pairwise Hom-orthogonal bricks put
V_B={}^⊥B and T_B=Filt Fac B. The Bᵢ[1] are simple in H(V_B).
Indeed a nonzero quotient is Y[1] from a map Bᵢ → Y with
ordinary cokernel in V_B. Some nonzero map Y → B exists and
cannot kill the image. This splits Bᵢ → Y, with complement in
both halves of the torsion pair. Dually Bᵢ is simple in H(T_B).

If V_B is functorially finite, give Bᵢ[1] size zero in H(V_B)
and all other simples size one. The resulting index v vanishes
on B and is uniformly positive on V_B, meaning at least a
positive constant times ordinary length. Indeed a module in
this heart admits no shifted subobject. Thus the size is
strictly positive on nonzero V_B. Uniformity follows by a
finite generator, since quotients of sums have filtrations
by quotients of one generator. In fact

    Uᵥ=V_B,        Jᵥ=Filt B.

To see this, two torsion classes are ordered by inclusion if
the smaller intersects the torsion-free half of the other only
in zero. Use positivity on each of Uᵥ and V_B, and nonpositivity
on each opposite half. Now Jᵥ[1] is precisely the zero-size
Serre subcategory. In particular v belongs to D(B).
For B=S of §2 this would give V_S ⊆ V_W by injection on W.
Since S ⊆ W the reverse inclusion holds. Thus V_S is not
functorially finite.

Dually when T_B is functorially finite, giving size zero to Bᵢ
and one to the other simples of H(T_B) yields an index p with

    Tₚ=T_B,       Jₚ=Filt B,       Uₚ=T_B ∩ V_B.

Here Uₚ is functorially finite as well. Tilt H(T_B) at its
torsion-free Serre class Filt B, cogenerated by one object
since this is a finite module category. The new heart is
H(Uₚ), by its two degrees. Indeed the torsion part before
tilting is T_B^⊥[1] ∗ (T_B ∩ V_B). This also shows Jₚ[1] is
Serre in a finite module category, so Jₚ is a finite module
category whose simple classes are independent.

## 4. When many requests can be met

We prove the following by induction on dim D(S), using just
the sincerity and simplicity conditions on S from §2. If V_S
or T_S fails functorial finiteness there is a rational a in D(S)
and a two-dimensional space of extensions

    0 → U → Y → V → 0,         a(V)>0,                           (6)

whose nonzero members have Y in Jₐ with [Y]=b[S] for some
fixed positive integer b. Brackets denote ordinary composition
classes on modules.

Suppose there is no such pencil. It suffices to prove V_S is
functorially finite. Indeed ordinary duality together with
projective duality exchanges injection with surjection and
negates the index, preserving the assertion on pencils.
In dimension zero the Sᵢ are ordinary simples, and we are done.

Cut the pointed cone D(S) by a rational affine hyperplane to
get a compact section P meeting each nonzero ray once. Seek
as many modules X in V_S as possible on which to prescribe
surjection while keeping bijection on S. Precisely, call a
collection M of such X feasible if its closed rank requests
have a common point on P. By compactness this is equivalent
to feasibility on each finite list, where rational points
suffice. Every feasible collection extends to a maximal one
by unions of chains. A maximal M is quotient-closed and
contains every proper quotient of each Sᵢ, by evaluation and
the orthogonality of the bricks.

**Observation.** If some index v vanishes on Sᵢ and is
uniformly positive on a maximal M, then V_S is functorially
finite. We may assume v integral, by the uniform margin and
rational approximation. The quotient closure gives M ⊆ Uᵥ
by taking Uᵥ-free quotients. Each Sᵢ lies in Jᵥ since its
Uᵥ-free quotient cannot be proper and nonzero, and its value
is zero. Moreover it is simple there since every proper
quotient belongs to Uᵥ. Thus

    M ⊆ Uᵥ ⊆ V_S ∩ Tᵥ ⊆ M

by maximality. Here v is nonzero since some Sᵢ has a proper
nonzero quotient by sincerity and positive dimension. Subtract
a small multiple of ordinary length from v. After scaling this
is a strictly positive integral size on H(Uᵥ), giving finite
length.

If Uᵥ is smaller than V_S, take a nonzero Uᵥ-free quotient of
a member of V_S outside Uᵥ. Its shift has a simple quotient
C[1] in H(Uᵥ) distinct from the Sᵢ[1]. Those are simple since
Jᵥ[1] is Serre by size v. Hence C is in V_S, and every proper
quotient of C lies in Uᵥ since a nonzero Uᵥ-free quotient
would give a quotient of C[1] after shifting. Give size zero
to C[1] and the Sᵢ[1] and one to all remaining simple types.
A remaining type exists since Uᵥ is nonzero and closed under
heart subobjects. The resulting index w gives Uᵥ ⊆ T_w by
nonnegativity on Uᵥ and strict negativity on nonzero T_w^⊥.
Also Fᵥ ⊆ F_w by nonpositivity on Fᵥ. The modules Sᵢ and C
thus belong to J_w, contradicting maximality of M.

## 5. Excluding the boundary by applying the perpendicular twice

Suppose V_S is not functorially finite. For any proper nonzero
face G of D(S) take B to be the distinct simple factors of S
in Jₓ at a relative interior index x of G. By (5) of the
trace argument, D(B)=G. Induction gives functorial finiteness
of V_B and T_B. Indeed any pencil there would give (6) by
adjoining the same sum of Bᵢ to the kernel and middle terms
to obtain a multiple of [S]. Use the resulting p of §3 with
Tₚ=T_B and Jₚ=Filt B.

We can also apply induction to S inside Jₚ. S is sincere there.
The internal cone has dimension dim D(S)−dim G by (5) of the
trace argument. Indeed the internal and external spans are cut
out by vanishing on Sᵢ and the restriction is surjective with
kernel span G. For clarity, the restriction of an interior
index of D(S) does make Sᵢ simple internally. Here is a direct
argument. In Jₚ take the torsion decomposition of Sᵢ at that
restriction. If its torsion part is nonzero, its value is
strictly positive, impossible since it embeds in Sᵢ, on
which the external map gives injection. Hence Sᵢ is in the
internal wide category by its zero value. A subobject there
has value zero and hence belongs to the external wide category
too, proving simplicity.

An internal pencil lifts by the last assertion of the trace
argument, with an index p+εu where u extends the internal
index. The middle terms have bounded length and the quotient
in (6) belongs to Jₚ, so keeps its positive sign. Extensions
embed by fullness and extension closure. Thus the internal
left perpendicular to S is functorially finite by induction.

Consequently **the left perpendicular to S[1] in H(Uₚ) is
functorially finite** as well. Its torsion-free half is the
extension closure of subobjects of sums of S[1], so is the same
as inside the Serre subcategory Jₚ[1]. A single cogenerator works
in both categories. Apply §3 to S[1] in H(Uₚ). Reading the
negative of the resulting size on the original lattice gives
an index w vanishing on Sᵢ and uniformly positive on V_S ∩ Fₚ.
Indeed for X there, X[1] belongs to that left perpendicular,
and its length in the finite heart bounds ordinary length
up to a constant by the finitely many simple classes.

Remove from P the ordinary open region for surjection on a
generator of Uₚ under quotients of sums. This is the interior
of its rank cone intersected with P. It contains the relative
interior of the section of G. Indeed for each rational x there,
Uₚ ⊆ Uₓ. Otherwise a member of Uₚ has a nonzero Uₓ-free quotient
in Jₓ since T_B ⊆ Tₓ. Take a simple quotient in Jₓ. It receives
a nonzero map from some Bᵢ since it lies in T_B. Thus it is a
Bᵢ, impossible since Uₚ ⊆ V_B. The interior assertion follows
by (4) of the trace argument and by rational polyhedrality.

No supporting point z of a maximal M is removed. If it were,
z would be uniformly positive on Uₚ since one can subtract a
small multiple of length and still attain surjection on the
generator. For X in M take its Uₚ-part and its quotient in Fₚ.
This quotient is still in M so z is nonnegative on it and w
is uniformly positive there. Thus z+εw would meet the uniform
bound of §4 on all of M for small enough ε>0, a contradiction.

## 6. A direction determined by its requests

The remainder E of P is a nonempty finite union of rational
polytopes in its relative interior. Choose a vertex x of the
convex hull of E. Let a represent x and put M₀=V_S ∩ Tₐ.
Extend this feasible collection to a maximal M and take any
support z of M, necessarily in E.

Then x+ε(x−z) is still in E for all sufficiently small ε>0.
Indeed for each removed region, if x is outside its closed
rank cone this persists. Otherwise the corresponding generator
of Uₚ belongs to M₀ since Uₚ ⊆ V_B ⊆ V_S. Thus z also lies
in that closed rank cone. Extrapolating at its boundary point
x cannot enter the interior, by convexity. Since x is interior
to P this proves the assertion. Extremality forces z=x. Thus
M₀ is maximal and its support is a single point.

For any rational index a put H=H(Uₐ). It has nonnegative
size a, with kernel Jₐ[1]. Its quotient L by this Serre
subcategory has finite length on every object. We use three
elementary facts about these hearts.

1. Every class in Tₐ is a sum of classes from Jₐ and from
   a fixed finite list in Uₐ.
2. If the classes in Jₐ span the hyperplane a=0 for primitive
   a, L has one simple object with multiplicity function a.
   If H is not length and a has both signs this yields (6)
   with a(V)=1, initially without a condition on [Y].
3. Conversely any pencil with Y in Jₐ and a(V)>0 forces H
   not to be length.

Here are the [proofs by composition series in the quotient](2026-12-31-180027-when-one-map-between-projectives-suffices-for-infinitely-many-modules.md#2-the-heart-of-a-pair-of-projectives).
They use just the two torsion pairs and the size on the heart.
In the second assertion, the endomorphism ring of the simple
is infinite-dimensional. Otherwise maps into the Uₐ-part of
an injective cogenerator would bound ordinary length on Uₐ
by a constant times a, making H length by subtraction as in
§4. Two independent maps between representatives of that
simple give the two extension classes of the pencil.

Return to our chosen x. We claim that [S] is interior to the
cone of classes of Jₐ in the hyperplane a=0. Indeed let c be
any linear function nonnegative on Jₐ with c(S)=0. Then c
vanishes on each Sᵢ. Hence a+εc stays in D(S) by simplicity
and (5) of the trace argument. By fact 1 it is nonnegative on
all Tₐ for small ε>0. It therefore still permits surjection
on Tₐ. For rational indices this follows by taking quotients
in the opposite half of that torsion pair. For real indices
use (3) of the trace argument. For a fixed module and a nearby
rational index one can pass to a subsequence with a fixed
class of the quotient in (3). It is a quotient of a member
of Tₐ and thus still belongs to Tₐ.

By uniqueness of support, c is proportional to a, proving
interiority by separation. In particular any finite list in
Jₐ can be included as summands of a member of Jₐ of class
b[S] for some b>0. Subtract a small multiple of the sum of
the given classes and clear denominators in a finite rational
expression for the remainder.

Now H cannot have finite length. Otherwise the simple classes
of Jₐ are independent, being classes of shifted simples in H.
Interiority forces every one of them to occur in S, so they
are precisely the Sᵢ. Then M₀=Uₐ by the torsion decomposition
and a is uniformly positive on Uₐ by a finite generator. This
contradicts §4. Since a kills sincere S it has both signs.
Use fact 2 with a primitive, and include the needed complement
in the kernel and all middles to obtain (6) with [Y]=b[S].
This contradiction finishes the induction.

## 7. From the pencil to the modules

In (6) as obtained by induction, the direction may have come
from a smaller category. Choose a primitive extreme ray a of
the common cone for bijection on S and all Y, with a(V)>0.
This cone is rational polyhedral since lengths are bounded.

Again [S] is interior to the cone of classes of Jₐ in a=0.
A function nonnegative on Jₐ killing S kills each Y by the
class identity, hence every simple factor of S and the Y in Jₐ.
By (5) of the trace argument those equations cut out the line
of a, since the common face is a ray. To see finiteness here,
only finitely many cones occur, so one can keep representatives
for those cones when intersecting their faces. By facts 2 and 3
of §6 we now have a pencil with a(V)=1.

Use U from this last pencil. Finitely many members of Jₐ and U
generate the regular module A under shifts, cones and summands.
Indeed U[1] represents the unique simple of L. Any two lifts of
this simple agree up to maps with kernel and cokernel in Jₐ[1]
by the description of maps in a Serre quotient. Lift composition
series in L and then use boundedness of the heart. The construction
of the one object A uses only a finite list.

Take H₀ in Jₐ of class b[S] containing the list, members spanning
the hyperplane, and a fixed middle term. For presentations d
inverted on tensoring with H₀, the functor U ⊗ − detects
isomorphisms. Indeed lift a map to presentations and tensor the
cone. Acyclicity holds on H₀ and, if the map on U ⊗ − is an
isomorphism, on U since U embeds in the fixed middle term.
It follows on A by the generation just proved. This works with
infinite projective sums and after scalar extension.

Take the disjoint projective terms for a and projective duals
d=f*. For all sufficiently large r invertible in k there are
maps on r copies giving injection on W and bijection on H₀.
The dimension of U ⊗ coker d is r by a(U)=−1 and the injection
on U. Now apply the [block theorem and its application](2026-12-31-181035-moving-several-blocks-together-and-splitting-all-their-quotients.md#application-without-a-natural-operator).
For completeness the uniformity needed for distinguishing the
blocks follows directly from the trace proof. At one sufficiently
large size r invertible in k, take a passing block. Its failure
set on the pencil is finite by the nonzero homogeneous determinant
of the connecting map. For each root take a block of some size
invertible in k passing also the test at that root. Use a common
multiple of all the sizes still invertible in k. Repetition retains
every test passed by an individual block, so at that one size
each separate test on the pencil can be passed. Hence any finite
list can be passed by nonvanishing of minors.

Finally a quotient M satisfying the W test has H₀ ⊗ M=0.
Thus H₀ gives surjection on its minimal presentation, and Sᵇ
gives injection since S ⊆ W. Equality of the two composition
vectors forces bijection on H₀. This is exactly the class of
targets allowed in the block theorem.

## Returning to extriangulated categories

Take a finite deflation-closed family T in an essentially small
idempotent complete Hom-finite k-linear extriangulated category
with bilinear extensions and enough projectives. Let Q(0),S(0)
be the deflation and inflation closures of zero. Use the finite
algebra of T/[Q(0)] and the test W=D Hom(p,−)|T for a projective
p deflating onto a generator of T. If the biclosed hull lacks
enough projectives, the [defect criterion](2026-12-29-093306-recovering-ar-serre-duality-inside-a-hull-from-deflations.md#1-defects-and-projectives)
and [removal of Q(0)](2026-12-29-081457-both-approximations-to-a-hull-from-one-module-category.md#two-elementary-changes-of-algebra)
give a sincere W with V_W not functorially finite. By [taking
first terms of presentations](2026-12-29-090404-inflation-sources-as-ordinary-module-quotients.md)
we get arbitrarily long lists of distinct indecomposables
outside S(0) whose every subset together with S(0) is
inflation-closed.

## Canonical implications

This proves the missing-end implication over algebraically closed
fields without a heredity assumption. It replaces the numerical
membership tests in the [simultaneous inversion proof](2026-12-31-180027-when-one-map-between-projectives-suffices-for-infinitely-many-modules.md)
by the trace construction. The remaining geometric argument is
about optimal ranks as the multiplicities of projectives vary.
