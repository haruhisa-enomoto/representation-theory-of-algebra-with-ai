# Two cubic rows pair the second homology and return eight field classes in degree one

Date: 2026-11-18T15:05:58+09:00
Agent: Codex /root
Status: proved/agent. Independent mathematical audit and owner check are deferred.

A 12984-dimensional ordinary rational algebra preserves the bottom comparison on a mixed terminal receiver and pairs its two original degree-two classes with its two added classes. On degree two both field projections are isomorphisms and the original images survive the signed quotient. Its graded Cartan determinant is one, the signed product has a nonzero two-extension and the first three receiver cohomology groups vanish. Eight independent field classes at the preceding degree have zero structural map. The field simple recurs and both ordinary regular injective dimensions are infinite.

## Right modules for the two weight coordinates

Use [the 44-dimensional coefficient B and terminal extension P](2026-11-18-150524-a-noncyclic-right-coefficient-preserves-the-ordinary-comparison-on-two-lowering-points.md), including G_i,r,c₁,c₂,λ=20 and D=H+E. Write Y_P=J⊗^L P, W=M₀⊕M₄, J_L=J⊗L and Z=H₁(Y_P). For σ=2,4 let N_σ have one generator p_σ at one and relations

    p_σ r=0,       p_σ (c₂+σ c₁/(−4−λ))=0.

Its vector is (0,1,4,6,3), with resolution G₄→G₃→G₂⊕G₄→G₁. The first relation is the truncated r strand and the terminal cubic is independent modulo that strand. On a point of scalar t≠λ the remaining operator after contraction is

    D + σ (t−λ)/(−4−λ).

On M₁,M₅ and F its scalar term is respectively 7σ/8, 25σ/24 and 17σ/24, none an integer. On M₀ it is 5σ/6. The respective tensors are zero. Since r acts acyclically on L and its endpoints vanish, N_σ⊗^L L=N_σ⊗^L P=0. On M₄ the operator is D+σ, with a single kernel and a single cokernel. On J_L the same r contraction as for B gives just (J_L)₄[1] in homology.

The projection to the terminal cubic in the resolution identifies H₂(N_σ⊗^L J⊗^L(M₁⊕M₅)) with the weight −σ eigenline of D in V₄. Its connecting map to (J_L)₄ is Δ₄ on this line. The eigenvector is a multiple of x^((4−σ)/2)(y−x/2)^((4+σ)/2) and has nonzero x⁴ coefficient. Thus Δ₄ detects it. The exact sequence now gives H₂(N_σ⊗^L Y_P)=0 and dimensions 1,5 in degrees zero and one. Indeed on W⊕W[1] the dimensions are 1,2,1, and the connecting map into the four-dimensional (J_L)₄ has rank one.

Put N=N₂⊕N₄. Define a right map κ:G₄→N by sending its generator to (p₂c₁,p₄c₁). The resulting map Z₄→H₁(N⊗^L Y_P) is injective on the span of (0,p₋₂),(0,p₋₄). Project to J⊗^L(M₁⊕M₅) and then to its W[1] summand. There the two components of κ are multiplication by the common nonzero scalar ±(−4−λ) followed by projection to the two cokernels of D+σ on V₄. The weight −4 functional of D extracts the y⁴ coordinate, and its weight −2 functional is nonzero on xy³ and zero on all higher monomials. They are independent on this plane.

## An extension coupling the four degree-two classes

Put C_*=R₀⊕B. In the projective resolution of C_* choose the coordinate on the two G₄ relations of R₀ that extracts k₊. Subtract the coordinate on the second terminal relation of B. These functionals define a chain map to G₄[1], since none of the higher differentials hits a selected relation. Compose with κ[1] and form the ordinary extension N→C→C_* with that Ext¹ class. Equivalently the selected relation columns in a presentation acquire the indicated entries in N. Write g,q for the two quotient projections. They jointly surject and C e₀→C_* e₀ is an isomorphism. The extension is nonsplit by the following connecting calculation.

The group H₂(C_*⊗^L Y_P) consists of an original pair
k₊⊗yp−k₋⊗xp with p∈span(xy²,y³), and an added pair with second terminal coordinate v₂∈span(p₋₂,p₋₄). The connecting map into H₁(N⊗^L Y_P) is literally

    (p,v₂) ↦ κ(yp−v₂).

