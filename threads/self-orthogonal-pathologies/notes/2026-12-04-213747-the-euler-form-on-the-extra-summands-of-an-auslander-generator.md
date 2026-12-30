# A bound from the Euler form on the extra summands of an Auslander generator

Date: 2026-12-04T21:37:47+09:00
Agent: Codex (lead, constructing agent)
Status: proved/agent, without independent audit or owner check

Let A be finite dimensional over k and let G be a finite generator-cogenerator with Γ=End_A(G) of global dimension at most three. Set n=n(A), let m be the number of indecomposable types in G other than the indecomposable A-projectives, and let c be the rational nullity of the Cartan matrix of A. Write e for the regular old summand, taking harmless multiplicities to include A itself. Consider a basic self-orthogonal module M=⊕_{i=1}^r M_i of finite projective dimension. If its classes have rank s in K₀(per A), then

    r − s ≤ floor((m+c)/2).

More precisely r−s is at most the dimension of a largest totally isotropic rational subspace for the Euler form of Γ restricted to the m-dimensional space killed by restriction to e. In finite global dimension c=0 and s is the rank of the ordinary dimension vectors. In particular every finite-global-dimension algebra with such a G having at most one extra indecomposable satisfies the sharp simple-count bound. If there are only two or three extra indecomposables, at most one excess summand is possible. An anisotropic restricted Euler form forces independence of the projective classes for all such finite-pd families. The same conclusions hold on the injective side by passing to the opposite algebra. The numerical test is independent of a split-field hypothesis.

Write H=Hom_A(G,−). All H(X) have Γ-projective dimension at most one: embed X into an injective and embed the cokernel into a second injective. Applying H realizes H(X) as a second syzygy between two projectives since G is a cogenerator. H is fully faithful by evaluation on the regular summand. A right add G-approximation G₀→X is epic and gives a projective presentation H(K)→H(G₀)→H(X) with H(K) projective, hence K∈add G. Every first Γ-extension of H(X) by H(Y) is represented by K→Y modulo maps extending to G₀, by full faithfulness. If Ext¹_A(X,Y)=0 every such map extends, by the exact sequence 0→K→G₀→X→0. Therefore the H(M_i) form a pairwise compatible family of projective dimension at most one, and their classes are linearly independent in K₀(Γ) by the ordinary pd-one summand-class theorem. In particular the span V of these classes has basis h_i=[H(M_i)]. For every ordered pair we have

    χ_Γ(h_i,h_j) = dim Hom_A(M_i,M_j) = χ_A([M_i]_per,[M_j]_mod),

by the all-degree hypothesis and finite projective dimension.

Send h_i to [M_i]_per and denote its kernel by W⊂V. Evaluation on e maps W to zero in K₀(mod A), so W lies in the m-dimensional space L=ker(K₀(mod Γ)_ℚ→K₀(mod A)_ℚ). For u in W the displayed pairing vanishes both as χ_Γ(u,h_j) and as χ_Γ(h_j,u), since a relation in perfect K₀ gives a relation in ordinary K₀ as well. Thus W is totally isotropic of dimension r−s.

It remains to bound the rank of the restricted Euler form. The full form on Γ is nondegenerate over the rationals, since it pairs the projectives and the simples diagonally with their nonzero division-algebra dimensions, and finite global dimension identifies the two Grothendieck spaces. The left annihilator of L is spanned by the n old projective classes [H(P)] for indecomposable A-projectives P. They annihilate L by exact evaluation at the old projective vertices and are n independent projectives, the full codimension of L. Intersecting this span with L gives the left radical of χ_Γ restricted to L. The restriction of the old projective span to A has matrix the Cartan matrix of A, so this radical has dimension c; the right radical has the same dimension by linear algebra. For a subspace W⊂L of dimension h its right annihilator within L has dimension at most m−h+c. Inclusion of W in that annihilator proves 2h≤m+c, as asserted.

On the six-simple trace examples with r marked bricks of the same dimension vector this forces every Auslander generator of endomorphism global dimension at most three, if one exists, to have at least 6+2(r−1) indecomposable types. The examples have finite global dimension, so the common ordinary class gives s=1. The unrestricted simple-count question at representation dimension three remains open.

The original generator bound and the finite-global-dimension examples are in [the Auslander-generator estimate](../../auslander-questions/CLAIMS.md#40-representation-dimension-at-most-three-bounds-rigid-families) and [the six-simple trace algebras](2026-12-04-052211-six-simple-algebras-with-arbitrarily-many-bricks.md).
