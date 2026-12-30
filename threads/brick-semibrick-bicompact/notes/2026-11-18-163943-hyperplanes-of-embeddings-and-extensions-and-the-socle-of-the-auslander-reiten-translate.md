# Hyperplanes of embeddings and extensions and the socle of the Auslander–Reiten translate

Date: 2026-11-18T16:39:43+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let A be finite dimensional over an algebraically closed field k of any
characteristic. Call A brick-discrete if it has finitely many bricks
up to isomorphism at each ordinary composition vector. A family below
consists of pairwise Hom-orthogonal bricks of one ordinary composition
vector, parametrized by a nonempty open subset of a projective space of
positive dimension.

Let E and C be bricks such that E embeds in C and Hom(C,E)=0. Write
H=Hom(E,C), V=Ext¹(C,E), W=Ext¹(C,C), h=dim H and v=dim V. Consider
the bilinear pushout map R(u,z)=u₍*₎z in W. The radical in either input
consists of the vectors pairing to zero with the entire other input.
Under brick-discreteness, if h≥2, then v>0 and either

- both radicals are nonzero, or
- h=v and R is a perfect pairing with values in a single line of W.

For h=1, v≥2 forces R=0. For h=v=1 a nonzero R already gives a perfect
pairing onto a line. A violation produces a family of quotients of
class (h−1)[C]−[E] or extensions of class [E]+(v−1)[C]. The
[square embedding pencils](2026-11-18-123402-extension-spaces-of-embedding-pencils-and-finite-brick-families.md)
use different multiplicities.

## Hyperplanes of maps

Suppose h≥2 and put a=h−1. For a hyperplane L of H with basis u₁,…,uₐ,
form the column σ_L:E→Cᵃ with these coordinates. Its monicity depends
only on L and holds on a dense open set. Indeed it is an open rank
condition on local frames, and a hyperplane containing a monomorphism
satisfies it. On this open set put Q_L=coker σ_L.

Call L admissible if R(L,z)=0 forces z=0. This is an open condition,
as seen on local frames by maximal minors. Whenever it holds, every
map Cᵃ→Q_L lifts to Cᵃ. Applying Hom(C,−) to the defining sequence
gives the map V→Wᵃ with coordinates R(uᵢ,−), whose kernel is zero.
For a map Q_I→Q_J between two admissible monic hyperplanes, lift its
composite from Cᵃ to a matrix M in Matₐ(k). There is s in k with
Mσ_I=σ_Js. If s≠0, inclusion J⊆I gives J=I. If s=0, independence of
the coordinates of σ_I gives M=0. For an endomorphism the same identity
gives M=sId in a single chosen frame. Thus a nonempty open set of
admissible monic hyperplanes gives a family of the stated quotient
class. The quotients are nonzero because E embeds properly in C.

In particular v=0 already gives such a family. If A is brick-discrete
and the radical in V is zero, every hyperplane in the dense monic open
has the form ker R(−,z) for some z≠0. Indeed admissibility must fail
there, and the operator then has rank exactly one. The rank-one locus
in ℙ(V) is projective since the common radical is zero. The map sending
an operator to its kernel is a morphism on this locus, by the Segre
description of rank-one operators. Its image is closed, so it contains
all of ℙ(H*). In particular v≥h and the radical in H is also zero.

## Hyperplanes of extension classes

Suppose v≥2 and put r=v−1. For a hyperplane J of V choose a basis
z₁,…,zᵣ and form the extension 0→E→Z_J→Cʳ→0 having these coordinates.
Change of basis gives an isomorphic extension after changing the frame
of Cʳ. Call J admissible if R(u,J)=0 forces u=0.

For a map Z_I→Z_J, the composite from the bottom E to the top Cʳ
has coordinates wᵢ in H. It extends to a map Z_I→Cʳ, so the pushout
of the source extension along that column vanishes. Componentwise this
says R(wᵢ,zⱼᴵ)=0 for every i,j. If I is admissible, the map preserves
the bottom E. It induces a scalar s there and a matrix M on the tops.
Compatibility of extension classes says s zⱼᴵ=Σᵢ Mᵢⱼ zᵢᴶ. For s≠0
this gives I=J, and for s=0 it forces M=0. Between identical frames
it gives M=sId. A map zero on both layers factors through a map Cʳ→E,
which vanishes. Consequently admissible hyperplanes, if they exist, give
a nonempty open family of class [E]+r[C].

If A is brick-discrete and the radical in H is zero, the same projective
argument now realizes every hyperplane of V as ker R(u,−). It gives
h≥v and zero radical in V. In particular for h=1 and v≥2 it rules
out every nonzero R. For v=1 and h≥2 a nonzero R would have zero
radical in V, contradicting v≥h from the quotient construction.

For h,v≥2, triviality of either radical now gives h=v and triviality
of both radicals. The projective rank-one locus in ℙ(V) surjects
onto ℙ(H*) of the same dimension. It must be all of ℙ(V). Choose two
rank-one operators with different kernels. Their images coincide,
since otherwise their sum has rank two. Any other nonzero operator has
kernel different from at least one of this pair and hence the same
image line. Identifying that line with k gives an injective map V→H*
between spaces of equal dimension, proving the assertion.

## The pullback map

