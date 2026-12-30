# Stability defect and indecomposable kernels of actual attachments

Date: 2026-11-18T12:51:43+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

Let H be the path algebra of a finite acyclic quiver. Let L be a geometrically King-stable H-module for an integral weight θ, using θ(L)=0 and θ(A)<0 for every nonzero proper submodule A of L. Work on geometric fibres. Write d=dim L and c=max_w Σ_{a:v→w} dim L_v. The stability and dimension data persist on a dense open of an arithmetic model, since existence of a submodule of any of the finitely many offending dimension vectors is a closed condition by properness of the ordinary quiver Grassmannian.

## A uniform linear stability estimate

For every submodule K⊆Lⁿ with Hom_H(L,K)=0, one has

    dim K ≤ d(1+cd) (−θ(K)).

Dually dim Q is bounded by a constant times θ(Q) for every quotient Q of a power of L with Hom_H(Q,L)=0. Both estimates are independent of n and of the field. Every submodule of a power has nonpositive weight, and every quotient has nonnegative weight.

Indeed, filter K by its intersections with the first j copies of L. Each factor identifies with a submodule A_j⊆L by projection to the j-th coordinate. There are at most −θ(K) nonzero proper factors. Let a be the number of full factors A_j=L. Projecting K to the coordinates of all these full factors gives a surjection to Lᵃ. At each vertex prescribe the last such coordinate first, using its surjective projection from the indicated filtration term, then correct the earlier selected coordinates using their preceding terms. Its kernel B has total dimension the sum of the dimensions of the proper factors, at most d(−θ(K)). Since Hom(L,K)=0, the boundary map from Hom(L,Lᵃ) to Ext¹(L,B) is injective. Stability gives End(L)=k. The hereditary arrow complex gives dim Ext¹(L,B)≤c dim B. Now dim K=ad+dim B yields the estimate. Apply the same proof to the dual quiver and weight for quotients.

## Two successive maps that obstruct an actual witness

Consider a failing bicompact pair in the [full stable one-point test](2026-11-18-122310-one-point-extensions-by-faithful-stable-hereditary-bricks.md). On a closed fibre let (V,Y,f) be a nonzero finite witness and choose an indecomposable decomposition of Y. In each summand Y_j let P_j be the actual image of V in Hom_H(L,Y_j) from f, and set s_j=dim P_j. Choosing a basis gives a map g_j:L^{s_j}→Y_j whose coordinates are linearly independent. Write K_j=ker g_j, T_j=im g_j. For an indecomposable summand D of K_j the coordinates of its embedding into L^{s_j} span a space P'_D⊆Hom_H(D,L). Choosing a basis of these coordinates gives an injection i_D:D→L^{h_D}, h_D=dim P'_D.

For every b, on a single dense arithmetic open, each such witness has a summand Y_j and a summand D of its K_j with

    s_j>b,            dim Ext¹(L,Y_j)>b,
    h_D>b,            dim Ext¹(D,L)>b,
    Ext¹(D,Y_j)≠0,    Ext¹(D,L^{h_D}/i_D(D))≠0.

Both Y_j and D are wild regular in the universal connected wild test. The quantity −θ(D), and hence θ(T_j), exceeds any prescribed bound after a further localization. Thus large actual coefficient rank, large hereditary extension spaces on both sides of L, and positive stability defects in the image occur even after choosing separate indecomposable decompositions of Y and of each K_j. A uniform bound on the largest positive θ-weight of a submodule of every old summand of some witness suffices for lifting on arbitrarily small dense opens.

Here is the simultaneous lifting argument. For an H-map g:X→Y with kernel K and image T, the cokernel of pullback Ext¹(Y,Y)→Ext¹(X,Y) is canonically Ext¹(K,Y). In fact heredity first gives a surjection Ext¹(Y,Y)→Ext¹(T,Y) and then the right-exact sequence Ext¹(T,Y)→Ext¹(X,Y)→Ext¹(K,Y)→0. For variable Y and g with X fixed in a family, the cokernel of the relative arrow Jacobian is the same, by the commutativity equations on g. This gives smoothness at the stated point when Ext¹(K,Y)=0, also relative to a parameter space for X. Dually the Jacobian for a variable D mapping into the fixed L^{h_D} along i_D has cokernel Ext¹(D,L^{h_D}/i_D(D)). These are the pullback and pushforward criteria of the [hereditary attachment argument](2026-11-18-124757-attachment-rank-and-deformation-obstructions-on-closed-fibres.md).

