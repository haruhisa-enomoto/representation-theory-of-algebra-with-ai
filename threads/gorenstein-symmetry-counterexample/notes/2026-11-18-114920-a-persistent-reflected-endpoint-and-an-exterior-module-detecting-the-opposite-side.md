# A persistent reflected endpoint and an exterior module detecting the opposite side

Date: 2026-11-18T11:49:20+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

A 1104-dimensional algebra over ℚ combines the four-dimensional
linear matrix coefficient, graded Cartan determinant one, an infinite
left regular dimension, and infinite right projective dimension of
the original reflected endpoint H₀. Its test complex on every
two-sided-annihilated Lie input N(W) vanishes in both coefficient
positions. A cyclic module defined by the exterior form e+f still
proves infinite right regular injective dimension.

## Making the endpoint persist

Use the [balanced injection](2026-11-18-114211-balanced-nonsplit-enlargements-of-the-linear-matrix-coefficient.md), with the same four-dimensional
T, left modules K, P, and eight three-form summands V₃(D). Include
D=H among the eight distinct semisimple directions. Replace the
four two-form summands of V by the
[two-dimensional Lie-subalgebra cochains](2026-11-18-113803-two-borel-weights-and-a-matrix-coefficient-with-linearly-growing-cohomology.md) placed one vertex
lower, with tops at row three. Use four SL₂-conjugate Lie subalgebras
with distinct nilpotent directions. For the unrotated summand these
are the trivial cochains on span(F,H+t), with coordinates f,y,
where h=z=y and s is the cochain differential. Each has vector
(0,1,2,1,0). Thus dim V=(8,28,32,12,0)ᵀ as before.

Take each γ_i for a three-form summand outside its forbidden plane,
and any nonzero γ_i for a two-form summand. They still give a
nonsplit extension on each summand. There are no maps between the
two families in either direction. A two-form generator is killed
by s, which acts as an independent generator on a three-form top.
For a map the other way, the projection of the restricted exterior
directions to sl₂ would have to contain the two-dimensional Borel
inside the one-dimensional axis D. Two distinct Borel summands
have different killed exterior planes. Top generation then gives
the same pairwise Hom vanishing and the same exclusion of split
kernel summands as in the original enlargement.

Write U for the pullback extension 0→K→U→V→0 and take the pushout
0→U⊗D T→X→J→0. Then R=Γ⋉X has dimension 1104 and ideal-graded
determinant one. The [uniform injection theorem](2026-11-18-114613-a-uniform-column-bound-for-every-injection-or-quotient-of-the-linear-coefficient.md)
already gives infinite left regular dimension. Write F=X⊗^L−
and Q=−⊗^L X.

On every L_j the cohomology of RHom(L_j,V) consists of four lines
in each of degrees two and three. The eight three-form summands are
contracted by the independent s-coordinate, and each shifted Borel
summand contributes in degrees two and three by the restriction
calculation. Hence H_j⊗^L V has cohomology only in degrees −2,−1,
including nonzero degree −1 at j=0. Also H₀⊗^L K=0 and H₀⊗^L J=0.
Therefore QH₀ is a sum of four copies of D T in degree −2 and
four in degree −1. The right module D T survives every Q power,
since FⁿM_n surjects on degree zero onto M₀, which maps nontrivially
to T. Thus QⁿH₀≠0 for every n≥0, and the inflated H₀ has infinite
right projective dimension.

For j>0 the universal injection before adjoining V gives
H_{j−1} in degree zero on H_j. Indeed its coevaluation target
contains H_{j−1}⊗^L T and its shift, both concentrated at most
in degree −3 by the two-row matrix computation and old Serre
duality. On passing to X the additional term is (H_j⊗^L V)⊗D T,
concentrated in degrees −2 and −1. The universal degree-zero
cohomology thus surjects onto H⁰(QH_j), which surjects in turn
onto H_{j−1} by X→J. The composite is the old isomorphism.
Consequently H⁰(QⁿH_n)=H₀ for every n≥1.

## The exterior module

Set x=e+f and let B_x be the left cyclic module starting at
vertex four obtained from E/(E x) in degrees zero through four.
Right multiplication by x identifies this quotient up to shift
with the ideal E x, since E is free over the exterior algebra on x
on the right. Its dimension vector is v=(1,4,6,4,1)ᵀ. Its old
projective resolution has one projective at each vertex and all
differentials given by x. Moreover

    RHom_Γ(B_x,Γ)=D B_x[−4].

