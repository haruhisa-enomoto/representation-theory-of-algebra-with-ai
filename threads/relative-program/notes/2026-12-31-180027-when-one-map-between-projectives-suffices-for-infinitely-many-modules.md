# When one map between projectives suffices for infinitely many modules

Date: 2026-12-31T18:00:27+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let A be any finite-dimensional basic algebra over an algebraically
closed field k. Work with finite right modules. For a map f:P → Q
between finite projectives, write

    f(M) : Hom(Q,M) → Hom(P,M).

Say M inverts f if this linear map is invertible. For example on a
quiver a single path gives a map between projectives, and we ask
that the path act invertibly on M.

Fix a sincere module S. For each f inverted by S, take a maximal
chain of submodules of S inverting f and write B(f) for the set
of isomorphism types of its successive factors. We use the same
letter for their direct sum, without repetitions. The set is
well-defined. The modules inverting f form a wide subcategory
by the snake lemma, and we are taking a composition series there.
Only finitely many different lists B(f) occur, as shown in §1.

**Theorem.** The following are equivalent. Here [Y] denotes the
ordinary composition vector, Filt means extension closure and
Sub and Fac allow finite sums.

1. For every such f, Filt Sub B(f) is functorially finite.
2. For every such f, Filt Fac B(f) is functorially finite.
3. If Y inverts f and [Y]=b[S] for a positive integer b, its
   composition factors among modules inverting f are precisely
   those of Sᵇ with their multiplicities.
4. If two parallel maps between projectives are inverted by S,
   exactly the same modules of class b[S] invert them, for
   every b>0.
5. Fix b>0. For any collection of modules of class b[S], if
   every finite subcollection together with S inverts some
   nonisomorphism between projectives, the whole collection
   together with S inverts one. This holds for every b.

Failure already gives a collection in (5) consisting of **one
fixed module and the middle terms of a pencil of extensions**,
with one common composition vector. One can even fix the
projective terms up to taking powers for all the finite
subcollections. In particular if S itself is simple among the
modules inverting some f, failure of functorial finiteness
of its left Hom-perpendicular is enough.

For the [one-sided hull](2026-12-31-121313-how-one-simple-object-supplies-the-closed-families-in-a-one-sided-hull.md)
we need a general sincere W. We show in §7 how to choose S inside W
and use the pencil to obtain the tensor tests for arbitrary A.
The guiding observation in the proof is that surjectivity of
f(M) is the vanishing of M ⊗ coker(f*), for projective duality *.
As a condition on the cokernel this passes to all quotients.

The proof uses ordinary projective maps, torsion pairs and HRS
tilts. Its geometry concerns the possible multiplicities of the
two projectives for finitely many prescribed ranks. We include the
rank calculation. In particular we retain the dimension inequalities
on submodules, equivalent for a fixed index to the usual numerical
semistability inequalities. We do not need results about stability
conditions, moduli, silting fans or generic matrices. The argument
develops the earlier [boundary argument](2026-12-31-121313-a-hom-perpendicular-in-the-tilted-heart-controls-the-boundary.md)
and [result on composition factors](2026-12-29-121443-the-stable-factors-of-all-multiples-of-one-composition-vector.md)
using finite simultaneous requests for maps.

## 1. What can be required of one map?

The index of f is a=[Q]−[P] in the split projective group. Write

    a(M) = dim Hom(Q,M) − dim Hom(P,M).

It depends only on [M]. These pairings identify the projective
group with the integral dual of the composition group. When an
index is specified we take the pair P,Q with no common summand.
An assertion that a list of conditions is attainable at a allows
a map between m copies of this pair for some positive integer m.
In fact all sufficiently large m then work.

For a finite list of modules we can prescribe injectivity on some,
surjectivity on others and bijectivity by requiring both. The
necessary and sufficient conditions for attainability are

    injectivity on M     a(L) ≤ 0 for all submodules L of M,
    surjectivity on M    a(N) ≥ 0 for all quotients N of M.         (1)

