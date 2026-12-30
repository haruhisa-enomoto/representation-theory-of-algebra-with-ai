# No choice of back products resolves the thin five-site Morita context

Date: 2026-12-03T08:22:37+09:00
Agent: /root/dg

Status: proved/agent, in every characteristic. In the notation of [the context construction](2026-12-03-082237-nonzero-products-through-an-exchanged-pair-and-a-33-dimensional-form.md), keep the exchanged R, the fixed quotient D with relations ac=bd=0, and the boundary modules M_i=U_i, N_i=(U_{1−i}*)^r with trivial rad R action. Here U₀ has a=d=1 and U₁=gU₀ has b=c=1. Let the two orientations be identified by the canonical strict branch exchange. Allow any fixed corner F with F/fAeAf=D, including a nonsplit extension, and allow any back products through R and their resulting mixed kernels. No finite-dimensional A with these data has finite global dimension. The proof applies even when F has infinite global dimension and the Cartan entries at fixed sites change. In particular at r=2 it excludes every such repair of the signed five-site example.

Indeed put I=fAeAf, T=N⊗_R M and K=ker(T→I). Both boundary modules have trivial rad R action, so I acts trivially on them by associativity and I²=0. The actions on T and K factor through D on both sides. The low derived-quotient sequence gives K=H₁(A//e). Since D has finite global dimension, the [one-mark comparison](2026-12-03-082237-hereditary-quotients-opposite-two-exchanged-vertices.md) gives three necessary conditions:

    HH₀(D,K)=0,     dim HH₀(D,{}gK)_g=r,     HH₁(D,{}gK)_g=0.

We show that they force K=T. This conclusion uses no restriction on the extension class of F or on the higher multiplications in A//e. The zero-back-product obstruction then contradicts finite global dimension.

Let W=k^r. The two summands of

    T=(U₁*⊗U₀)^r ⊕ (U₀*⊗U₁)^r

give T_ij=W⊕W at every i,j of D. Write these coordinates as + and −, interchanged by g. In the plus summand left multiplication follows b,c and right multiplication follows a,d. In the minus summand left multiplication follows a,d and right multiplication follows b,c. Each nonzero arrow action is the identity from its one active coordinate to the same coordinate in the next space and kills the other coordinate. Let L_ij⊂W be the projection of K_ij⊂W⊕W on either coordinate; both projections agree. Let C_ij⊂W be the intersection with either single coordinate axis, identified with W; the two intersections also agree. Thus C_ij⊂L_ij. We impose no splitting on K_ij as a sum of the two constituents.

For ordinary or twisted coefficients the degree-zero chain space of the small bimodule resolution of D is K₁₁⊕K₂₂⊕K₃₃. The degree-one space has two copies of K₂₁, labelled a,b, and two copies of K₃₂, labelled c,d. Degree two has two copies of K₃₁ labelled ac,bd. The arrow differential sends a coefficient to its right product minus its left product. Twisting the left action first applies g to the arrow there. The relation differential for xy sends w to its left product by y in slot x and its right product by x in slot y; the left factor is g(y) in the twisted version. These are the ordinary two faces of each quadratic relation; the formulas work in characteristic two as well. The exact bimodule resolution has no further terms because the relation paths have no overlaps.

In the twisted complex the arrow a reads only the plus coordinate of its input and maps it identically with opposite signs at the sites 11 and 22. The arrow b reads only the minus coordinate and does the same there. At sites 22 and 33, c reads minus while d reads plus. In particular, vanishing at the end sites 11 and 33 already forces each arrow's active coordinate to vanish separately. The twisted degree-one kernel consists of the four slots

    a: − coordinate C₂₁,    b: + coordinate C₂₁,
    c: + coordinate C₃₂,    d: − coordinate C₃₂.

Here the signs on coordinate names indicate the two constituent summands, not signs of the differential. The twisted ac relation maps (x₊,x₋)∈K₃₁ to (x₋,x₊) in the slots a,c, since left multiplication by g(c)=d selects minus and right multiplication by a selects plus. The bd relation gives the translate in the disjoint slots b,d. Thus twisted HH₁ is the direct sum of a space and its exchanged mate. The first space is (C₂₁⊕C₃₂)/{(x₋,x₊):x∈K₃₁}. The coinvariants identify with one copy in every characteristic. Their necessary vanishing implies K₃₁=C₃₂⊕C₂₁ with the two indicated axes. Since K₃₁ is stable under swap, C₂₁=C₃₂=:C, and K₃₁=C⊕C.

Use ordinary surjectivity of the arrow differential next. Its projection onto each diagonal site and the distinct arrow coordinates give

    K₁₁=L₂₁⊕L₂₁,      K₃₃=L₃₂⊕L₃₂,
    K₂₂=(L₂₁+L₃₂)⊕(L₂₁+L₃₂).

The arrow a joins the minus coordinate at 11 to the plus coordinate at 22. The arrow c joins the plus coordinate at 22 to the minus coordinate at 33. The other two arrows affect only the complementary three coordinates. Thus on the first three coordinates the ordinary differential is

    ((u,v),(x,y)) ↦ (−v, u−x, y),       (u,v)∈K₂₁, (x,y)∈K₃₂.

To produce an arbitrary pure middle coordinate with both end coordinates zero requires v=y=0. The attainable middle coordinates consequently lie in C₂₁+C₃₂=C. Surjectivity gives L₂₁+L₃₂=C. Each L contains its single-axis subspace C, so both equal C. It follows that K₂₁=K₃₂=C⊕C and all three diagonal spaces are also C⊕C.

Finally, the twisted arrow differential on these sites identifies each of the three copies of C along its own sign, by the identity-difference maps already calculated. Hence HH₀(D,{}gK) is C⊕C with g interchanging the factors. Its coinvariant dimension is dim C, which must equal r. This forces C=W and K₃₁=W⊕W. The entire bimodule T is generated at its (3,1) Peirce entry: apply the unique active left and right path to each single coordinate from that entry, reaching every (i,j) independently for each of + and −. Therefore K=T, as required.

The scope here is the given thin modules and their r copies, with the indicated strict linear exchange. Other boundary modules over D or nontrivial actions of rad R on the boundaries change the coefficient presentation used in the proof.

## Arbitrary multiplicities on the two thin boundaries

The exclusion in fact allows M_i=U_i^p and N_i=(U_{1−i}*)^q for arbitrary p,q. Put d=pq, which is at least r by the necessary surjectivity onto all old crossing arrows. The two constituent spaces of T now have common multiplicity W=k^d, with coordinates paired by the branch swap as above. All the grid-complex calculations go through unchanged until the last step: they give dim C=r, and K₃₁=C⊕C. Propagation from (3,1) shows that K contains the full two-constituent sub-bimodule with multiplicity C at each position. On every diagonal and lower-triangular entry it equals this sub-bimodule, by the calculations of K₁₁,K₂₂,K₃₃,K₂₁,K₃₂,K₃₁ above. Modulo that sub-bimodule, let α,β,γ be its three possibly nonzero entry dimensions at (1,2),(2,3),(1,3), respectively. The two possible arrows from each predecessor to (1,3) project onto the two coordinate axes independently. Their images together have dimension at least that of the source subspace, even for a mixed subspace in the quotient W/C⊕W/C. Hence γ≥max(α,β).

The Cartan matrix of F is U+2(d−r)11ᵀ, where U is the upper unitriangular C_D after subtracting α,β,γ in its (1,2),(2,3),(1,3) entries. Direct inversion gives

    h=1ᵀU⁻¹1=(α−1)(β−1)+γ≥1.

Indeed if one of α,β is zero the stated bound on γ suffices, and if both are at least one then γ≥1. In the full orbit-sum matrix, the moving scalar is 1+r and the two rectangular directions have entries p on each fixed site and 2q in reverse (or 2p and q with the dual orbit-sum convention). Thus its determinant is

    (1+r)(1+2(d−r)h)−2d h = 1+r+2r(d−r−1)h.

This follows from the rank-one determinant formula without inverting the rank-one update. The difference eigenvalue of the full Cartan is 1−r, so a positive integer r other than two already violates unimodularity. For r=2 and d≥3 the invariant determinant is at least three, also impossible. In the sole remaining case d=r=2 the previous proof forces all back products to vanish. Thus there is no finite-global-dimension construction with these paired thin boundary types at any multiplicity, including with arbitrary nonsplit singular fixed corners.
