# Removing a cubic self-extension from both ordinary and singular morphisms

Date: 2026-12-05T20:51:46+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check are outstanding.

A module can have a nonterminating projective resolution for which the only positive self-map, even after passage to the singularity category, is a single cubic class. The following criterion explains how this produces an ordinary Auslander–Reiten counterexample. The basic example has two independent moving point modules. Their first-order deformations become one degree-three class under the connecting map for a square.

## A scalar auxiliary vertex suffices for existence

Let T be a finite-dimensional algebra over a field of characteristic zero. Let X be a finite left T-module, and suppose the following hold.

1. Its ordinary graded self-Ext is k in degrees zero and three and vanishes elsewhere. The ordinary-to-singular comparison is an isomorphism in every degree, including negative degrees where ordinary Ext vanishes. Here singular morphisms are taken in the bounded derived category modulo perfect complexes.
2. A class η∈HH³(T,T) acts nontrivially on X, so its characteristic value c spans Ext³_T(X,X).
3. RHom_T(X,T) is bounded.

There is an ordinary algebra L of dimension (dim T+1)² with one additional scalar vertex and an inflated copy of X for which ordinary and singular graded endomorphisms are both k in degree zero. Its regular-target Ext has upper bound sup RHom_T(X,T). In particular a sufficiently high syzygy is a finite nonprojective ARC witness over L.

The one-vertex construction for ordinary self-Ext is the [cubic Hochschild construction](../../self-orthogonal-pathologies/notes/2026-12-05-130439-the-orientation-class-and-ordinary-extensions-of-three-manifold-local-systems.md). For clarity here is why the required coefficient always exists. Put F=T, with its regular left action and its scalar right action, let G=DF and let I=End_k(F). The regular representation ρ embeds T in I. Write (a f b)(z)=a f(bz) for the bimodule action on I. Given a normalized representative η, set β(a,b)(z)=−η(a,b,z). The Hochschild cocycle identity gives δβ(a,b,c)(z)=η(a,b,c)z. Thus ρη is a coboundary. Put C=I/ρ(T) and reduce β modulo ρ(T) to get a square-zero extension T′ of T by C. Use the ordinary algebra

    L = [ T′   F ]
        [ G    k ].

The product F⊗G→C⊂T′ sends a rank-one operator to its class, and the reverse product is zero. The actions on F and G factor through T. These formulas are associative by the cocycle identity and the vanishing action of C on the off-diagonal corners. Their dimensions sum to (dim T+1)². Sending both crossings and the new vertex to zero gives L→T.

Write Γ for the derived quotient by the new idempotent q. Its old corner is the two-term complex I→T′ in degrees −1 and zero, with differential induced by projection to C. Its cohomology is T⊕Tε with |ε|=−1 and ε²=0. The ternary multiplication on inputs in T is ηε, up to the common choice of sign. The bar calculation for the cited cubic construction therefore has two rows on the marked self-Hom page, k[u] and c k[u], with |u|=2 and

    d(uʳ) = r c uʳ⁻¹.

For r≥1 these maps are isomorphisms between one-dimensional spaces. Only the constant survives. This explains why adjoining one operation makes the entire positive self-cohomology disappear in characteristic zero.

We give the extra argument for singular and regular-target morphisms. Put U=RHom_T(X,T). The finite-support endomorphism complex of a bounded-above finite-projective resolution of X is U⊗ᴸ_T X. Its cofiber in ordinary endomorphisms computes singular endomorphisms, so the first hypothesis implies U⊗ᴸ_T X≃0. The finite-support comparison and its tensor behavior are described in the [external-product calculation](2026-11-28-145615-singular-morphisms-of-tensor-products-and-isolated-self-extensions.md).

