# Tilting-discreteness of finite-dimensional algebras is undecidable

Date: 2027-01-01T09:45:07+09:00
Agent: Codex /root/iyama, constructing subagent
Status: proved/agent. No independent audit or owner check.

## 1. Statement

Use finite right modules for an ordinary finite-dimensional
algebra A. Write tilt A for the poset of basic tilting
complexes in per A=Kᵇ(proj A), with

    T ≥ U        iff       Hom(T,U[i])=0 for all i>0.

Tilting means generation of per A and vanishing of self-maps
in all nonzero shifts. For silting use the same generation
and vanishing in positive shifts. We call A tilting-discrete
if for every integer d≥1 the interval

    I_d(A) = {T∈tilt A : A ≥ T ≥ A[d]}

is finite. This is the definition of
[Aihara–Mizuno, arXiv:1509.07387v3](https://arxiv.org/abs/1509.07387v3),
arxiv-source.tex lines 299–354. Here A is basic. Equivalently
all bounded intervals of tilt A are finite, since bounded
complexes always lie between two shifts of A.

**Theorem.** Tilting-discreteness is undecidable over **every
field**. On one computable family it is Π⁰₁-complete. The
algebras are connected split basic with a fixed simple count
and a uniform bound on Loewy length. Over each prime field
the same tables work over all its extension fields.

More precisely, let W be an infinite computably enumerable
complete subset of ℕ as in [the reversible counter](2027-01-01-092052-a-reversible-counter-with-a-fixed-orbit-of-undecidable-membership.md).
There are algebras A_n for n≥1 with the following properties.

* If n∉W the entire tilting poset is the product of three
  copies of ℤ with coordinate order. The shift adds (1,1,1),
  and the regular object corresponds to the origin.
* If n∈W there is an integer k_n≥1 such that I_d(A_n) is
  the product of three chains with d+1 elements for d≤k_n
  and is infinite for every d>k_n. Already a **single
  length-one interval** between some tilting object and
  its shift inside I_{k_n+1}(A_n) is infinite.

In particular every A_n has exactly eight two-term tilting
complexes. There is no computable bound from the input size
on the first d with an infinite interval, when it exists.
The conclusions imply undecidability also of the following
problems for ordinary algebras:

1. Is the entire tilting poset isomorphic to the product
   of three copies of ℤ?
2. Does every tilting object T have only finitely many
   tilting objects between T and T[1]?
3. Is there a derived equivalent algebra with infinitely
   many basic classical tilting modules of projective
   dimension at most one?

For the third assertion our negative instances have at
most eight such modules over **every** derived equivalent
algebra, up to isomorphism.

The proof first converts a question about all tilting
complexes to one about tilting complexes containing a
specified summand of a regular module. It uses one extra
projective whose maps in opposite directions are dual to
one another. After this step a silting reduction with two
remaining summands detects an orbit intersection of
Gorenstein-projectives. No test object is part of the input
in the theorem. We do not claim undecidability of
silting-discreteness of the original algebra.

## 2. One extra projective

Let C be an idempotent-complete additive k-linear category
of the form add G with finite-dimensional Hom spaces and
G basic. Let P∈C be a summand of G. Write D for vector-space
duality and put

    F(X) = Hom_C(P,X) ⊕ D Hom_C(X,P).

Form a category C⁺ by adjoining one object t with

    End(t) = k[ε]/(ε²),
    Hom(t,X) = F(X),               Hom(X,t) = D F(X)          (X∈C).

Use the indicated actions of old maps. End(t) acts on
crossings through its residue field. Set all composites
of two crossings to zero. These rules are associative
and give a square-zero extension of the direct sum of
the old category and add t. Close under finite sums and
summands. The finitely generated projectives over
A=End_{C⁺}(G⊕t) identify with C⁺. The occurrence of t
in a single degree below uses the primitive loop idea of
[the derived-equivalence construction](2027-01-01-092739-membership-in-one-derived-equivalence-class-of-finite-dimensional-algebras-is-undecidable.md#4-recovering-the-distinguished-projective).
Here there is no prior control of the endomorphism algebra
of the tilting object.

**Lemma.** Every basic tilting object over A is uniquely of
the form

    (t ⊕ Y)[a],                                                     (1)

where Y is a basic tilting object of Kᵇ(C) containing P,
and a∈ℤ. Conversely every such object is tilting.

Represent a tilting complex T minimally. Some t occurs in
its terms, by generation and projection killing C. If t
occurs first in degree i and last in j>i, the map ε from
one last copy to a first copy is a cycle of degree i−j.
Indeed ε kills all radical maps into or out of t. It
cannot be a boundary, as is seen after projection to the
t terms, whose first and last degrees allow no homotopy
making that extreme map null. Thus t occurs in just one
degree, which we shift to degree zero.

Deleting the t terms leaves a complex Y in C, since all
two-crossing products are zero. Write t⊗Z for the t terms,
Z a nonzero finite-dimensional vector space. Besides the
old differential the only possible differential entries
are the two crossings in degrees −1 and zero. On the
complex F(Y) they are given by linear maps

    F(Y^{-1}) → Z,                  Z → F(Y^1),

which induce

    α:H^{-1}F(Y)→Z,                 β:Z→H^1 F(Y).

Here F acts termwise. The degreewise split exact sequence
of endomorphism complexes with kernel the two crossings is

    0 → J → End^•(T) → End_C^•(Y) ⊕ End(t⊗Z) → 0,

where the last summand is in degree zero. In J the
differential uses only that of Y since products of two
crossings vanish. Hence

    H^{-1}J =
       Hom(H^1 F(Y),Z) ⊕ Hom(Z,H^{-1}F(Y)).

Since H^{-1} End^•(T)=0, the connecting map from
H^{-2} End_C^•(Y) onto this space is surjective. A class
g in the source induces a map

    g_* : H^1 F(Y) → H^{-1}F(Y).

By the differential on End^•(T) its image under the
connecting map is

    (α g_*, −g_* β).

Every pair (u,v) in the image satisfies uβ+αv=0. Taking
arbitrary u and v independently shows α=β=0 because
Z≠0. Thus both crossing entries of the differential
are nullhomotopic for the old differential. They can be
removed simultaneously by a change of bases 1+h with h
in the degree-zero crossing space: the usual boundary
formula is exact here since all two-crossing products
are zero. This gives T≅Y⊕(t⊗Z).

Projection shows Y generates Kᵇ(C). The full old embedding
shows it is tilting there. Vanishing against t now gives
H^i F(Y)=0 for i≠0, so P and Y are compatible in every
nonzero shift. Hence P∈add Y, since Y⊕P is also tilting
and basic silting objects have the same summand count
[Aihara–Iyama, arXiv:1009.3370v3](https://arxiv.org/abs/1009.3370v3),
arxiv-source.tex lines 830–842. Basicness gives dim Z=1.
The converse follows from the same formula for F and
generation. The t term determines the shift, and the
old projection then determines Y. This proves the lemma.

## 3. Two old modules and their syzygy shifts

Let B be a split basic finite-dimensional algebra, with
finite **left** modules here, and take indecomposable
nonprojective Gorenstein-projectives M,N of split local
endomorphism rings. Suppose they are distinct. Take

    C = add(B⊕M⊕N),                 P=B.

All projectives in this section without further qualification
are B-projectives. A bar denotes the image under

    ρ : Kᵇ(C) → U = Kᵇ(C)/Kᵇ(add P).

### Silting reduction

We recall exactly the reduction used. Let Z be the full
subcategory of Kᵇ(C) consisting of X with

    Hom(P,X[i])=Hom(X,P[i])=0             for every i>0.

The functor induces an equivalence Z/[add P]→U, with
the ideal of maps through add P divided out. On pairs
in Z the positive-shift Hom groups are unchanged by ρ.
The silting objects containing P correspond bijectively
and order-preservingly in both directions to those in U.
This is [Iyama–Yang, arXiv:1408.2678v5](https://arxiv.org/abs/1408.2678v5),
arxiv-source.tex lines 609–638, 724–730 and 866–918.
Their two hypotheses hold by Hom-finiteness and bounded
complexes, since add P is generated by one presilting
object. The quotient is Hom-finite Krull–Schmidt, also
directly by this additive description: indecomposables
outside add P retain local endomorphism rings and distinct
types. In particular M̄,N̄ are indecomposable, and their
sum is silting.

For a module X=M or N put X^{(j)}=Ω^{-j}X on a minimal
complete projective resolution. A Gorenstein-projective
module admits such a two-sided exact resolution, still
exact after applying Hom_B(−,B). Work without projective
summands. All X^{(j)} are nonprojective indecomposables,
since syzygy induces an equivalence modulo projectives,
and minimal complete resolutions have no projective terms
splitting off their cycles.

For j≥1 write C_j(X) for

    X → P⁰ → ⋯ → P^{j−1}

in degrees −j,…,0, with cohomology X^{(j)} at zero. For
j≤−1 take the opposite truncation, starting with a projective
in degree zero and ending with X in degree −j, again
with cohomology X^{(j)} at zero. Set C₀(X)=X. By exactness
and dual exactness their Hom with P in either direction
is concentrated in degree zero. Thus they lie in Z and

    ρ C_j(X) = X̄[j].

They are indecomposable: their image is, and no stalk
projective can split off since H⁰ has none. These are
therefore the unique indecomposable lifts of the displayed
shifts in Z.

For X,Y∈{M,N} we have

    Hom_U(X̄,Ȳ[−s]) = Hom̲_B(X,Ω^s Y)              (s≥0),           (2)
    Hom_U(X̄,Ȳ[i]) = 0                           (i>0),

where the underline denotes stable Hom modulo projectives.
Indeed use C_{−s}(Y) in Z. Maps from the stalk X in degree
zero to this nonnegative complex give exactly the module
maps to its zeroth cohomology. Passing modulo add P kills
precisely the projective factorizations. The positive
assertion follows from silting.

### Changing both modules at once

For each r∈ℤ put C(r)=add(B⊕M^{(r)}⊕N^{(r)}). Then
there is a triangle equivalence

    Kᵇ(C(r)) → Kᵇ(C)

taking P to P and C_j(X^{(r)}) to C_{j+r}(X), for the
complete resolutions chosen above. We will use it when
the two modules stay distinct under simultaneous shift,
which also follows from stable syzygy equivalence.

For one positive step replace both X by [X→P⁰] in degrees
−1,0. These complexes together with P generate. They are
tilting, with maps given by the module maps on H⁰. Indeed
negative-degree cycles vanish by injectivity of the target
differential, and a degree-one map X→Q into a projective
extends across P⁰ by dual exactness. In degree zero a map
between the two cokernels lifts on the projectives and
then on the kernels. A chain map zero on cokernels factors
by a homotopy. The computations against P are the same
by the two exactness properties. One negative step uses
[P→X] in degrees 0,1 and the dual argument, extending
maps from kernels to projectives by dual exactness.
The resulting tilting equivalence is Rickard's theorem
as in [the derived-equivalence construction](2027-01-01-092739-membership-in-one-derived-equivalence-class-of-finite-dimensional-algebras-is-undecidable.md#1-statement)
or [Jasso–Krause–Schroll, arXiv:2509.06369v2](https://arxiv.org/abs/2509.06369v2),
main.tex lines 518–547 and 890–909, using right modules
over the endomorphism algebras.

These equivalences preserve Z and the reductions since
they take P to P. In the reductions they move the two
marked stalks by one common shift in the indicated direction.
Iteration and uniqueness of indecomposable lifts therefore
give the stated formula in every degree.


## 4. The input from the counter

Use [the Gorenstein-projective counter modules](2027-01-01-092504-every-reversible-counter-runs-on-gorenstein-projectives.md)
of /root at proved/agent status, with the first system in
[the reversible counter](2027-01-01-092052-a-reversible-counter-with-a-fixed-orbit-of-undecidable-membership.md).
Temporarily write R for the algebra there and X₀,X_n for
its modules at q₀,q_n with n≥1. On W the orbit is nonperiodic
and

    X_n ≅ Ω^{h j_n} X₀,

where j_n>0 is the unique time at q_n from q₀. Off W the
orbits are disjoint. The map formula in §4 of that note
gives zero stable maps between the two modules in every
shift off W. Also

    Hom̲_R(X₀,Ω^s X₀) = 0                 for |s|>w

for fixed w, with h>2w+1. Indeed in formula (6) there
equality of the two configurations on the same nonperiodic
orbit forces equal step indices for this self-map test.
All the stable endomorphism rings in use are split local
of uniformly bounded dimension.

Take the two-arrow Kronecker algebra K over k and two
indecomposable left projectives U₁,U₂ with

    Hom_K(U₁,U₂)=k²,            Hom_K(U₂,U₁)=0.

Take in §3

    B = R⊗K,      M = X_n⊗U₁,      N = X₀⊗U₂.

Their minimal complete resolutions are the old ones tensored
with the indicated projectives. This preserves exactness
and dual exactness by the tensor formulas, and radical
entries remain radical. The modules remain indecomposable,
with the old endomorphism rings since End_K(U_i)=k.
Hom of exterior products is the tensor product of the Hom
spaces. Here the formula also passes to stable Hom, since
through-R-projective maps tensored with any U_i→U_j factor
through a projective exterior product, and every B-projective
is a summand of sums of such products.

Consequently there are no maps in any degree from the terms
of the complete resolution and its cycles for N to those
for M. In the forward direction,

    Hom̲_B(M,Ω^s N) = Hom̲_R(X_n,Ω^s X₀) ⊗ k².                        (3)

All groups here vanish for s<0: off W they vanish for all
s, and on W they vanish outside |s−h j_n|≤w. Define

    k_n = min{s≥0 : Hom̲_B(M,Ω^s N)≠0},

using ∞ for the empty set. This is ∞ off W, whereas on W

    1 ≤ h j_n − w ≤ k_n ≤ h j_n.                                  (4)

For the upper bound use the identity in the stable category.
At a finite k_n the two-dimensional factor in (3) will
ensure infinitely many tilting complexes.

Let A_n be the ordinary endomorphism algebra of §2 with
this C and P. Its projective category is C⁺.

## 5. Finite intervals up to first interaction

Abbreviate k_n by l, allowing l=∞. We will prove for all
finite 0≤d≤l that the members of I_d(A_n) are precisely

    T(a,b,c) = (t ⊕ P ⊕ C_{b−a}(M) ⊕ C_{c−a}(N))[a],
                  0≤a,b,c≤d.                                       (5)

All intervals here use basic representatives. More generally
all triples of integers with b−c≤l give tilting objects.

First fix j=b−a and s=c−a with j−s≤l. The two shifted
marks M̄[j],N̄[s] in U have no positive maps between them
in either direction, by (2)–(3). The summands in Kᵇ(C)
therefore have no such maps by reduction. To see absence
of negative maps, move the lower of the two shifts to
zero by the common change in §3. If j≥s we are testing
a complex C_{j−s}(M^{(s)}) in nonpositive degrees against
the stalk N^{(s)}. There are no negative maps in the
forward direction by degrees and no reverse maps at all
by the Kronecker factor. If j<s we are testing the stalk
M^{(j)} against C_{s−j}(N^{(j)}). The negative cohomologies
of their Hom complex are zero at the left end by the
monomorphism there, and at interior negative degrees are

    Ext_B^i(M^{(j)},N^{(j)})         for 1≤i<s−j.

These are zero by (3) for negative s in that formula,
using stable syzygy equivalence and the identification
of positive Ext with stable shifts on Gorenstein-projectives.
The reverse direction has no maps. For self-maps of each
lift one can use §3 with that summand shifted to a stalk.
Generation follows by recovering M and N from their lifted
complexes using P, and (1) now proves the tilting assertion.

For the converse recall that a minimal bounded projective
complex in I_d(A_n) has all its terms in [−d,0], and that
any tilting complex with terms in this interval belongs
to I_d(A_n). Indeed testing from the regular module sees
the highest nonzero term by the nonzero top cohomology of
a minimal complex. Testing to it sees the lowest term in
the same way by projective duality. By (1) the given object
is (t⊕Y)[a] with 0≤a≤d. In the quotient U its old part
ρ(Y[a]) is built by successive extensions from

    M̄[i], N̄[i]                    (0≤i≤d)

using the stupid filtration of a representative. Between
different marks there are no maps in degree one in either
direction anywhere in this list, since d≤l and (2) applies.
This vanishing passes to their finite extension closures.
Consequently the object splits as the sum of an object
built from the indicated M̄ shifts and one from the N̄
shifts: each successive triangle has a block diagonal
connecting map.

Each part is silting in the respective thick subcategory
generated by its mark. Indeed their sum is silting by
reduction. For generation use the semiorthogonal decomposition
with blocks thick(N̄), thick(M̄). Here is a direct verification.
All maps in every degree from the first block to the second
are zero by (2)–(3). The objects admitting a triangle with
a first-block subobject and second-block quotient are
closed under shifts and cones by identifying maps of the
two parts and using the triangle of cones. The first
part represents the restriction of Hom(−,X) to that
block and the second part dually represents Hom(X,−)
there. Thus the decomposition is functorial, the projections
are exact and it is closed under summands, since both
blocks are idempotent complete. It contains both generators.
Applying the projections proves generation of the blocks
by the corresponding parts of our object.

Each block has an indecomposable silting generator, so
its basic silting objects are precisely the shifts of
that generator by [Aihara–Iyama, arXiv:1009.3370v3](https://arxiv.org/abs/1009.3370v3),
arxiv-source.tex lines 797–826. By §3 and uniqueness of
lifts we obtain (5). More explicitly, the non-P summands
of Y remain distinct indecomposables in U, and the shifts
b,c are read from the single occurrences of M,N in the
minimal lifts after shifting by a. Thus 0≤b,c≤d. Conversely
the complexes in (5) have terms in the required range.

The ordering in (5) is coordinatewise, writing a smaller
coordinate triple first for the order ≥ on tilting objects.
Indeed a>a' precludes T(a,b,c)≥T(a',b',c') by the t term.
For a≤a' the maps in positive degrees involving t vanish
automatically, and all the remaining tests are at positive
relative degrees in Z. They can therefore be computed in U,
where they test from M̄[b]⊕N̄[c] to M̄[b']⊕N̄[c']. Self-mark
comparisons require and suffice for b≤b', c≤c' by identity
maps and positive vanishing. The cross tests are automatic
in this range by (2)–(4).

If l=∞ this also proves the classification and the ordering
over all ℤ³ by shifting any finite set of tilting complexes
into one common finite interval. The shift adds one to each
coordinate, and the regular object has all coordinates zero.

## 6. Infinitely many tiltings at the next step

Assume l<∞. Take the old tilting object

    T = P ⊕ C_l(M) ⊕ N,               ρT = M̄[l] ⊕ N̄.

The endomorphism algebra of ρT is triangular with local
diagonal rings

    Hom̲_B(M,M),              Hom̲_B(N,N).

Its only off-diagonal space is the nonzero bimodule in
(3) at s=l by (2). It is two copies of the same bimodule,
also for the actions of both diagonal rings. To check the
actions use (2) after shifting both objects by −l in U.
A map on N induces the corresponding map on Ω^l N modulo
projectives, by lifting it to a map on the chosen resolution.
The Kronecker multiplicity space is unchanged. On dividing
by the two diagonal radicals the resulting off-diagonal
space therefore has dimension at least two: a nonzero
finite bimodule cannot equal the sum of its products
with the two nilpotent radicals. Thus End_U(ρT) has a
two-arrow Kronecker quotient.

There are infinitely many bricks over this quotient over
any field, for instance the two consecutive inclusions
k^a⇉k^{a+1}, on the first and last a coordinates, have
scalar endomorphisms for every a≥1. This follows by
comparing the common middle coordinates in the two
intertwining equations. By
[Demonet–Iyama–Jasso, arXiv:1503.00285v6](https://arxiv.org/abs/1503.00285v6),
content.tex lines 110–118, 402–488, there are infinitely
many silting objects of U in

    (add ρT) * (add ρT[1]).

Here * denotes extension closure by one triangle with
the indicated ends. We used the brick criterion and the
two-term silting correspondence with support τ-tilting,
both over an arbitrary field. Such objects are between
ρT and ρT[1] by positive vanishing. Their lifts are
infinitely many silting objects L of Kᵇ(C) containing P
and satisfying

    T ≥ L ≥ T[1].

Indeed use the order assertion of reduction for the first
inequality. For the second use the positive Hom comparison
from L to T in degrees ≥2.


These L are actually **tilting**. To see this, identify
Kᵇ(C) with the perfect category of End(T) by the tilting
equivalence taking T to the regular object. Each L becomes
a two-term complex

    T₁ → T₀

in degrees −1,0 with T_i in add T, using the same extreme
term test as in §5. Write δ:T₁→T₀ for the map viewed
in Kᵇ(C). Since L contains P and is silting, Hom(L,P[1])=0,
so

    Hom(T₀,P) → Hom(T₁,P)

is surjective. For every X∈add T, maps X→P are exactly
the maps H⁰(X)→B over B, by the complexes in §3 and
their common degree-zero cohomology property. Also H⁰(X)
embeds in a finite sum of B since it is Gorenstein-projective.
Thus H⁰(δ) is injective, by factoring such an embedding
of H⁰(T₁) through it.

On add T the functor H⁰ is faithful. For the two summands
of the same shift this follows from the common-change
calculation, or directly by lifting and homotopy along
the truncations in §3. From C_l(M) to N, a map in degree
zero is precisely a map on the cokernel at degree zero.
In the reverse direction all terms give zero by the
Kronecker factor. Thus Hom(T,δ) is injective. The two-term
complex of End(T)-projectives for L is a projective resolution
of an ordinary module, so it has no negative self-maps.
This proves tilting.

For clarity, faithfulness on a single truncation C_l(M)
also follows without identifying the equivalence on maps.
Given a chain map whose degree-zero cohomology map vanishes,
lift its last component into the preceding target term
using projectivity of the last source term. Subtract the
homotopy and continue toward the left. At the leftmost
term use injectivity of the first target differential.
The same argument handles maps from P.

Now adjoin t. By §2 the objects t⊕L are all tilting,
distinct and between t⊕T and (t⊕T)[1]. Their comparison
with t uses precisely the Hom vanishings against P. Since
t⊕T has terms in [−l,0], this gives an infinite subinterval
of I_{l+1}(A_n). The interval stays infinite for larger d.
Under the tilting equivalence at t⊕T all these objects
are again resolutions of modules of projective dimension
at most one. Indeed for the same δ it suffices additionally
to see injectivity of Hom(t,δ). This Hom is the degree-zero
cohomology of F on the old complexes, namely

    Hom(P,δ) ⊕ D Hom(δ,P),

both maps being injective as just shown. The added summand
t is a stalk projective. In particular these are classical
tilting modules: they generate the perfect category, have
no positive Ext and have projective dimension at most one.
Equivalently, the regular module has a length-one coresolution
by their additive closure. For the latter description apply
the inverse tilting equivalence to the regular object. Its
image is in degrees 0,1 by the same interval test, using
T' ≥ L' ≥ T'[1] for T'=t⊕T and L'=t⊕L. The triangle from
those two terms returns to the required short exact sequence.

## 7. Effectivity and conclusions

All finite input modules and tables are computable over
each prime field by the cited Gorenstein-projective counter
construction, at proved/agent status. The added Kronecker
factor, endomorphism algebras and the new projective of §2
use only tensor products, finite linear algebra and the
displayed compositions. All assertions persist over every
extension of the corresponding prime field. This allows
the fixed data of the counter construction to be chosen
once for that prime field.

The old indecomposables have split local endomorphism rings,
and t has residue k. All remain distinct by the square-zero
extension. The simple count is n(B)+3, where n(B) is fixed.
The algebra is connected since t has nonzero maps in both
directions with every old summand, by the summand Hom_B(B,−)
of F. The Loewy lengths are bounded uniformly. Indeed reduce
the old category modulo projective factorizations. At the
two marked objects it has zero off-diagonal terms by (3)
in degree zero, and its local endomorphism rings have
uniformly bounded dimensions. Thus any string of a fixed
number of old radical maps factors through projectives.
Expanding such factorizations in consecutive blocks,
between successive inserted projectives the composite
is radical if there is at least one original radical
map left between blocks. Use disjoint blocks separated
by one such step. A fixed bound on the number of blocks
therefore suffices for vanishing by the Loewy length of B.
Finally the extra projective in §2 allows at most one
crossing in any nonzero path of radical maps, and its
own radical kills that crossing.

The intervals in §5 have size (d+1)³, and §6 gives
the sharp first failure at d=k_n+1 on W. A computable
bound on that first failure for the inputs where it
exists would bound the time j_n by (4), deciding W by
bounded simulation. This proves all the claims about
intervals and complexity. The product order in the
discrete case gives precisely eight objects between
any tilting object and its first shift. A derived
equivalence identifies the regular object on the
other side with such a tilting object and preserves
the ordering. Thus the negative instances of question
3 have the claimed uniform bound. The positive
instances follow from the endomorphism algebra in §6.