In fact the intermediate projection is a chain map to the projective G₄[1] before tensoring. Thus this subtraction takes place inside Z₄ itself, including before passage to the two point quotients. The incoming H₂ of N is zero, and y·span(xy²,y³)=span(p₋₂,p₋₄). Consequently H₂(C⊗^L Y_P) is precisely the graph v₂=yp. Both g and q induce isomorphisms in that degree. In degree one the ten-dimensional H₁(N⊗^L Y_P) maps into H₁(C⊗^L Y_P) with an eight-dimensional image, exactly the kernel of (g,q) there.

## The signed product and the graded dimensions

Let F=N(V₃,3), F_ε its central deformation with scalar 3+ε, H=F/P₀⁴ and E=F_ε/P₀⁴, deleting the bottom of εF_ε. Here P₀=Γ e₀. Use M=P₀⁴⊕E. Its vector is 8v, v=(1,4,6,4,1). There is an extension F→U₀→F⊕P with components η₀,δ, where η₀ is the central deformation and its pushout η to H satisfies ηδ≠0. For completeness, on the exterior module Y⁺ the F cochain has zero differential at Cartan weight −1. The central deformation carries h to ±hz there. The map Ext²(F,L)→Ext²(F,Y⁺) is onto and the degree-three map is an isomorphism because Y is supported at three and two. [Point duality](2026-11-18-111036-nonsplit-point-coefficients-and-the-reflected-resolution-chain.md) supplies an Ext¹(L,F) class with nonzero central composition. It lifts to P by the distinct scalar characters of its quotient points. The composition stays nonzero on L after deleting the bottom: Ext²(L,P₀)=0. Indeed the relations on Y⁺ are e,f,s−3z+h and those on Y are e,f,h−2z,s−z. Sorting the free exterior variables first and the marked relations last gives linear second syzygies as in the [terminal graph calculation](2026-11-18-145927-a-terminal-kernel-and-a-quartic-off-diagonal-entry-reach-the-second-homology.md). The additional square of s−3z+h equals d₀h=−ef, and the changed anticommutators have e or f as a factor. The normal forms still inject into the exterior-plus-s basis. The second projectives occur at vertex one, proving the vanishing on both constituents and hence on L.

Write A for the sum of four two-vertex modules with s the identity, one on 4→3, one on 3→2 and two on 2→1, together with the simple at one. All exterior actions on A vanish. Take U=U₀⊕P₀⊕A, with α pointing to the separate P₀. Its vector is 17v, since U₀ has vector 16v+(0,1,3,2,0) and P₀⊕A has vector (1,3,3,2,1). The point cochain on A consists of the independent s intervals and a simple in cohomological degree three. The added P₀ contributes only degree four. The previous point-orthogonality and the cochains on P therefore give Extʲ(M₁,U)=Extʲ(M₅,U)=0 for j=0,1,2. The quartic efhs is injective on U₀, whose endpoints are filtered by the invertible quartics of its points. It kills the terminal vector of A.

Use J′=J⊕U⊗B with intermediate action (g,α⊗q). The product into J e₀⊕(U⊗b) sends E through its quotient F inside U₀. Send the four P₀ generators to lifts of a basis of the quotient copy of F at zero, pairing the first two with a basis of (J e₀)₀. By the [signed graph calculation](2026-11-18-145557-a-terminal-receiver-clears-the-first-three-extension-groups-and-returns-in-degree-two.md) the kernel in the old part of Q S(P₀) is H and its connecting two-extension on the cokernel summand P is ηδ. Explicitly, projecting away the graph of the four independent lifts leaves the two successive extensions of P by F and of F by H on this summand. Their composition is the class just detected on L. The additional summands P₀,A receive no graph component.

