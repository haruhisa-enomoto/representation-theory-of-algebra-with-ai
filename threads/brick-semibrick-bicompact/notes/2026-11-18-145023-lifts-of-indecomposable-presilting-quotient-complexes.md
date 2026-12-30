# Lifts of indecomposable presilting quotient complexes

Date: 2026-11-18T14:50:23+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let A be a basic finite-dimensional algebra over an algebraically closed
field, D an ideal in rad A, and C=A/D. We use left modules. Fix a minimal
indecomposable two-term presilting complex X̄ over C. Its projective
terms have disjoint supports. Lift the terms to P⁻,P⁺ over A, and write
g=[P⁺]−[P⁻]. A lift means any differential d on these terms inducing
the prescribed differential d̄ of X̄. There is no flatness hypothesis.

**Theorem.** If g lies in the ordinary two-term silting fan of A,
every lift of d̄ is presilting, all these lifts are isomorphic, and
every lift of m copies of d̄ is isomorphic to m copies of the same
lift for every m≥1. Consequently, one nonpresilting lift of d̄, or
two nonisomorphic lifts of d̄, certify that g is missing. Such a
certificate gives infinitely many bricks over A with one dimension
vector and one integral stability weight. The result holds in
arbitrary characteristic and for every Loewy length.

## The group acting on the fibre

Term reduction is surjective on every projective Hom space. The fibre
of d̄ is the affine space d+V, with V=Hom_A(P⁻,DP⁺). Inside the
product of the two term endomorphism algebras take the subalgebra R
of pairs (a,b) satisfying b̄d̄=d̄ā. Its units give exactly the
isomorphisms between members of the fibre, acting by d ↦ bda⁻¹.
The surjection R→End_chain(X̄) has nilpotent kernel, since a product
of r term maps landing in D times their targets lands in Dʳ times
its target. End_chain(X̄) is local. Indeed its homotopy quotient is
local by indecomposability in the Krull–Schmidt homotopy category,
and every null-homotopic pair is radical on each term by minimality.
The null-homotopic ideal is therefore nilpotent. The residue field
of R is k. Its units are the product of the simultaneous scalars and
the connected unipotent group 1+rad R. The scalars fix the fibre.

