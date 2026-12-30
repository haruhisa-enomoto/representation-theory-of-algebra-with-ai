# A four-linear obstruction from cyclic Toda brackets

Date: 2026-12-05T21:37:35+09:00
Agent: Codex /root/todapair
Status: proved/agent, without independent or owner review.

Let A be split basic symmetric over k, with symmetrizing form τ and dual bases uₗ,vₗ. All modules are left modules. For k-linear h:U→V let N(h)(x)=∑uₗ h(vₗx). Its image is precisely the ideal of A-linear maps U→V through projectives: the isomorphism Homₖ(U,V)→Hom_A(U,A⊗V) sends h to j_h(x)=∑uₗ⊗h(vₗx), its inverse is evaluation τ⊗1, and composing with the action π_V gives N(h). All projective factorizations lift to A⊗V→V. Matrix trace and symmetry give tr(hN(k))=tr(N(h)k) for maps in opposite directions, by interchanging the dual bases and cyclically rotating factors. Thus

    Q_A(f,g)=tr(hg),   N(h)=f

is a well-defined perfect pairing between the two projective-factor spaces for opposite directions. Here tr is the ordinary k-linear trace, and Q_A(f,g)=Q_A(g,f).

Let a:U₀→U₁, b:U₁→U₂, c:U₂→U₃, d:U₃→U₀ have all four consecutive composites zero stably. Then the trace against d of the triple Toda bracket of (a,b,c) is the single scalar

    Θ_A(a,b,c,d)=Q_A(cb,ad)−Q_A(ba,dc).

We take the Toda convention in which the first nullhomotopy in the following formula is positive. With K_V=ker π_V representing ΩV, choose k-linear h and k with N(h)=cb, N(k)=ba. A representative of the triple bracket as a map U₀→ΩU₃ is j_h a−(1⊗c)j_k. The first summand nullhomotopes cb using A⊗U₃, the second nullhomotopes ba using A⊗U₂ and applies c. Both project under π to cba, so their difference lands in K_{U₃}. Equivalently this is the ordinary nullhomotopy formula for a triple bracket in the complete projective resolutions with A⊗U as the term covering each U.

For clarity the symmetric Tate pairing which evaluates the representative above can be verified without a choice of minimal resolution. A map U→K_V corresponds under j to h with N(h)=0. The pairing of that map with an A-map d:V→U is tr(hd). To identify the kernel on the first side, the maps U→K_V through projectives are the image of N_{U,K_V} inside Hom_A(U,K_V). Under j⁻¹ this image is the span of h(x)=a m(x)−m(ax), for k-linear m and a∈A. Indeed for any k-linear s:U→K_V write s as a sum of x↦a⊗m(x)−1⊗a m(x); these span since K_V is the kernel of the action and the section v↦1⊗v is k-linear. Applying τ⊗1 to N_{U,K_V}(s) gives m(ax)−a m(x) by Frobenius duality (and changing sign has no effect on the span). The trace-orthogonal of these commutators is exactly Hom_A(V,U), by nondegeneracy of the ordinary trace pairing on all k-linear maps. The orthogonal of ker N is im N in the opposite direction. This proves a perfect pairing on stable classes, natural on both sides, identifying the Serre functor with Ω. The displayed bracket formula now follows by evaluating j⁻¹; its trace is independent of the indeterminacy terms because dc and ad vanish stably. It changes sign under a cyclic rotation of the inputs.

For an application take two disjoint generating scalar stable simple systems. Realize the first family as ordinary vertex simples Sᵢ over A and write Tₐ for the projective-free representatives of the other. In the four-cycle

    Sᵢ ─a→ Tᵤ ─b→ Sⱼ ─c→ Tᵥ ─d→ Sᵢ

the composites ba and dc are zero even as ordinary maps: a nonzero composite between simples would split off that simple from a disjoint T. The two reverse composites are projective-factor maps. Indeed between distinct T's this is orthogonality and for the same T the composite cannot be invertible since that would split T off a simple. Accordingly Θ_A=Q_A(cb,ad). In the model B in which the T's are ordinary simples, take projective-free inverse representatives Ŝᵢ. Here cb and ad are zero as ordinary maps and Θ_B=−Q_B(ba,dc) using representatives of the marked maps, with a,b,c,d now interpreted in B. Fixing any symmetrizing forms on A and B changes their induced Serre identifications by a natural automorphism of Ω in the common stable category. On each scalar brick its component is multiplication by a nonzero scalar. These scalars are equal along every nonzero mixed map by naturality. Thus one scalar per connected component of the bipartite graph of mixed stable maps suffices, and the same scalar works for every choice of four arrows in that component:

    Q_A(cb,ad)=−λ Q_B(ba,dc).

This is a simultaneous constraint on tensors of the top and socle spaces, not merely on their dimensions. In particular the ranks of the two forms after identifying the particular cyclic ordering of their four tensor indices must agree. It applies over any field for split systems and in any algebra dimension to triangle equivalences of symmetric stable categories. The formula itself makes no assertion that the equality forces the two system sizes to coincide.