For a single constituent D the diagram of its coordinate maps into L can be put in a flat family through the closed point if h_D≤b, if dim Ext¹(D,L)≤b, or if the last Jacobian cokernel for i_D vanishes. Use the bounded attachment and bounded Ext construction on the opposite quiver with fixed coefficient DL and variable DₖD, where Dₖ is field duality; in this sentence DL denotes DₖL. Alternatively h_D≤b directly bounds dim D by bd since i_D is injective. The Jacobian case uses the smooth relative family of D and its basis maps. Free scalar combinations of the basis maps recover the given coordinates in L^{s_j}.

For a fixed j put in G the sum of all constituents of K_j admitting one of these three constructions, and let K' be the sum of the rest. The product of their flat families maps G to L^{s_j}; impose the open condition of injectivity. Quotienting there gives a varying H-module X=L^{s_j}/G on vector bundles. The actual g_j factors as X→Y_j with kernel isomorphic to K'. If all summands of K' have Ext¹(D,Y_j)=0, then Ext¹(K',Y_j)=0. The relative Jacobian just proved gives a smooth family of Y_j and that map over the flat parameters for X. It contains the given diagram, and composition with the quotient recovers an attachment. If s_j≤b or dim Ext¹(L,Y_j)≤b there is already a flat family through the outer attachment by the first bounded construction, regardless of its kernel.

If these routes worked for every j, the product with the free coefficients V→P_j would contain the closed-fibre witness and would be flat and locally of finite presentation over the arithmetic base. The two ordinary Hom vanishings are open there, yielding a generic finite witness. This contradicts the assumed bicompact failure. All bounded trace and common-kernel parameter spaces used here came from the fixed L or its dual and b; all Jacobian conditions used open smooth loci in the actual dimensions. This proves the four large ranks and the two extension conditions on the same Y_j,D. The orientations of regular separation exclude transjective Y_j using maps from L and to τL, and exclude transjective D by the dual argument.

The independent coordinates of g_j imply Hom(L,K_j)=0. Each summand D therefore satisfies the stability estimate. As h_D≤d dim D, h_D>b forces −θ(D)>b/[d²(1+cd)]. The other summands of K_j have nonpositive weight, so θ(T_j)=−θ(K_j)≥−θ(D). The bound on weights of submodules of Y_j excludes precisely this possibility since T_j⊆Y_j.

## Submodules with indecomposable kernel and quotient

There is also a criterion for lifting arbitrary submodules of powers of a fixed stable L. At a geometric point of an arithmetic base say a diagram K↪Lⁿ admits a flat family if it is a fibre of a family of such inclusions with vertexwise locally free quotient, over a scheme flat and locally of finite presentation over that base near the point. Vertex bases are free to vary.

If some diagram admits no flat family at this fibre, there is one

    0 → K → Lⁿ → Q → 0

with both K and Q indecomposable, Hom(L,K)=Hom(Q,L)=0, and Ext¹(K,Q)≠0. On successively smaller dense opens in any spread, possible n and both absolute θ-weights for such obstructions exceed any fixed bound. Conversely flat families for all these reduced indecomposable diagrams at a closed point are sufficient for every diagram K↪Lⁿ there.

To see this, choose a diagram admitting no flat family with d₀=−θ(K)=θ(Q) smallest, and with n smallest at that weight. A nonzero map L→K would give a scalar line copy of L in Lⁿ because End(L)=k. Splitting it off the middle and K gives a smaller diagram at the same weight. Dually a nonzero map Q→L splits off a copy from the quotient and middle. Adding the split copy to a flat family and allowing changes of multiplicity basis would recover the original point. Hence both indicated Hom spaces vanish and d₀>0. If K had several summands, each would have strictly negative θ by the estimate. For every single summand with its given embedding into the same Lⁿ, the positive defect is smaller. Take their flat families, combine their maps and impose injectivity openly to recover the original diagram. This contradiction proves indecomposability of K. Decomposing Q works with positive θ and simultaneous surjectivity instead. If Ext¹(K,Q)=0, the Jacobian of the variable injection K→Lⁿ is onto by the dual calculation above, again furnishing a smooth family. This proves the criterion.

Uniformly bounded n gives only finitely many quiver Grassmannians, which are flat on a single dense open by generic flatness. A uniform defect bound also bounds n in a reduced diagram: the estimate bounds dim K, and the n coordinate maps K→L are linearly independent because Hom(Q,L)=0. Hence n≤d dim K. This gives the assertion about bounds on shrinking opens. In particular, liftability of the indecomposable diagrams on a fibre suffices to lift all the actual attachments on that fibre. For each j lift its kernel in L^{s_j}, form the quotient T_j, and extend its hereditary arrow matrices freely to the prescribed Y_j containing T_j, with free source coefficients. The reduced incidence criterion concerns all submodules. The preceding result on the nested pair Y_j,D uses the actual Hom-orthogonal witness and gives the stronger witness-specific constraints.