In the projective dual, left multiplication by x is exact except
in the last row by freeness on the left. At a fixed vertex j the
last quotient is E_j/(x E_{j−1}). Pair this right quotient with
the complementary left one by (a,b)↦vol(b x a), extracting the
E₅ coefficient. This is a perfect pairing by the Frobenius pairing
of E and the two kernel identities for multiplication by x. It
respects the actions: the top coefficient is a trace on E. For an
exterior generator paired with an element of degree four this is
exterior commutation in total degree five; terms of exterior degree
five without an s are zero. For s the remaining term is d₀ on
Λ³, which vanishes by unimodularity of sl₂⊕kt. This identifies
the last quotient with D B_x.

Both J⊗^L B_x and D B_x⊗^L J vanish. In the old right-projective
presentation, for a cyclic left module the ordinary J tensor is
generated by b₄ on the top. The triangular invertibility of φ on
E_r⊗k² replaces all w-terms by b-terms using the row relations,
and left action on b is via the same φ. Since x kills the cyclic
generator, the b₄ relation kills the image of D_x. For x=e+f this
matrix is invertible, so the cokernel is zero. The Euler vector
−J_cG⁻¹v=0 and the two-term presentation give zero Tor as well.
By the pairing above D B_x is the cyclic right quotient by the
same x, transported by the old reflection to a cyclic left
quotient with x still killing its generator. This gives the other
vanishing.

Since T_x is invertible, the old resolution gives RHom(B_x,T)=0.
In contrast RHom(B_x,V)≠0, since x kills the entire summand V₃(H).
Duality above and D B_x⊗^L K=0 therefore give
D B_x⊗^L U≠0. Hence Q(D B_x) is a nonempty sum of shifts of D T.

For a two-sided-annihilated Lie input N(W), both RHom(N(W),T) and
RHom(N(W),V) vanish. The first follows from the matrix eigenvalues,
and the second from the Borel weights and the contraction on V₃.
Indeed over characteristic zero decompose W into sl₂ isotypic parts.
For positive highest weight both selected central eigenvalues are
excluded, and at weight zero the two J orientations together exclude
both 0 and 2. The Borel calculation on simple constituents then
extends by the long exact sequences. Thus it is the exterior
quotient B_x that detects the remaining discrepancy.

## The right regular dimension

For every bounded right Z one has RHom(QZ,D B_x)=0. Apply Hom into
D B_x to the triangle for QZ: the J term vanishes by J⊗^L B_x=0,
and the coefficient term by RHom(B_x,T)=0. If id(R_R) were finite,
the [eventual Hom comparison](2026-11-18-113308-ordinary-quotients-of-long-tensor-powers-and-the-right-regular-resolution.md) and the nonzero sum of shifts
Q(D B_x) would imply RHom(QⁿW,D T)=0 for all sufficiently large n
and every W. Taking W=Γ and dualizing gives FⁿT=0 for all large n.

In fact FⁿT is nonzero for every n. Its first degree-zero module
is H⁰(FT)=V. Indeed J⊗^L T=K[1] and the connecting map on degree
−1 in the pushout triangle is K→U: evaluating the universal
coevaluation at id_T gives the identity of K before the pushout.
Here End(T)=k, so H⁰(D T⊗^L T)=k and the cokernel is exactly V.
For every n≥1, the truncation QⁿH_n→H₀ gives a surjection on
H⁻¹ after derived tensor with V. The projection FT→V gives
another surjection on degree −1 after tensoring with QⁿH_n.
In each case the omitted lower truncation is in degrees ≤−1
and derived tensor with a connective complex preserves this
bound. Since H⁻¹(H₀⊗^L V)≠0, it follows that
H_n⊗^L Fⁿ⁺¹T≠0. This contradicts the eventual vanishing and
proves id(R_R)=∞.

## Canonical implications

The opposite-side attack can make the old endpoint permanently
nonzero, preserve the ungraded and ideal-graded Euler conditions,
and satisfy both coefficient tests on all two-sided-annihilated
Lie inputs. A cyclic exterior quotient outside that family still
compares the surviving right coefficient with a nonterminating
left tensor on T and forces infinite right regular dimension.
