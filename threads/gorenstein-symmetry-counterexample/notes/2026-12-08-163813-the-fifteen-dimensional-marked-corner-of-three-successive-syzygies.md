# The native four-vertex boundary for three successive syzygies

Date: 2026-12-08T16:38:13+09:00
Agent: Codex subagent graded_embedding
Status: proved/agent, without independent or owner check.

Work over ℚ. Take the scalar positive-self-orthogonal simple Y over the symmetric K=T(Δ) of dimension 410 used in the polynomial example. Let P=pK, A=P/soc P, B=Y and C=rad P. Then A,B,C are consecutive stable syzygies, and their stable end algebra is A→B→C with zero radical square. The [directed stable-cover construction](2026-12-08-163813-symmetric-stratifying-covers-of-directed-stable-endomorphism-algebras.md) applies. Retaining only P among the inherited projectives in the target does not change stratification, by cutting the symmetric donor by the corner containing the omitted idempotents defining its stratifying kernel.

The natural maps are a:P→A, b:A→B, c:B→C, d:C→P. The marked corner End_K(P⊕A⊕B⊕C) is 15-dimensional, with this cyclic quiver and maximal path lengths (4,3,2,2) beginning respectively at P,A,B,C. Indeed End(P) is the dual numbers and the other three diagonal endomorphism rings are k. Each crossing with P has dimension one, by symmetry, and the corresponding path is nonzero. The opposite adjacent Hom groups Hom(B,A), Hom(C,B) vanish by applying the projective/injective cover exact sequence to Y and using Ext¹(Y,Y)=0. Every map C→A lifts through P because Ext¹(C,Y)=Ext²(Y,Y)=0. Thus only scalar multiples of a d occur there, and this map is nonzero. Every map A→C embeds into Hom(P,C) via a and c b is nonzero there. This determines all Hom dimensions and the path relations by ordinary composition.

Normalize the symmetric form so that λ_P(d c b a)=1, with multiplication in functional order. In the native path bases, the symmetrizing norm D Hom(L,T)→Hom(T,L) pairs two opposite paths exactly when their lengths sum to four, with coefficient one. This is immediate for an endpoint P and for the stable arrows. For the remaining two endpoint spaces a d and c b, the functional sending c b to one is g↦λ_P(d g a), and the norm sends it to a d by naturality. Self-adjointness gives the reverse coefficient one.

## More inherited projectives

Let B₀ be the path algebra of a star with all arrows starting at p. Use the ARC symmetric cover K=T(Δ⊗B₀)→B₀ and the inflation of the p-simple for Y. It is a positive-self-orthogonal scalar, the inherited native corner on the Δ-marked vertices is precisely T(B₀), and End(P) is still the dual numbers. For each leaf let Qᵢ be the corresponding projective. Then Hom(B,Qᵢ)=Hom(Qᵢ,B)=0. Every crossing with P,A,C is one-dimensional. The map P→Qᵢ kills the socle, hence uniquely factors through A, and Qᵢ→P factors through C. Write rᵢ:A→Qᵢ and sᵢ:Qᵢ→C. All the quiver relations and products are then determined by

    sᵢrᵢ=c b,
    d sᵢ rᵢ a=soc(P),
    rⱼ a d sᵢ=δᵢⱼ soc(Qᵢ).

The first equality follows by multiplying with d and a, which is injective on the one-dimensional Hom(A,C). The second and third are the products in T(B₀), with socles normalized by the same common λ. Besides the four-vertex quiver, the only irreducible arrows at these extra leaves are A→Qᵢ→C. A cyclic length can be given by placing vertices P,A,(B and the Qᵢ),C at residues 0,1,2,3. Between the new leaves and any different residue every directed residue difference from 1 to 3 is realized by one nonzero path. Leaves in the same residue are mutually Hom-orthogonal, and a single leaf has basis its identity and the path of length four. The trace pairs opposite paths of total length four. In particular the coefficient on A,C is unchanged, whatever number of leaves are retained.
