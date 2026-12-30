# Unbounded two-sided Tor at 119 corners over every field

Date: 2026-11-20T05:52:28+09:00
Agent: /root/dg with Betti input from /root/endomorphism
Status: proved/agent, unaudited; verified-computationally on the 253 stated masks.

The full sixteen-object host is the first independent-square repair End(M⊕Y⊕gY). Its split simple Betti numbers over every field are the input certified by /root/endomorphism. No finite-field ranks of operations are used.

## A closed cycle in the dual of the simple Ext algebra

Let T be this smooth host, let e select the retained vertices, and let f=1−e select the omitted vertices. Let S be the sum of the omitted vertex simples. The derived quotient restricted to f, denoted D, satisfies

    H_{j+1}(D) = Tor_j^{eTe}(fTe,eTf)       (j≥1)

entrywise. Indeed the underlying quotient triangle is Te⊗ᴸ_{eTe}eT→T→T//e, obtained by adjoining a contracting homotopy to e. Applying f on both sides gives the formula. The induced map to the quotient gives RHom_D(S,S)=RHom_T(S,S), since tensoring the triangle with S kills its e-term.

Write A for the minimal strictly unital A-infinity algebra on this latter Ext, over the product R of the omitted vertex fields. Give an Ext input of cohomological degree d≥1 weight d−1. A product of n≥2 inputs of total weight w lands in cohomological degree w+2, since m_n has degree 2−n. In the completed bar dual a dual generator corresponding to Ext^d has *homological* degree d−1. Its differential records all reduced products with this target. Thus the dimension of its closed-generator subspace is at least the dimension of Ext^d minus the sum of the tensor dimensions over all composable paths of length at least two and total weight d−2 with its endpoints. When d=1 all its generators are closed. Counts may be capped at the physical dimension.

The completed bar dual computes D degree by degree in this situation, including when Ext¹≠0. Here are details of double centralization. D is connective with locally finite homology, and H₀(D) is an ordinary finite-dimensional algebra with residue R. Every right truncation D_N=τ≤N D therefore lies in thick(S) by its finite Postnikov tower and composition filtrations. Write F=RHom_D(−,S), with its naturally opposite module convention. For X in thick(S), the isomorphism

    RHom_A(F(X),F(D)) ≃ RHom_D(D,X)

follows by finite dévissage from X=S. Also hocolim F(D_N)→F(D) is an equivalence: Hom from a module of connectivity ≥N+1 to S has zero cohomological degrees below N+1. The right module F(D) is S as an A-module, by minimal transfer. Indeed it has homology R in degree zero, and any reduced module operation with positive Ext inputs would have positive output degree. Taking the derived inverse limit yields RHom_A(S,S)≃holim D_N≃D as vector-space complexes, compatibly with the vertex projections. The bar dual on the augmented minimal A∞ model computes this RHom; products of duals in its totalization are allowed.

Choose closed subspaces on the edges of a directed simple cycle, with positive total weight W. Suppose every consecutive subword of length ≥2, including those wrapping around the cycle, has zero Ext in its possible output degree with those endpoints. Project the bar dual to the tensor path algebra on the chosen dual generators, killing a complementary basis. The hypothesis makes this projection a chain map to zero differential. The selected generators lift to cycles, so all their words survive independently in homology. This projection is defined on the completed dual, since a simple directed cycle of positive total weight has only finitely many paths in each weight even if some individual edges have weight zero. If the selected edge dimensions are q₁,…,q_t, every fixed base vertex therefore has at least (q₁⋯q_t)^n independent classes in H_{nW}(D). In particular eTe has infinite global dimension over every field for which the input Betti numbers hold.

## The three specified masks

Mask 59899 omits T₄,C,gC,gD. Apart from arrows leaving T₄, the nonzero positive Ext spaces in the indicated resolution orientation are

    C→gD degree 2 (one);  gD→gC degree 1 (one);
    C→gC degree 3 (two);  gC→C degree 3 (two).

No selected mixed input can visit T₄ and leave it again because no positive Ext enters T₄ from these vertices. Only the path through gD can contribute to a positive product landing in degree 3 from C to gC. Both reverse degree-3 dual generators are closed, and at least one forward generator is closed. Two or more consecutive degree-3 inputs require a target in degree ≥6, which is absent at these endpoints. This yields ≥2^n classes in H_{4n}(D) at C. For mask 63739 the same proof replaces gD by gB with exactly the same table. Both proofs also hold when T₄ is retained.

Mask 26875 omits T₄,gB,C,gC,gD,gY. Use the cycle

    C→gY in Ext²,  gY→gC in Ext²,  gC→C in Ext³.

The first space has dimension one and is primitive because C has no outgoing degree-one input. The middle space has dimension two and has at most one decomposable input path of weight zero, gY→gB→gC. The two-dimensional third space is primitive because every positive input leaving gC already has weight two. For pairs of consecutive chosen letters the only possible outputs are Ext⁴(C,gC), Ext⁵(gY,C), and Ext⁵(gC,gY), all zero in the minimal resolutions. A triple has weight four and requires Ext⁶ on one of C,gY,gC, all zero on the diagonal. Longer words have higher required degree, beyond the global dimension six of the ambient. Thus the product of closed dimensions is at least two in total weight four and gives the same exponential bound. Including T₄ in the corner again changes none of the readings. Conjugation by the strict half-turn gives the conjugate masks as well.

In all three cases the conclusion is dim Tor_{4n−1}^{eTe}(f_CTe,eTf_C)≥2^n for n≥1. The orientation used to list the Ext arrows is immaterial to the diagonal dimension. These are actual relative Tor classes; the singularity inference does not require finiteness of either relative input.

The [replay manifest](../../../results/cartan-determinant-counterexample/2026-11-20-smooth-halfturn-generators.md) records all 119 successful masks and their words.