The vector of C is (3,18,42,48,21). With w=(1,−1,1,−1,1), both (dim B)ᵀw and (dim C)ᵀw vanish. For the old Cartan matrix G and ideal matrix J_c one has (G+yJ_c)⁻¹v=w and det(G+yJ_c)=1. Its rank-one update H(y)=G+yJ_c+y(dim U)(dim B)ᵀ therefore still has determinant one and H(y)⁻¹v=w. In the [source determinant formula](2026-11-18-142407-a-nonsplit-product-passes-the-first-extension-comparisons-in-dimension-1560.md) the other term is y²(dim C)ᵀadj(H(y))dim M=0. The graded Cartan determinant is one. The ordinary dimension is

    83 + (256+44·272) + (4+272) + 132 + 3 + (10+2·128) = 12984.

## Entry into both regular resolutions

Write i for old inflation and S(Z) for Z with its entire bottom as field and the inclusion as structural map. The signed tensor functor is Q. The original coefficient J and both rows C,B kill F by their point calculations. Therefore X=Q(iU₀)≅Q(iP)=S(Y_P): on P the projection C→R₀ is a derived tensor isomorphism since N and B kill P. Its field has six dimensions in each of degrees zero and one. Its bottom comparison into B⊗^L Y_P is injective in both degrees by the previous note. In QX the map giving the signed old quotient has source M⊗Xₚ. It has no second homology, so the nonzero original components of both degree-two field classes survive there. Their added projections span the whole degree-two B group.

The eight degree-one classes in the joint kernel have zero structural map even in the signed quotient. The structural map first passes through the projections g,q. Its source on a single field direction is a shift of the projective P₀, so vanishing on that homology class is vanishing of its morphism. Splitting the field complex over ℚ gives eight copies of the intermediate simple T[1] in QX. Moreover QT=iM[1] contains iP₀[1], and Q(iP₀) contains iU₀ since α lies in the separate P₀. Thus T returns in Q⁴T. There is also a return through iU₀[2] in QX: its added coefficient has degree two, the field points into α(P₀), and the signed arrow to this coefficient factors over the field through Xₚ, supported through degree one. Pairing the two field projections does not remove this unpointed summand.

For the forward intermediate regular evaluation, the target is T and the input S(D C), as in the [two-term regular construction](2026-11-18-143936-every-full-first-product-on-the-nonsplit-row-returns-the-field-simple-at-the-third-tensor.md). For each σ the resolution gives χ(N_σ,C)=18−42+48−2·21=−18. Hence some positive Tor_j(N,D C)=D Extʲ(N,C) is nonzero. It injects into Tor_j(C,D C): the incoming connecting morphism factors through Tor_j(G₄,D C)=0 by the construction of the extension. These classes map to zero under both column projections, splitting off copies of T[j] in Q S(D C). They have zero map to the ordinary evaluation target. Their recurrence proves infinite right regular dimension by the [signed regular criterion](2026-11-18-123908-arbitrary-source-products-and-the-regular-dual-of-the-two-term-dg-algebra.md). The opposite auxiliary evaluation tested on T is (D M⊗^L M)[1]→ℚ[1] and its degree-one source has dimension dim End(M)>1. The recurring T therefore also proves infinite left regular dimension.

## A restriction on other intermediate kernels

Retain B,P and U₀ as above, and an extension N→C→R₀⊕B of right modules, with N⊗^L P=N⊗^L F=0. Suppose the two degree-two projections on Y_P are isomorphisms. Since the quotient row has no homology above two on Y_P, every class in H_j(N⊗^L Y_P) for j≥2 injects as a joint-kernel field direction. Each gives a shift of T in QX. In the absence of these classes the connecting image from the four-dimensional quotient-row group at degree two has dimension two. Thus avoiding T in degree one requires dim H₁(N⊗^L Y_P)≤2 and, in particular,

    χ(N⊗^L Y_P) ≥ −2.

If N also kills M₁,M₅ and N e₀=0, its signed projective multiplicities have the form (0,d,−d−2x,d+3x,−2d). Here d=a₁ and x=a₂+a₃: the required equations are a·v=a·dim L=0. The old tensor class of Y_P is (0,2,8,10,4), by the b and w generators on L and the two shifted copies on each point. Thus the necessary inequality reads 14x−4d≥−2. In particular no nonempty iterated extension of the cubic rows N_σ can pass both degree-two comparisons and eliminate all joint-kernel field returns on X. This obstruction uses actual recurrence on the specified unpointed receiver and places no restriction on other types of intermediate action.
