# The middle subquotient and first extensions of paired relative-simple chains

Date: 2026-11-18T18:52:09+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Take the [brick-infinite perpendicular in arbitrary rank](2026-11-18-185049-opposite-relative-simples-in-a-brick-infinite-perpendicular-with-finite-orthogonal-sets.md),
modeled by a functorially finite torsion class K of a finite-dimensional
basic algebra B. Fix a non-functorially finite t⊂K and put f=t^⊥.
Given an orthogonal pair E∈K∩f, D∈t of relative simples, every
sufficiently long relative simple Z from either side in K has many
copies of E at its bottom and of D at its top. These copies may be
chosen with multiplicities proportional to ℓ(Z). For *every* choice
of them the intervening subquotient has length at least a fixed
positive fraction of ℓ(Z). The fraction depends only on E,D and B.

There is also a choice of paired chains for which the right direct
limit H of the duals of the Dᵢ and the left direct limit G of the Eᵢ
satisfy

    H⊗_B G = 0,                     Tor₁ᴮ(H,G) = 0.

Thus Hom_B(G,H*) and Ext¹_B(G,H*) both vanish, where * denotes
the full vector-space dual. In the other direction all finite-stage
classes in Ext¹_B(Dᵢ,Eᵢ) die after passage to the next pair.

## First extensions of an orthogonal pair

For two distinct orthogonal bricks E,D in K both Ext¹_B(D,E)
and Ext¹_B(E,D) have dimension at most one. Indeed every map
between two middle terms of extensions of D by E preserves E,
since Hom(E,D)=0. It induces scalars on E and D. For independent
extension classes compatibility forces both scalars to vanish,
and the remaining map through D→E is zero. For a nonsplit extension
an endomorphism has equal scalars on its ends and is their common
scalar on the middle term. Two independent classes would therefore
give distinct orthogonal bricks of equal ordinary class in K,
contradicting its arbitrary-target equal-class property. Exchanging
the two bricks proves the other bound.

## A quantitative bound on the middle subquotient

The following bound also applies in an arbitrary basic algebra over
an algebraically closed field. Suppose E,D are orthogonal bricks,
dim Ext¹_B(D,E)≤1 and Z is indecomposable. Take an embedding
Eʳ↪Z and a surjection Z↠Dˢ, and write M for the kernel of the
surjection modulo the chosen bottom Eʳ. This is defined since
Hom(E,D)=0. Put e=ℓ(E), d=ℓ(D), a=ℓ(I(E)/E) for an injective
envelope I(E), and b=ℓ(ΩD) for the kernel of a projective cover of D.
If M≠0, then

    ℓ(Z) ≤ (1+ea)(1+(e+d)b) ℓ(M).

If M=0 the only possible nonzero indecomposable middle terms are
E, D and, when it exists, the unique nonsplit extension of D by E.

To prove the bound put K₀=ker(Z→Dˢ). The extension of M by Eʳ
giving K₀ has components spanning a subspace of dimension
u≤dim Ext¹_B(M,E)≤aℓ(M). A basis change in the r copies gives
K₀=E^(r−u)⊕K₁, with ℓ(K₁)=ℓ(M)+eu. The class of
0→K₀→Z→Dˢ→0, written in these coordinates, is determined by
two linear maps

    A₀ : kˢ → k^(r−u),      C : kˢ → Ext¹_B(D,K₁).

The first uses a basis for Ext¹_B(D,E) when it is one-dimensional,
and is the zero map if that space vanishes. Let W=ker C. Choose a
complement U to W so that A₀(U) lies in a fixed complement to
A₀(W). This is possible by subtracting from each basis vector of an
initial U an element of W mapping to the projection of its image
onto A₀(W). The part of the extension on D⊗W then involves only
E⊗A₀(W), and the remaining part involves only the complementary
bottom and K₁. Additivity of Ext identifies the middle term as the
direct sum of these two extensions. If M≠0 the latter part contains
K₁≠0, so indecomposability forces W=0. Therefore

    s ≤ dim Ext¹_B(D,K₁) ≤ b(1+ea)ℓ(M).

Also A₀ has rank r−u because any unused copy of E would split off
from Z. Hence r≤u+s. Substitution into ℓ(Z)=er+ds+ℓ(M) gives the
stated bound. For M=0 the single matrix between the multiplicity
spaces reduces to a diagonal identity block and zero rows or columns.
This yields the asserted list of indecomposables. Applied to the
paired relative simples, M=0 is excluded as soon as ℓ(Z)>e+d.

## Choosing transition maps

Choose arbitrarily long orthogonal pairs (Eᵢ,Dᵢ), each longer on
both sides than the preceding pair, and choose epimorphisms
v:Dⱼ→Dᵢ for the next index j. The proportional quotient theorem
allows such an epimorphism. For each embedding candidate u:Eᵢ→Eⱼ
there are two induced maps,

    Ext¹_B(Eⱼ,Dⱼ) → Ext¹_B(Eᵢ,Dᵢ),       z ↦ u* v₍*₎z,
    Ext¹_B(Dᵢ,Eᵢ) → Ext¹_B(Dⱼ,Eⱼ),       z ↦ u₍*₎ v*z.

Here superscript pullback and subscript pushout refer to the usual
contravariant and covariant variables. For fixed v both maps are
linear in u. All four Ext spaces have dimension at most one by the
orthogonal-pair argument. Consequently at most two linear conditions
on u make both maps zero. The spaces Hom(Eᵢ,Eⱼ) have arbitrarily
large dimension for fixed i, by proportional embeddings. Choose j
large enough and then a nonzero u satisfying both conditions. It is
monic by relative simplicity. Iterate and renumber the chosen pairs
consecutively. If desired, an arbitrary prescribed number of disjoint
embeddings remains available under the same two conditions, by the
evaluation incidence bound on the resulting subspace of codimension
at most two.

With these transition maps set G=colim Eᵢ in left modules and
H=colim Dᵢ* in right modules. Tensor and Tor₁ commute with filtered
colimits in both variables. For example one may compute with the
functorial bar resolution over k and use exactness of filtered
colimits. The diagonal is cofinal in the product of the two index
sets. The finite duals of its tensor terms are Hom(Eᵢ,Dᵢ)=0. The
finite duals of its Tor₁ transition maps are precisely the first
displayed Ext maps, hence they vanish as well. The Hom and Ext
assertions with target H* follow by vector-space duality on a
projective resolution of G. The second displayed Ext maps also
give colimᵢ Ext¹_B(Dᵢ,G)=0, since each finite Dᵢ has a resolution
by finitely generated projectives, and the diagonal remains cofinal.

For finite modules X, one has Hom_B(X,G)=0 exactly for X∈t when
X∈K, and Hom_B(H*,X)=0 exactly for X∈f throughout mod B. For the
latter assertion, Hom_Bᵒᵖ(X*,H)=colim Hom_B(Dᵢ,X); the maps are
injective and the Dᵢ generate t. A finite presentation of X* gives
X*⊗_B H* ≅ Hom_Bᵒᵖ(X*,H)*. Dualizing once more detects precisely
Hom_B(H*,X). Also Hom_B(T,H*)=0 for every finite T∈t, since any
map T→Dᵢ is zero once ℓ(Dᵢ)>ℓ(T), and H* is their inverse limit.
These tests use both finite sides of the same torsion pair.