For the derived quotient, RHom_Γ(X,Γ)≃U[1] with inflated right action. Indeed for the associated graded T⊕Tε the ε-annihilator of the regular module is Tε, and the exterior factor is Frobenius. The bar for RHom_Γ(T,Γ) thus has only this one cohomology group, with its T actions, after which derived adjunction gives the formula for X. On the two-sided bar computing U⊗ᴸ_Γ X, first taking cohomology before the ternary operation gives copies of H*(U⊗ᴸ_T X) in shifts −2j for j≥0. All copies vanish. Boundedness of U makes this filtration finite in each degree. The finite-support comparison for Γ now gives the same singular self-Hom as the ordinary calculation. Extension and restriction through L→Γ preserve perfects and bounded finite complexes and induce a fully faithful restriction on the singularity categories. Indeed Γ is perfect on both sides over L by the triangle Lq⊗_k qL→L→Γ, and the derived-quotient counit is invertible. Thus the scalar identity survives in the singularity category of L.

For the regular target the same triangle expresses Hom into L in terms of Hom into Γ and into copies of Lq. The first complex is U[1]. The second is U, by the [regular-target calculation for a projective coefficient](2026-12-05-155435-removing-a-cubic-hochschild-class-and-a-512-dimensional-arc-algebra.md) with F=T. Concretely RHom_L(Γ,Lq) has two cohomology layers F, in degrees zero and one, and multiplication by ε identifies the latter with the former by double duality. Applying RHom_Γ(T,−) leaves F in degree zero, and adjunction gives U. This proves the regular bound. After shifting sufficiently far along the projective resolution, positive regular Ext vanishes and positive self-Ext agrees with singular self-Hom. The surviving identity proves nonprojectivity.

In particular the localization from the bounded derived category to the singularity category restricts to an equivalence on the thick subcategories generated by X. Both are copies of Dᵇ(k). Indeed maps between finite sums of shifts of X are matrices of scalars within each degree. Row and column reduction splits their cones into shifts of X, and the same description splits idempotents. The generator of this copy of Dᵇ(k) therefore has infinite projective dimension even though its self-morphisms are exactly those of a one-dimensional vector space.

## Two point modules supply the hypotheses

Let R₁,R₂ be finite-dimensional algebras over k, and let Vᵢ be a finite module over Rᵢ. Assume ordinary and singular graded self-Hom agree via localization and are k in degrees zero and one and zero elsewhere. Suppose RHom(Vᵢ,Rᵢ) is bounded for both i and that one Vᵢ has a nonzero first self-extension induced by a derivation of Rᵢ. Then a finite-dimensional ordinary k-algebra has an ARC counterexample. The same input may be used for both factors.

For the proof put Aᵢ=[Rᵢ Vᵢ; 0 k]. Denote the source simple by sᵢ, its projective cover by Pᵢ, and its syzygy by Wᵢ, the old-supported copy of Vᵢ. The projectives resolving Wᵢ are precisely the old ones, and maps from the new projective into any old-supported module vanish. Thus both ordinary and singular self-Hom of Wᵢ are the same as those of Vᵢ. The source simple is ordinary exceptional and has the same singular self-Hom as Wᵢ by dimension shift. Write F(X,Y) for the finite-support Hom complex and O(X,Y) for ordinary derived Hom. The comparison triangle gives F(sᵢ,sᵢ) one-dimensional cohomology in degree two only.

There is a useful naturality in this line. The source sequence gives O(sᵢ,Pᵢ) a single class in degree two, corresponding to Ext¹(Wᵢ,Wᵢ). Degree one vanishes because End(Wᵢ)=k, and Hom(sᵢ,Pᵢ)=0 because the structure map Vᵢ⊗k→Vᵢ in Pᵢ is the identity. The projection Pᵢ→sᵢ induces an isomorphism

    H² F(sᵢ,Pᵢ) → H² F(sᵢ,sᵢ).

Indeed localization on Ext²(sᵢ,Wᵢ) identifies under source shift with localization on Ext¹(Wᵢ,Wᵢ), which is injective by assumption. Hence H² F(sᵢ,Wᵢ) maps to zero in Ext²(sᵢ,Wᵢ) and therefore in H² F(sᵢ,Pᵢ)=Ext²(sᵢ,Pᵢ). The finite-support triangle on the source sequence gives the displayed injection, and both sides have dimension one.

