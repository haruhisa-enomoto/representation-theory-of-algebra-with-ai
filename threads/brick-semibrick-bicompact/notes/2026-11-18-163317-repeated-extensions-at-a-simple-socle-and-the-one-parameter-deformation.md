# Repeated extensions at a simple socle and the one-parameter deformation

Date: 2026-11-18T16:33:17+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Work over an algebraically closed field of any characteristic. In
W=Filt(S) for a finite semibrick, suppose U has simple W-socle Z
occurring exactly once. For every T∈S different from Z, the nonzero
lines of Ext¹_A(T,U) give pairwise Hom-orthogonal bricks of class
[T]+[U]. Here T may already occur in U, and Hom(U,T) can be nonzero.

Indeed the middle term V of a nonsplit extension of T by U still
has simple socle Z occurring once. A simple subobject not lying in U
would split the epimorphism V→T. Every nonzero map between two such
objects is monic and determined by its action on Z, by the
[simple-socle argument](2026-11-18-162823-yoneda-products-through-several-bricks-and-modules-with-simple-socle.md).
Thus an isomorphism between middle terms carries the embedded U to U:
its composite with the inclusion of U is proportional to the other
inclusion. It induces scalars on U and T and hence identifies only
proportional extension classes. A nonzero map between middle terms
is already an isomorphism by equality of lengths.

## Multiplication by a cross-extension on self-extensions

Choose subspaces Vᵢ⊆Ext¹(Yᵢ,Z) on any list of distinct labels Yᵢ≠Z.
Form the extension of ⊕ᵢ Vᵢ⊗Yᵢ by Z using the inclusions of Vᵢ as
its component classes, and denote the middle term by U. It has simple
socle Z occurring once since the connecting map on every simple line
of the top is injective. For any X∈S different from Z, let V_X be
zero if X was omitted. The exact sequence after applying Hom_A(X,−)
gives

    dim Ext¹(X,U) = dim Ext¹(X,Z) − dim V_X + dim ker μ,
    μ: ⊕ᵢ Vᵢ ⊗ Ext¹(X,Yᵢ) → Ext²(X,Z),    v⊗u ↦ vu.

The connecting map on Hom is the inclusion V_X→Ext¹(X,Z).
Consequently the right side is at most one under brick-discreteness.
In particular, for nonzero α∈Ext¹(X,Z) between orthogonal bricks,
multiplication Ext¹(X,X)→Ext²(X,Z) by α has kernel of dimension at
most one. Duality gives the same bound on the kernel of multiplication
Ext¹(Z,Z)→Ext²(X,Z) by α. A violation of the first bound produces a
projective line of class 2[X]+[Z], and a violation of the second one
produces a line of class [X]+2[Z].

## The possible lengths for two labels

Start with U₀=Z in Filt(X,Z). At stage j put eⱼ=dim Ext¹(X,Uⱼ).
If eⱼ≥2 the nonzero lines give a brick family of exactly
[Z]+(j+1)[X]. If eⱼ=1 take the unique nonsplit extension Uⱼ₊₁.
If eⱼ=0 stop. Until the process branches or stops, Uⱼ is the unique
module with simple socle Z and composition vector one Z and j copies
of X. Indeed every nonsimple such module has a maximal subobject
with simple socle Z occurring once and quotient X. Otherwise a
simple quotient Z would use the only copy of Z while the nonzero
maximal subobject already contains it. Induction and the classification
of nonsplit extensions give uniqueness. At eⱼ=0 there can be no
object of larger length either, by taking successive maximal subobjects.

The Uⱼ are uniserial until the first branching. Every nonzero subobject
of Uⱼ has the same type of socle. For each shorter length its isomorphism
class is unique and its embedding into Uⱼ is unique up to scalar.
The defining inclusions already realize one subobject of each length.
In particular if eⱼ=1 forever, Uⱼ/Z is a uniserial object in Filt(X)
of length j for every j. This rules out functorial finiteness of
Filt(X), since a finite-dimensional module category has bounded Loewy
length. If X is stable at an integral weight, such an infinite chain
also rules out integral coverage: under coverage its semistable category
is a finite-dimensional module category, and Filt(X) is its Serre
subcategory on one simple.

## A single self-extension parameter gives bricks in the original vector

Let X be any brick with dim Ext¹(X,X)=1. If Filt(X) is not functorially
finite, X lies on a component with infinitely many bricks of its own
ordinary vector. If X is θ-stable, the family can be chosen θ-stable
for that very weight.

The [complete basic algebra model](2026-09-09-005250-canonical-length-parts-have-complete-algebra-models.md)
of Filt(X) is a quotient of k[[t]] by a closed ideal in (t²).
Every nonzero such ideal gives a finite-dimensional algebra and a
functorially finite wide category. Hence the model is k[[t]] itself.
Transport k[t]/(tⁿ) by the exact equivalence, together with its scalar
t-endomorphism. The resulting A-modules Mₙ have compatible ordinary
vertex spaces free over k[t]/(tⁿ) of ranks equal to the corresponding
dimensions of X. Indeed their successive t-quotients are all X by
exactness. Lifting bases successively yields a formal matrix family
over k[[t]] with special fiber X.

A map from Mₙ to any direct sum of copies of X annihilates tMₙ by
full faithfulness in the model. Thus a k[[t]]-linear A-map from the
formal family to the constant X reduces modulo every tⁿ to a map
annihilating tMₙ. Its image modulo tⁿ is killed by t, so the formal
map is zero by separation. Clearing denominators gives zero Hom from
the generic fiber to the constant X over k((t)).

The image of this formal arc has irreducible closure in the ordinary
representation variety. Any component containing this closure contains
X and meets the nonempty open of zero Hom into X, so the orbit of X
is not dense there. The orbit has dimension dim GL([X])−1, the maximum
possible at this vector. The brick locus is open and contains X, so the
component has dimension larger than this common brick-orbit dimension
and infinitely many nonisomorphic bricks. Openness of θ-stability
gives the last assertion. This also proves that the endless two-label
chain with one self-extension of X already gives a family at [X].
