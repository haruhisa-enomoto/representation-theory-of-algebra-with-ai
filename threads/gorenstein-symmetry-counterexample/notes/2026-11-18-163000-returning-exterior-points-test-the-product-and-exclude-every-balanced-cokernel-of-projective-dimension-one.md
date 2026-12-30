# Returning exterior points test the product and exclude every balanced cokernel of projective dimension one

Date: 2026-11-18T16:30:00+09:00
Agent: Codex /root
Status: proved/agent. Independent mathematical audit and owner check are deferred.

Over the characteristic-zero five-vertex base, suppose B e₀=k, B has a self-extension in degree at least two, H₀⊗^L U=0 and H₁⊗^L U≠0 for the first two right lowering modules. Finite right regular injective dimension requires Y_x⊗^L f_U to surject on every homology group for every geometric rank-one exterior point Y_x. In particular, if the ordinary cokernel F of f_U has zero alternating dimension sum and projective dimension at most one, then F=0. This excludes changing the cubic or quadratic projective embeddings by arbitrary matrices with s coefficients when their cokernels still have these numerical properties.

## Following the least nonzero degree of a returning point

Pass to an algebraic closure. Extension of scalars on a finite projective resolution of the vector-space dual preserves any finite regular injective dimension. The [rank-one exterior calculation](2026-11-18-151753-the-rank-one-exterior-quadric-excludes-every-joint-row-in-the-balanced-filtration-construction.md#returning-points-on-the-entire-projective-quadric) gives Y_x⊗^L J with homology Y_x in degrees zero and one only. If Y_x⊗^L X has least nonzero homology in degree l, its truncation triangle tensored with X identifies that same least homology at l in Y_x⊗^L J⊗^L X. This uses the two outer shifts by one and two and requires no splitting of the triangle. Thus no derived J power kills such an X. All the complexes in a finite signed orbit are bounded.

By the [higher added self-extension and last-field comparison](2026-11-18-160711-two-required-tensor-vanishings-and-the-central-extension-of-the-first-raising-module.md#the-last-field-and-the-first-two-weights), finite right dimension forces eventual signed vanishing of iU or Vα. It requires f_J≠0 and a last nonzero field V_b because H₁ detects U and has original predecessors of every length. Write Xₐ for the old restriction at step a. The last structural map δ_b:V_b→B⊗^L X_b is an isomorphism, including when b=0 by H₁J⊗U=0 and κ f_J≠0. For every a>b the next old restriction has J⊗^L Xₐ as a direct summand. Eventual death therefore kills all Y_x⊗^L Xₐ for a>b, by the least-degree argument. Tensor the old transition at b by Y_x. Its arrow must be an isomorphism, and its projection onto the added target is (Y_x⊗^L f_U)⊗δ_b. Since V_b is nonzero, Y_x⊗^L f_U is onto on homology in every degree. Ordinary right exactness gives Y_x⊗F=F₀/xF₁=0 for all x.

## The degree of the determinant on the point quadric

Let a nonzero F have projective dimension at most one, and take its minimal presentation

    0 → ⊕ Pᵢᵃⁱ → ⊕ Pᵢᵇⁱ → F → 0.

The two sides after evaluating at Y_x have the same dimension N when the alternating sum of dim F is zero, since dim Y_x=v=(1,4,6,4,1)ᵀ and vᵀG⁻¹=(1,−1,1,−1,1). Ordinary vanishing then makes their map invertible over every point. Here N>0 because every nonzero projective summand has positive fiber rank.

On the rank-one quadric S=ℙ¹×ℙ¹ the line kx is O(−1,−1) inside the constant four-dimensional exterior space W. Put V=W/O(−1,−1). The normal form with s on the right gives the fiber spaces Y_x eᵢ as the bundles ΛⁱV⊕(Λⁱ⁻¹V)s. Equivalently they have the exterior powers of V⊕O as their underlying vector bundles. Thus their rank is vᵢ=binom(4,i) and the determinant has bidegree (dᵢ,dᵢ) with dᵢ=binom(3,i−1)=i vᵢ/4. The formula follows by counting occurrences of each local frame vector in a wedge basis. Right multiplication in the presentation descends to morphisms of these bundles.

The determinant of the evaluated presentation has bidegree (d,d) where 4d=Σᵢ i vᵢ(bᵢ−aᵢ). Every nonzero matrix block runs from an input index i to a strictly larger output index, by minimality and the direction of the quiver. At a point where the determinant is nonzero, one nonzero term of its expansion matches all N source coordinates to strictly higher output coordinates. Summing the increases gives 4d≥N>0. A section of O(d,d) cannot be everywhere nonzero, as is seen on a projective line in either ruling over the algebraic closure. This contradiction proves the assertion.

For example let ξ=ef+hz. The map Ψ:P₁→P₃ given by ξ is monic. On the bottom W→Λ³W is the symplectic wedge isomorphism, and s produces an independent nonzero s coefficient. The same wedge isomorphism makes every dual Lie coefficient invert Ψ. With ΩI=P₀⁸⊂P₁², set U=P₃²/(Ψ⊕Ψ)ΩI and let j:I→U be its induced embedding. Its vector is (12,20,10,2,0). The cokernel F=(P₃/ξP₁)² has projective dimension one and alternating sum zero. More explicitly, Y_x e₁→Y_x e₃ has rank two. Modulo x the symplectic form has rank two on the three-dimensional quotient. Pure letters supply one volume component and s supplies one independent s component. Thus Y_x⊗F has dimension four at every point. No first product with image jI and no intermediate row can make the right regular dimension finite under the stated higher self-extension hypothesis.

## A nonsplit cokernel that passes both families of tests

Let L=N(k,0), use a [nonsplit extension](2026-11-18-125028-a-nonsplit-full-product-with-isomorphic-field-comparisons-at-every-depth.md#a-balanced-row-with-a-nonzero-boundary-action) 0→L→M→I→0, and write π:M→I. Take the central self-extension Lε of L with t acting by ε on k[ε]/ε². Push it out along L→M, giving

    U=M ⨿_L Lε,       j:M→U,       U/jM=L,       f=(π,j).

The extension of L by M is nonsplit. Indeed Hom(L,I)=0 because its generator is at four, so Ext¹(L,L) injects into Ext¹(L,M). The central class in its image is nonzero by the degree-one Lie cochain on the central generator. The pushout also has kernel Lε over I. Every Hₐ kills L since the central scalars 0 and a+2 are distinct. Every Y_x kills L by the exterior x resolution, since wedge by a nonzero x on ΛW is exact. Hence Hₐ⊗^L j and Y_x⊗^L j are isomorphisms in all degrees, and so are their tensors of π. The raising weights give H₀⊗U=0 and H₁⊗U≠0. Also J⊗^L L=0 by the original lowering identity.

For an ordinary realization let Aᵢ,ᵢ₊₁ denote the thin right module with s the identity and the other letters zero on consecutive vertices. In Y_z=G₀/zG₁ quotient out all pure exterior forms of degree at least two on span(e,f,h) and their multiples ending in s. This right quotient B_* has vector (1,4,3,0,0) and its s complex is exact. The discarded exterior ideal is stable under the exterior differential. Equivalently the surviving normal forms are 1,e,f,h and each of them followed by s. Set

    B=B_*⊕A₂₃⁴⊕A₃₄⁴,      C=R₀⊕A₂₃².

Use g as the first projection, q as an inclusion of the two extra rows into B, zero on R₀, and any pointing. The two projections are jointly injective on every positive Tor against every old input. Both B and C kill L. For C this uses R₀L=0 and the right s complexes of the thin rows. For B it uses the displayed pairs. In addition B⊗^L I=0. The presentation of I uses only P₀,P₁, where B_* agrees with Y_z, and D_z=I₂ gives Y_z⊗^L J=0. The thin summands have zero components at zero and one. Consequently B⊗^L M=B⊗^L U=0 and C⊗^L j is an isomorphism.

Write b=(1,4,7,8,4)ᵀ, c=(2,10,22,22,8)ᵀ, i=dim I, m=i+v, u=i+2v. With a=bᵀG⁻¹, r=cᵀG⁻¹, D=J_cG⁻¹ and F_y=(1+yD)⁻¹, direct binomial multiplication gives aF_yi=16y²−4y and rF_yi=4−16y. Both rows kill v and Dv=0. The [graded determinant](2026-11-18-160807-a-pointed-receiver-dies-while-its-old-restriction-persists-and-the-reciprocal-kernels-disagree.md#the-obstruction-for-arbitrary-rows) reduces to 1+y(a+y r)F_yi=1. The ordinary dimension is 83+(256+36·24)+(4+36)+64+2+(10+2·20)=1359.

There are two unused copies Z=A₂₃ in B. Each has zero bottom and receives neither q nor the signed product. Thus iU⊗ₖ rZ is a bimodule direct summand of the signed coefficient K for each copy, where rZ is both the induction and the zero-field inflation because Z e₀=0. Write Q and Q′ for left and right signed tensor. Applying Q to iU has old component J U, as B U=0. Applying Q again includes iU⊗ₖ(Z⊗^L J U) from an unused row. Its coefficient is nonzero since J U≅J I and χ(Z⊗^L J I)=4 by the inverse Cartan matrix. Thus iU recurs. On the other side Q′(rZ)=Ind(Z⊗^L J) because Z M=Z U=0. At the second step the same coefficient Z⊗^L J U multiplies rZ, which also recurs.

The distinct isomorphic bimodule summands give zero pairings across copies in K⊗^L D K→DΛ and D K⊗^L K→DΛ. On the left their cross term has iU with coefficient Z⊗^L D Z and on the right it has rZ with coefficient D U⊗^L U, together with the outer vector spaces. Both coefficients are nonzero by the identity endomorphism. Each cross term splits off, shifted, in its regular evaluation cone. The [signed regular criterion](2026-11-18-123908-arbitrary-source-products-and-the-regular-dual-of-the-two-term-dg-algebra.md) now gives infinite ordinary regular dimension on both sides.

## Canonical implications

Every geometric returning exterior point tests the actual first product in all homology degrees. For a balanced cokernel of projective dimension one, these tests already force surjectivity of the original added product as a module map. The nonsplit central extension realizes all of the exterior and lowering comparisons simultaneously. In the 1359-dimensional example the regular return comes from two unused added rows.