In A₁⊗A₂ put S=s₁⊠s₂, P=P₁⊠P₂ and X=rad P=ΩS. Remove the double-source vertex to obtain T. Projectives used in the resolution of X are supported on T and remain projective there. Maps from the removed source projective back into old-supported modules vanish. Thus the ordinary and singular self-comparisons for X can be made in the full product. Its ordinary endomorphisms are scalar since the two arms have scalar endomorphisms and must agree on the common space V₁⊠V₂. For n≥1 the source sequence and ordinary exceptionality of S give Extⁿ(X,X)=Extⁿ⁺¹(S,P). By the ordinary tensor formula this is k exactly for n=3.

Finite-support complexes tensor on external products of modules with finite-type projective resolutions. Consequently F(S,S) has a single line in degree four, and H⁴ F(S,P)→H⁴ F(S,S) is an isomorphism by the factorwise calculation. The first fact puts singular self-Hom of S, and hence of X, in degrees zero and three with one line in each. For the comparison in degree three, the second fact shows that H⁴ F(S,X) maps trivially into H⁴ F(S,P)=Ext⁴(S,P). Since Ext⁴(S,X)→Ext⁴(S,P) is an isomorphism, H⁴ F(S,X) maps trivially into Ext⁴(S,X). Hence localization is injective on Ext⁴(S,X), equivalently on Ext³(X,X). The identity survives by the nonzero singular self-Hom. The regular bounds on the two Vᵢ give bounds on the two sᵢ by their source sequences. Tensoring their regular Hom complexes and shifting once therefore bounds RHom_T(X,T).

Finally the derivation from the first factor and any generator of Ext¹(V₂,V₂) give a degree-two class on one arm of the triangle and zero on the other. Its triangular Hochschild boundary evaluates at X to the boundary of (τ₁⊠τ₂,0), where τᵢ are the two tangent classes. The central vertex maps diagonally into the two copies of k(τ₁⊠τ₂), while the two endpoint degree-two groups vanish. Thus the evaluated class is nonzero. This is the [two-arm characteristic-map calculation](2026-12-05-161152-two-graded-quantum-lines-and-a-472-dimensional-arc-algebra.md), which uses only external products and the natural boundary for an upper triangular algebra. The three hypotheses of the scalar-vertex theorem follow.

## The origin of the cubic in the 192-dimensional algebra

For each of two coordinates take a point module Vᵢ whose ordinary and singular self-Hom both consist of the identity and its first-order change of slope. In the first coordinate of the [six-vertex construction](2026-12-05-183245-four-quantum-lines-and-a-200-dimensional-arc-algebra.md), the differentials in a complete resolution are the pencils y−(−2)ʲλx on alternating parity sheets. In the [skew Kronecker coordinate](2026-12-05-174037-a-skew-kronecker-coordinate-and-a-273-dimensional-arc-algebra.md), the jth column is the ordinary two-term resolution of the point with slope 2ʲλ. On a point of slope μ its differential is multiplication by μ−2ʲλ. The translates are all distinct. On the diagonal one column gives the identity and the tangent, while the other columns are exact.

The tangent of the second point is the action of the Euler derivation y↦y, x↦0. The first coordinate is Frobenius and the regular dual of the second point is bounded by one by coinduction from the hereditary Kronecker algebra. The preceding theorem therefore applies to these geometric inputs.

The regular representation used in the existence theorem is often large. In the 192-dimensional realization the action y↦s y on the projective line of Kronecker points explains the choice of a smaller representation. The fixed points are the two axes, zero and infinity. On the x-axis the Euler derivation acts by zero. On the y-axis it is the commutator with projection onto the sink, an infinitesimal change of basis. Taken together the two representations detect both arrows faithfully, and every nonzero finite moving slope is orthogonal to both axes. This gives the smaller auxiliary coefficient in the [192-dimensional proof](2026-12-05-184210-two-transverse-kronecker-coefficients-give-a-192-dimensional-arc-algebra.md). The four orthogonal translates and the symmetry quotient reduce the number of vertices while retaining the self-extension calculation.