Necessity holds even with common projective summands, by
projectivity. For sufficiency use the elementary
[maximum-rank lemma](2026-12-31-123619-a-perpendicular-category-in-which-admissible-submodules-split.md#1-a-rank-argument-over-the-ground-field)
for a linear space of maps. For injectivity apply it to the space
of all f(M). On a subspace of Hom(Q,M) with sum of images L
their values span Hom(P,L) by projectivity, so the required
inequality holds. Surjectivity follows by vector space and
projective duality. Combine finitely many requirements at the
same m by moving along lines between choices, using nonvanishing
of finitely many minors.

Thus finitely many requests give a closed rational polyhedral cone
of possible indices, meaning (1) in real coordinates. Its rational
points up to scaling are exactly the attainable indices. Write
D(S) for the cone for inverting S. It is pointed by taking a
composition series of S and using sincerity. A map of index zero
inverted by S is an isomorphism. Indeed its terms are isomorphic,
and the nilpotent part in a Fitting decomposition must vanish
by sincerity.

For an integral index a let Fₐ, Tₐ and Jₐ be the classes of modules
on which injectivity, surjectivity and bijectivity respectively
are attainable. By simultaneous attainment and the snake lemma,
Fₐ is torsion-free, Tₐ is a torsion class and Jₐ is wide. For
instance an image between modules in Jₐ belongs to Fₐ as a
submodule and Tₐ as a quotient, then kernels and cokernels follow.
Here and below all perpendiculars use Hom. Write

    Uₐ = {}^⊥Fₐ.       Then Tₐ = Uₐ ∗ Jₐ,                           (2)

where the first term in ∗ is the subobject. Indeed Uₐ consists
of the modules with a(N)>0 for every nonzero quotient N. If this
fails take a nonzero quotient minimizing a(N), with a(N)≤0.
All its submodules have nonpositive pairing, so it lies in Fₐ.
The converse follows by taking images. Now use the torsion
decomposition and quotient closure of Tₐ.

For S inverting f of index a, a submodule L inverts f exactly
when a(L)=0, since f(L) is injective. Equivalently L belongs to
Jₐ. Thus the chains defining B(f) are precisely the composition
series of S in Jₐ. The same statements apply to every Y inverting
f. Which submodules of S occur depends only on the face G of
D(S) containing a in its relative interior. Denote the list by
B_G. We have

    D(B_G)=G.                                                       (3)

Indeed inverting the factors makes every submodule in the chains
invert the same map. Conversely each such submodule remains
invertible at all indices in G, so the successive quotients do too.
It suffices here and below to check equalities of rational
polyhedral cones at rational points. In particular the B_G form
a semibrick, meaning pairwise Hom-orthogonal bricks, and their
classes span the annihilator of G, by taking differences of
successive equalities a(L)=0. This also proves finiteness of
the possible lists.

## 2. The heart of a pair of projectives

We use the [bicompactness theorem](../../asai-bicompact/notes/2026-12-14-121509-images-finite-length-and-asai-for-artin-algebras.md).
For a torsion class U, functorial finiteness on either side of
the torsion pair is equivalent to finite length of the HRS heart

    H(U)=U^⊥[1] ∗ U.

It is also equivalent to the existence of one generator of U
under quotients of sums, or one cogenerator of U^⊥ under subobjects
of sums. A length heart here is a finite module category. For
convenience, its simple classes form an integral basis by alternating
cohomology. Its objects have bounded Loewy length, being extensions
of subobjects of sums of the U-part of an injective cogenerator by
quotients of sums of the shifted U-free part of a projective
generator. Starting with the sum of its simples, take universal
extensions by simples up to that bound. This gives a generator
under sums and quotients, hence enough projectives by the
[finite generator argument](../../asai-bicompact/notes/2026-12-14-121509-images-finite-length-and-asai-for-artin-algebras.md#2-finite-subquotients-and-the-change-of-heart).

Take H=H(Uₐ). The index a gives a nonnegative additive size on
H by alternating cohomology. By (1)–(2) its kernel is Jₐ[1],
a Serre subcategory. Consequently

    L = H / Jₐ[1]

is length with finitely many simples. Its class group is the
ordinary composition group modulo the classes of Jₐ.

Here are two useful consequences.

**A finite list suffices for the part of positive size.** Every
class of a member of Tₐ is a sum of classes of members of Jₐ
and members of one fixed finite list in Uₐ. Indeed H is noetherian.
In an ascending chain of subobjects the successive quotients
eventually have size zero. Then the negative ordinary cohomologies
increase inside a fixed module, and the positive parts in degree
zero decrease by surjections. The chain stops.

Take the Uₐ-part D of an injective cogenerator I. Every member of
Uₐ embeds in a sum of copies of D in H by the ordinary embedding
and quotient closure. Filter D by lifting a composition series
in L, taking the largest lift of each subobject, possible by
noetherianity and closure under sums. The lift of zero is zero
since D has no nonzero shifted subobject. Each factor C has simple
image and no nonzero subobject of size zero, so belongs to Uₐ.
Intersect the repeated filtration with the given subobject. Each
nonzero factor then has class [C]+[J] for J in Jₐ since the
quotient in C belongs to Jₐ[1]. This proves the assertion by (2).

**The source of a pencil.** Suppose a is primitive with both
positive and negative coordinates and Jₐ spans its kernel in
real composition space. Then L has one simple s with multiplicity
function a, by the class group and primitivity. If H is not
length, End(s) is infinite-dimensional. Otherwise for X in Uₐ

    Hom(X,I) = Hom(X,D) ↪ Hom_L(X,D)

would have dimension bounded by a constant times a(X), by
composition series. Subtracting a sufficiently small multiple
of ordinary length from a would then give a strictly positive
integral size on H after rescaling, forcing finite length.

Represent s by V in Uₐ and by U[1] in Fₐ[1]. Lift a simple
subobject from the image of an ordinary simple of positive
coordinate and a simple quotient from the image of a shifted
ordinary simple of negative coordinate. The classes Uₐ and
Fₐ[1] are closed under heart subobjects and quotients respectively.
Represent two independent isomorphisms between these representatives
on a common subobject of V and a common quotient of U[1], unchanged
in L, using the description of maps in a Serre quotient. Relabel
the representatives. Every nonzero combination is an isomorphism
in L. Its kernel in H is zero by the absence of shifted subobjects
of V. Its cokernel is in Jₐ[1]. Taking ordinary cohomology gives
a two-dimensional space of extensions

    0 → U → Y_λ → V → 0,        Y_λ ∈ Jₐ,       a(V)=1,             (4)

where λ ranges over the projective line. Linearity is the usual
identification of extension classes with maps V → U[1].

Conversely for any integral a, a pencil with Y_λ in Jₐ and a(V)>0
precludes finite length of H. One way to see this uses a finite
length heart. In such a heart the quotient L is Hom-finite.
We have V in Tₐ and U in Fₐ. Pull (4) back along the Uₐ-part
of V. The middle remains in Jₐ by (2) and wideness. The maps
from that part to U[1] become isomorphisms in L, between nonzero
objects, for every nonzero combination. This is impossible over
k since in a finite-dimensional algebra some scalar translate
of any given element is a nonunit.

## 3. How to force a pencil

We prove the following assertion by induction. Let S be a sincere
sum of a semibrick whose summands are simple in Jₐ for some
a in the relative interior of D(S). Put V_S={}^⊥S and
T_S=Filt Fac S. If either V_S or T_S fails functorial finiteness,
there are an index a in D(S) and a pencil as in (4) with a(V)>0
and

    [Y_λ]=b[S]      for all λ                                       (5)

for some b>0. Here we do not yet require a(V)=1.

We recall two elementary observations on finite tilts.

* For any semibrick B the Bᵢ[1] are simple in H(V_B). A nonzero
  quotient has form Y[1] coming from a map Bᵢ → Y with ordinary
  cokernel in V_B. A nonzero map Y → B exists and cannot kill
  the image. Hence Bᵢ → Y splits and its complement vanishes
  since it is in both halves of the torsion pair. Dually the
  Bᵢ are simple in H(T_B).
* If T_B is functorially finite, the class A_B=T_B ∩ V_B is
  functorially finite too. In the finite module heart H(T_B),
  tilt at the torsion-free Serre class Filt B. It is cogenerated
  under subobjects of sums by one object, being the category
  supported on a subset of simple types. The new heart is
  H(A_B). Indeed its torsion part before the tilt is
  T_B^⊥[1] ∗ A_B, by the two degrees. The new heart is
  intermediate between the original module heart and its shift,
  with ordinary degree-zero modules exactly A_B.

Induct on d=dim D(S). If d=0 the Sᵢ are ordinary simples, since
every module inverts an identity, and there is nothing to prove.
Assume now that there is no such pencil. We prove that V_S is
functorially finite. This suffices by duality. Passing to opposite
modules and applying projective duality to the map exchanges
injectivity and surjectivity, reverses the sign of the index
under the identification of composition groups, and exchanges
the two ends of a pencil.

### Maximal simultaneous requests

Normalize the cone D(S) on a compact rational section P, obtained
by setting a rational functional strictly positive off zero equal
to one. A collection M of modules in V_S is feasible if for every
finite part there is a nonisomorphism f with

    f(S) invertible,       f(X) onto for the given X.

By §1 this means the closed sets in P for the individual requests
have nonempty intersection, using rationality for finite lists
and compactness. Enlarge any feasible collection to a maximal one
by unions of chains. Such an M is quotient-closed, contains every
proper quotient of each Sᵢ, and contains every module of V_S
whose request holds at any one point of its intersection. Indeed
the proper quotients are in V_S by the semibrick property, and
f(Sᵢ) is invertible.

Suppose V_S is not functorially finite. We claim that **no
maximal M admits a uniform positive lower bound**

    v(Sᵢ)=0,       v(X) ≥ c length(X)  for X in M,      c>0,          (6)

where v is a linear function on composition vectors. Such a v
could be chosen integral by approximation and scaling. Since
the proper quotients of each Sᵢ are in M, we would have v in
D(S), with the Sᵢ simple in Jᵥ. There is a nonzero proper quotient
since d>0 and S is sincere. By (2),

    M ⊆ Uᵥ ⊆ V_S ∩ Tᵥ ⊆ M.

The first inclusion follows by quotient closure and (6), the
second since S belongs to Fᵥ, and the last by maximality.
Subtract a small rational multiple of ordinary length from v.
The result after scaling is a strictly positive integral size
on H(Uᵥ), by (6) and nonpositivity of v on Fᵥ. Thus H(Uᵥ)
has finite length and Uᵥ is functorially finite.

Take the nonzero Uᵥ-free quotient of a member of V_S outside Uᵥ.
Its shift has a simple quotient C[1] in H(Uᵥ), different from
each Sᵢ[1] by orthogonality. Those shifts are simple since
Jᵥ[1] is Serre. Thus C is in V_S and all its proper quotients
are in Uᵥ. Indeed a nonzero ordinary Uᵥ-free quotient gives
a nonzero heart quotient after shifting. Now give size zero to
C[1] and all Sᵢ[1] and one to the remaining simples of H(Uᵥ).
There is such a remaining simple since Uᵥ is nonzero and closed
under heart subobjects. Read this additive size on the ordinary
lattice by alternating cohomology. It is nonpositive on Fᵥ,
kills S and is nonnegative on Uᵥ and C. Thus by §1 the larger
collection M together with C is feasible. This is a contradiction.

### Excluding the boundary

For each nonzero proper face G of D(S) take B=B_G. If induction
gave a pencil for B, (3) would give one for S. Indeed append to
its kernel and all its middle terms the same sum of Bᵢ to get
(5), using the multiplicities in a composition series of S.
Thus T_B and V_B are functorially finite.

In H(T_B) give the simple objects Bᵢ size zero and all other
simples size one. The resulting index p lies in the relative
interior of G and satisfies

    Tₚ=T_B,     Jₚ=Filt B,     Uₚ=A_B.

Indeed its value is nonnegative on T_B and strictly negative on
nonzero objects of T_B^⊥, since their shifts have no quotient
among the Bᵢ. This proves the first assertion by (1). Inside
T_B, value zero means filtered by Bᵢ in the heart, equivalently
in the original module category by extension closure. This gives
the second and third by (2) and the absence of maps to B.
The submodules of S giving equality are now precisely those
filtered by B, hence those giving equality in the interior of G.

We can also use induction on S **inside** Jₚ. Indeed Jₚ[1] is
Serre in the finite module category H(Uₚ), so Jₚ is a finite
module category, with simple classes independent in the original
lattice. The restriction of indices is onto with kernel span G
by (3). The internal cone has dimension d−dim G. To see this,
both cones have span cut out by vanishing on the Sᵢ since all
their proper nonzero quotients have strict inequality at an
interior index of D(S), also on restriction. Each Sᵢ belongs to
Jₚ and S is sincere there by the definition of B.

An internal pencil would work externally. Extend its index to
the ambient lattice and add a sufficiently large multiple of p.
On the submodules of S and of the middle terms the only
inequalities lacking slack at p are for Jₚ-subobjects and hence
hold by restriction. There are only finitely many vectors to
check because the middle terms have fixed class. The quotient
of the pencil belongs to Jₚ and keeps its strictly positive value.
Extensions embed since Jₚ is full and extension-closed.
Thus the left Hom-perpendicular of S inside Jₚ is functorially
finite.

It follows that **one linear function w** vanishes on Sᵢ
and is uniformly positive as in (6) on V_S ∩ Fₚ. Here are the
details. In H(Uₚ) the torsion-free class generated by S[1]
is the same as inside its Serre subcategory Jₚ[1]. It therefore
has a single cogenerator under subobjects of sums. The tilt of
H(Uₚ) at the left perpendicular to S[1] has finite length.
Give the simples Sᵢ[2] size zero there and every other simple
size one. The size is strictly positive on that perpendicular
away from zero, by the absence of shifted subobjects. The bound
is uniform in H(Uₚ)-length by taking a finite generator under
quotients of sums. There are only finitely many quotient vectors
for the generator and quotients of sums are filtered by such
quotients. For X in V_S ∩ Fₚ apply this to X[1]. The ordinary
length of X is bounded by a fixed multiple of the H(Uₚ)-length
of X[1], by the finitely many simple classes. Thus the negative
of the size on the original lattice is the required w.

Choose a generator G₀ of Uₚ under quotients of sums. Remove
from P the open set on which the index is strictly positive on
all nonzero quotients of G₀. This set contains the relative
interior of the section of G. Indeed Uₚ is filtered by quotients
of individual Bᵢ. A nonzero member must use a nonzero proper
quotient since it has no maps to B. Those proper quotients have
strict inequality throughout that relative interior.

No point x supporting a maximal M is removed. Otherwise x
has a uniform positive bound on Uₚ by the finite generator.
For X in M separate its Uₚ-part and its quotient in Fₚ. The
quotient is still in M, so x is nonnegative there, while w has
a uniform positive bound there. Therefore x+εw would satisfy
(6) for all sufficiently small ε>0, a contradiction.

### A point fixed by its requests

The remainder E of P is a nonempty finite union of rational
polytopes in its relative interior. Choose a vertex x of its
convex hull. For the primitive representative a of x, put

    M₀ = V_S ∩ Tₐ.

This is feasible. Enlarge it to a maximal M and take any point z
supporting M, hence in E. Then x+ε(x−z) is still in E for small
positive ε. Indeed for each removed open set a negative quotient
test at x stays negative. If all its tests are nonnegative at x,
the entire Uₚ lies in M₀, since Uₚ ⊆ V_S by the filtration of S
by B. Thus every test zero at x is nonnegative at z, hence stays
nonpositive on extrapolation. Since x is interior to P, this
proves the assertion. Extremality gives z=x. Thus M₀=M and x
is the only point supporting its requests.

We claim that any linear function b vanishing on Sᵢ and
nonnegative on classes of Jₐ is proportional to a. For sufficiently
small ε>0, a+εb still belongs to D(S) by the strict inequalities
on proper quotients of the Sᵢ. It is nonnegative on every
member of Tₐ by the finite list of §2, since a is positive on
the list. Normalization therefore gives another point supporting
M₀, proving the claim.

Equivalently [S] is interior to the cone of classes of Jₐ
in the hyperplane a=0. Indeed any supporting linear function
there would have to vanish on each Sᵢ by nonnegativity. This
argument includes the case of an annihilator of a proper span.
In particular **every finite list in Jₐ can be included as
summands of a module of Jₐ of class b[S]**. Subtract a small
rational multiple of the sum of its classes from [S], express
the result as a finite nonnegative rational combination and
clear denominators.

Now H(Uₐ) cannot have finite length. Otherwise the simples
of Jₐ have independent classes by the Serre inclusion, and
interiority forces all of them to occur in S. They are exactly
the Sᵢ since x is interior. By (2) this makes M₀=Uₐ, and a
has the uniform positive bound (6) on Uₐ by a finite generator.
This contradicts maximality as proved above. The index a has
both signs since it kills sincere S. Thus §2 gives a pencil.
Append the complement in the preceding finite-list assertion
for one middle term to its kernel and every middle term.
All have the same class so this gives (5). The contradiction
finishes the induction.

## 4. A pencil forces the projective terms

Starting with the pencil just obtained we may also start with
one for B_G of an arbitrary sincere S. In this case first
append complementary Bᵢ as in §3 to get (5) for S.

Use the cone of indices for inverting S and all Y_λ. It is
rational polyhedral since only finitely many submodule classes
occur. We mean invertibility attainable separately, or equivalently
simultaneously on each finite list. Choose a primitive extreme
ray a with a(V)>0, possible by the given index. As above, [S]
is interior to the cone of classes of Jₐ in the hyperplane
a=0. Indeed a linear function nonnegative there on Jₐ and
vanishing on S kills every Y_λ by (5). It therefore kills
every submodule giving equality in (1) for S or Y_λ, by
nonnegativity on both the submodule and its quotient in Jₐ.
These equalities cut out the line of a by extremality.

The heart H(Uₐ) is not length by the last paragraph of
§2. We can thus replace the pencil by one for this primitive
pair with a(V)=1. In particular no single map of index ma for
m>0 is inverted by every middle term. Indeed the connecting map

    ker f(V) → coker f(U)

in the snake lemma would be invertible for every nonzero
combination, between spaces of dimension m. This is impossible
by a determinant, since the connecting maps are linear in the
extension class. Here invertibility on any one middle term
already gives injectivity on U and surjectivity on V.

## 5. Proof of the five equivalent conditions

Suppose (1) of the theorem holds. Given f and Y as in (3), put
B=B(f). In H(V_B) give size zero to the simples Bᵢ[1] and
one to the other simples. The resulting index vanishes on
Bᵢ and is positive on nonzero V_B since no shifted object embeds
in a module of this heart. The V_B-free quotient of Y belongs
to Filt Sub B. It is filtered by submodules of individual Bᵢ.
The map f is surjective on evaluation at this quotient and
injective on the successive filtration terms. Thus comparison
of dimensions forces equality throughout and these terms
invert f. Only whole Bᵢ can occur. Consequently the index
vanishes on the quotient and also on Y by its prescribed class.
The V_B-part vanishes, and independence of the Bᵢ classes by
the finite heart gives the required multiplicities. Duality
gives the same conclusion from (2).

Since the lists B(f) for parallel maps inverted by S coincide,
(3) implies (4) by filtrations. If (4) holds then for a feasible
collection as in (5) only finitely many normalized directions
need be considered. Indeed for all modules of class b[S] only
finitely many different systems (1) of §1 occur. Take a finite
subcollection representing them and the index a of a common
nonisomorphism. The same index up to scaling permits simultaneous
inversion of that finite list and any one more module. Such a
map and the original one can be made parallel by repetition
and adding identities since the indices then agree. By (4)
the original map works on the extra module too. Thus (5) holds.

If (1) or (2) fails, apply §3 to B(f) at the corresponding
face using (3) of §1. Use §4 to obtain the primitive index a and
the new pencil. Choose H in Jₐ containing S and summands whose
classes span the hyperplane a=0. Arrange [H]=b[S] by the
finite-list assertion. Enlarge b if needed so each new middle
term can be supplemented by a common complement in Jₐ to the
same class b[S]. Here one can first take a common multiple of
the two prescribed integers and then append copies of S to
the supplemented middles, keeping the original middles as
summands. Take H and these supplemented middles for the
collection in (5). They and S are inverted on any finite list
by §1. A map inverting H has index on the line of a. Since
D(S) is pointed and zero index is excluded, this would give a
positive multiple of a for a common nonisomorphism, impossible
by §4. This proves failure of (5) and finishes the equivalence.

## 6. Choosing S inside W

Let W be sincere with V_W not functorially finite. We give the
short reduction to §3. Begin with the cone for injectivity on W
and move to a face on which a sincere semibrick of submodules
is inverted. Here are details of the construction to ensure
that the submodules fit together.

Maintain a list Sᵢ to invert and a list of submodules of W to
test for injectivity. Start with the empty first list and W on
the second. In the relative interior require strict inequalities
on proper nonzero submodules of each Sᵢ and on all nonzero
submodules of the second list. These hold initially by taking
a negative projective generator. The span is therefore cut out
by vanishing on the Sᵢ. Replace the second list by submodules of
its members with the same cone, minimizing the numbers in each
length lexicographically from largest down. Use nonzero members.

Modulo the span of the Sᵢ classes, the class of each remaining
member B is outside the cone generated by all other inequalities,
including its proper submodules. Otherwise we could replace it
by representatives of its proper submodule classes. Hence there
is a facet where precisely this additional equality holds. For
example join the strict point to a separating function positive
on B and nonpositive on the other rows. Move B into the first
list and continue. Dimension drops and the required strictness
persists. The final cone D(S) is pointed, so S is sincere since
otherwise an omitted coordinate would give a line. At an
interior index of D(S) the listed Sᵢ are simple in Jₐ and
distinct by independence of their classes. They embed together
in W. Indeed their sum inside W lies in Fₐ as a submodule and
in Tₐ as a quotient. Thus it is in Jₐ, where the distinct simple
subobjects have direct sum.

Finally V_S is not functorially finite. Otherwise use the size
on H(V_S) zero on the Sᵢ[1] and one elsewhere as in §5.
Its index is in D(S), hence permits injection on W. Thus V_S
has no maps to W by taking images and using positivity on V_S.
The opposite inclusion follows from S ⊆ W. This contradicts
the assumption on V_W.

## 7. Returning to the counting problem

Take S as in §6, apply §3 and then §4. There is a finite H in
Jₐ containing both basic middle terms of the final pencil,
with [H]=b[S], such that

    E(N)=U ⊗ N

detects isomorphisms on the left modules N admitting a projective
presentation d inverted after tensor with H. To recall the
argument, in the bounded derived category the thick subcategory
generated by U and Jₐ contains every representative in H(Uₐ)
of the unique simple of L. Indeed U[1] represents it, and a
fraction identifying two representatives changes them by
objects of Jₐ[1], then has kernel and cokernel there as well.
Lifting composition series therefore gives the whole heart and
by boundedness the regular module A. Only a finite list in Jₐ
is used. Include it in H using interiority from §4.

For a map of allowed modules lift to a map of presentations.
The cone becomes acyclic after tensoring with H and, if E gives
an isomorphism, also with U since U embeds in a basic middle
term. The acyclicity condition is thick in the right argument.
It holds on A, proving detection. This reasoning still works
with infinite sums of projectives and after extending scalars.

The two basic connecting isomorphisms from ker(V ⊗ d) to E(N)
give a natural automorphism z by taking their ratio. Naturality
follows by lifting module maps to presentations, including the
identity for changing presentations. For each scalar λ an extra
test on a pencil member makes z−λ invertible. At index ma the
dimension of E is m, by a(V)=1, taking d=f*.

For all sufficiently large m the maps at that index passing
these finite tests together with injectivity on W exist by §1,
since D(S) is inside the cone for injectivity on W. These give
nonempty open sets. The Zariski open condition of a nonscalar
operator holds somewhere for every sufficiently large m. Take
one passing block, choose an eigenvalue, and append a block
avoiding that eigenvalue.

The [two-parameter argument](2026-12-31-174917-two-scalar-parameters-suffice-to-make-all-powers-split.md) now gives arbitrarily many
distinct indecomposables with all multiplicities allowed, at
bounded dimension. Indeed if a quotient M of a sum passes the
original W test on its minimal presentation e, then H ⊗ M=0.
So H ⊗ e is onto while Sᵇ ⊗ e is injective by S ⊆ W. Equality
of dimensions forces H ⊗ e invertible. Thus every such quotient
splits by the cited argument.

For a finite deflation-closed family T in an essentially small,
Hom-finite, idempotent complete extriangulated category over k
with bilinear extensions and enough projectives, take A to be
the basic algebra of T/[Q(0)]. If the hull of T lacks enough
projectives then the [defect criterion](2026-12-29-093306-recovering-ar-serre-duality-inside-a-hull-from-deflations.md#1-defects-and-projectives)
and [removal of Q(0)](2026-12-29-081457-both-approximations-to-a-hull-from-one-module-category.md#two-elementary-changes-of-algebra)
give the required W. The [first terms of presentations](2026-12-29-090404-inflation-sources-as-ordinary-module-quotients.md)
give arbitrarily long lists of indecomposables outside S(0)
whose every subset together with S(0) is inflation-closed.

## Canonical implications

This argument uses no hereditary hypothesis anywhere. The
simultaneous inversion criterion is phrased entirely in ordinary
modules and maps of projectives. The proof still uses polyhedral
cones of possible projective multiplicities, the HRS construction
and a specialization over k(s,t). In particular it should not be
read as eliminating the numerical submodule inequalities.