The assertion also holds for P(u,z)=u* z in Ext¹(E,E) provided, when
h≥2, that some h−1 independent maps give a monomorphism Eʰ⁻¹→C by
summation. This extra hypothesis always holds for E simple, because
Hom(E,C) is its multiplicity space in the socle of C. Here the two
family classes are [C]−(h−1)[E] and [C]+(v−1)[E].

For a hyperplane L use the row σ_L:Eᵃ→C and Q_L=coker σ_L. Given
Q_I→Q_J, the induced b:C→Q_J has bσ_I=0. Its connecting class in
Ext¹(C,Eᵃ) pulls back to zero along σ_I, by naturality. Componentwise
this says P(uᵢᴵ,zⱼ)=0 for the entries zⱼ of the class. For admissible
I the class vanishes, so b lifts to a scalar endomorphism of C.
The scalar carries the embedded Eᵃ into the target Eᵃ. The corresponding
matrix and scalar now satisfy the row version of the identity above.
For extensions use 0→Eʳ→Z_J→C→0. For a map Z_I→Z_J the restriction
from Eʳ to the target top C lifts to the target extension. Pulling back
that extension gives P(wᵢ,zⱼᴶ)=0 for every i,j. Admissibility of J
kills the cross map, and Hom(C,Eʳ)=0 kills maps zero on both layers.
The same hyperplane and dimension arguments apply.

## Monomorphisms into the Auslander–Reiten translate

Let C be a nonsimple nonprojective brick, and let S be a simple submodule.
Then Hom(C,S)=0, since composing any nonzero map with the inclusion
would give a nonzero noninvertible endomorphism of C. Write
H_S=Hom(S,C) and K_S=Hom(S,τC). Auslander–Reiten duality gives
D Ext¹(C,S)=K_S. Indeed the usual quotient is by maps through
injectives, and a nonzero map S→τC cannot factor through an injective.
More generally a monomorphism B→τC cannot factor through an injective.
Such a factorization would extend its first map to the injective
envelope of B. The resulting map into τC is monic on the essential B,
hence monic on the envelope and split. The indecomposable τC has no
injective summand. For the duality and its naturality see the dual of
the formula in the subsection “τ-tilting modules” of
[Adachi–Iyama–Reiten](https://arxiv.org/abs/1210.1036v4).

Under this identification, dualizing R gives the subspace of Hom(H_S,K_S)
consisting of the restrictions u↦fu for f:C→τC. The radical in H_S is
their common kernel. The radical in Ext¹(C,S) is the annihilator of
the sum of their images. Thus, if A is brick-discrete and some f₀:C→τC
is monic, every restriction H_S→K_S is a scalar multiple of the single
isomorphism induced by f₀. Indeed f₀ acts injectively on H_S so the
first radical is zero and v≥h>0. The result above includes h=1.
Consequently a map f:C→τC is monic precisely when its scalar on every
ordinary socle label of C is nonzero. The monic locus, if nonempty,
is the complement of at most one linear hyperplane per such label.

It follows, without assuming brick-discreteness, that a two-dimensional
space of maps C→τC whose every nonzero member is monic gives a family
of pairwise orthogonal bricks of one ordinary vector. In fact at any
socle label S the restrictions of two generators are independent
(every nonzero combination is injective on H_S), and their common
kernel is zero. This violates the perfect-pairing conclusion for R,
so one of the two pushout constructions supplies the family. Duality
gives the corresponding result for a pencil of epimorphisms τ⁻¹C→C
with C a nonsimple noninjective brick.

## Application at a torsion pair

Let (t,f) be a torsion pair. Suppose C is a nonsimple nonprojective
relative simple of f, meaning C is in f and each proper quotient of
C belongs to t. Denote by π:τC→F_C its torsion-free quotient. Under
brick-discreteness the image of Hom(C,τC) in Hom(C,F_C) has dimension
at most one. Every nonzero projected map C→F_C is monic. If any exists,
its lift to τC is monic, so all restrictions of the original maps
on one fixed ordinary socle label S are proportional. A linear
combination cancelling that restriction projects to a map vanishing
on S, and hence to zero. If τC lies in f and there is a nonzero map
C→τC, this gives dim Hom(C,τC)=dim Ext¹(C,C)=1, since that monomorphism
survives the quotient by maps through injectives.

More generally let E be a proper brick submodule of C such that every
nonzero map E→C is monic. In the presence of a monomorphism f₀:C→τC,
the map Hom(E,C)→D Ext¹(C,E) induced by f₀ is injective, since
every nonzero composite is monic and survives the injective quotient.
Hom(C,E)=0 by the same brick argument as for S. Under brick-discreteness
the pairing result therefore makes this map an isomorphism. Every other
f:C→τC induces a scalar multiple of it. In particular this applies
to every smaller relative simple E of f embedding in C. When τC lies
in f, all nonzero E→τC are monic and the isomorphism is the actual
map Hom(E,C)→Hom(E,τC).

At a maximal non-functorially finite torsion class of a hypothetical
brick-infinite all-wide algebra, every fixed relative simple of f
embeds in every sufficiently large relative simple C of f. There are
only finitely many ordinary simple labels in f. Thus each occurs in
the socle of all such C. If τC belongs to f and C→τC is monic, the
induced socle map is then onto as well, and C and τC have isomorphic
injective envelopes. No step forces two independent maps to survive
projection to F_C for any large C. This is the outstanding existence
question for this application. [Proportional embeddings at the torsion pair](2026-11-18-123323-large-semibricks-at-maximal-nonfinite-torsion-classes.md)