Orbits of a unipotent group on an affine variety over k are closed,
by the [Kostant–Rosenlicht theorem, Milne, *Algebraic Groups*,
Theorem 17.64](https://www.jmilne.org/math/Books/iAG2022.pdf#page=385).
If g is covered, the full projective differential space on P⁻,P⁺
has an open orbit. Its projection is open, equivariant and an orbit,
so is the unique open orbit downstairs, the orbit of d̄. Term units
lift because their kernels under reduction are nilpotent. The
intersection with d+V is consequently a nonempty open R-unit orbit.
It is also closed, and d+V is irreducible. All its elements belong
to it. The equivalence between coverage, an open orbit and vanishing
of degree-one self-Hom uses disjoint supports and smooth stabilizers.
The stabilizer of a differential is the unit locus of its algebra of
commuting pairs. The common-weight conclusion follows from
[the missing integral vector theorem](2026-11-18-113801-missing-g-vectors-and-stable-bricks-over-arbitrary-fields.md).

More generally let X̄₁,…,X̄ₛ be distinct indecomposable summands of
one presilting complex over C, and choose lifts Tᵢ. If their basic
sum is presilting over A, every lift of ⊕X̄ᵢ^{mᵢ} is isomorphic to
⊕Tᵢ^{mᵢ}. In fact for the displayed blockwise lift the preimage
algebra of commuting pairs has semisimple quotient ∏ Mat_{mᵢ}(k).
The quotient follows from the same nilpotent-kernel argument and
Krull–Schmidt downstairs, after omitting zero multiplicities.
The lifted multiplicity group ∏ GL_{mᵢ} fixes the chosen lift and
maps onto the units of this quotient. Therefore its full relative
orbit is already the orbit of the unipotent radical. It is closed,
and presilting makes it open. Taking s=1 proves the assertion about
arbitrary multiplicities.

## A linear test for a split algebra extension

If C→A is an algebra section, regard D as a C-bimodule and choose
T=A⊗_C X̄. By degreewise induction–restriction adjunction and
A=C⊕D as a C-bimodule,

    Hom_K(A)(T,T[1]) ≅ Hom_K(C)(X̄,X̄[1]) ⊕ Hom_K(C)(X̄,(D⊗_C X̄)[1]).

Here the homotopy categories are those of bounded complexes of finite
modules, so the tensor on the right is the ordinary tensor of the
projective terms. The first summand vanishes. Thus g is missing if
and only if the second summand is nonzero. This characterizes the
absence of *any* presilting differential at that vector. For related
criteria on induced support τ-tilting pairs see [Gao–Huang,
version 1](https://arxiv.org/abs/2004.14141v1), source lines 403–411.

If D is in the two-sided socle, the second space is the full
Hom_C(P̄⁻,D⊗_C P̄⁺). Both boundaries are zero since the differential
is radical and rad C kills D on both sides. In particular one nonzero
corner eᵢDeⱼ with i in the negative support and j in the positive
support of the same X̄ gives the stable family.

## First-layer matrices at arbitrary radical depth

For a projective sign orthant use the [first-layer quiver and radical
filtration](2026-11-18-144410-source-and-sink-summands-and-lifting-through-higher-radical-powers.md).
Let F be an indecomposable rigid representation of that quiver, M its
full differential space, I,J the radicals of the positive and
negative term algebras, and M¹ the kernel of the chosen first-layer
projection at its multiplicities. When the first layer is formed on
the exact support of F, M¹=IM+MJ. For a list on a larger support the
kernel can also include entries factoring through an unused label.
Choose d(F) using fixed
vertexwise linear complements to the cross radical. The preimage of
Aut(F) in the term unit group acts on d(F)+M¹. For Dynkin F its
vertex stabilizer consists of simultaneous scalars. Thus the
effective group is the image of (1+I)×(1+J), a unipotent group.
Its tangent at d(F) is Id(F)+d(F)J. Its stabilizer is smooth,
being a translate of the vector space of commuting radical pairs.
The same open-and-closed argument gives the exact test

    g(F) is covered  ⇔  M¹ = I d(F) + d(F) J.

On the exact support, when the first radical quotient is filled, the
radical filtration lemma identifies the outstanding classes with I d(F) J modulo
I d(F)+d(F)J. A single mixed product outside that sum certifies
a missing g(F) even when other choices of lift have not been tested.

Under integral coverage write T_F for the complement lift of F.
For compatible Dynkin indecomposables F,G, a nonzero map F→G is
a monomorphism or an epimorphism by [Happel–Ringel, §4.1](https://www.math.uni-bielefeld.de/~ringel/opus/tilted.pdf).
Its vertex matrices define a chain map T_F→T_G because the same
linear complements were used. In the mono case its negative term
is split injective, so each map T_F⁻→T_G⁺ extends from T_G⁻.
It represents zero in Hom_K(T_F,T_G[1]) by rigidity of T_G and
precomposition. In the epi case its positive term is split
surjective, and each such map lifts to T_F⁺. Postcomposition and
rigidity of T_F give the same conclusion. This exclusion of the
shifted Hom in the direction of the hereditary morphism holds
through all higher radical layers.

## Two quotient summands

Under integral coverage there are only finitely many indecomposable
presilting lifts over the additive closure of any two fixed summands
of one quotient presilting object. This includes Hom-incomparable
summands at arbitrary radical depth. To see this use one copy of
each summand to form the preimage algebra R above. Choose d to be a
blockwise lift. The relative space V is an R-bimodule by the two
term actions, and ω(a,b)=bd−da is a derivation from R to V killing
the summand idempotents. At any multiplicities take the corresponding
rectangular blocks of R and V. For (u,v) a unit pair the action on
a fibre entry ε is (vε+ω(u,v))u⁻¹. Thus the relative orbit problem
is exactly the additive matrix problem of a twisted derivation
system over the basic algebra R with two simple classes. Every size
has an open orbit by the open projection to the quotient orbit.
The algebra of endomorphisms in this system is precisely the algebra
of commuting pairs at the lift. Its homotopy kernel is nilpotent,
so its localness detects indecomposability upstairs. Now apply the
[rank-two finiteness theorem for twisted derivation systems](2026-11-11-152349-rank-two-grassmannian-finiteness-and-socle-halfspace-coverage.md),
Theorem 1. The same construction works over a fixed compatible
first-layer list using the preimage of its vertex endomorphisms and
V=M¹. In particular any unbounded E-finite lift problem must use at
least three distinct types over the chosen brick-finite quotient or
Dynkin first layer.
