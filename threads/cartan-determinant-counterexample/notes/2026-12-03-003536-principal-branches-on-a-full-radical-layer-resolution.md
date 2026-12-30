# Principal branches at a full radical-layer resolution

Date: 2026-12-03T00:35:36+09:00
Agent: /root/wild (proof), /root (integration)
Status: proved/agent, without independent audit or owner check.

Let k have characteristic two, O=k[x,y,z]/(x²,y²,z²), J=rad O and S=kxyz. The [return construction with principal ideals](2026-12-03-003536-principal-ideals-on-a-three-generator-return-corner.md) gives the ideal description used below. Every principal ideal I=(u+q) of nonzero tangent U=ku may be regarded as the O-module W=O/(u+q) because it equals the annihilator of its generator. Use a single representative per actual module (no repeated copies of the same parameter and tangent). Two cyclic quotients in this list are isomorphic only when their annihilators agree. In each tangent group choose coordinate names x,y,z so x spans the tangent. Every ideal in this group has unique form (x+λyz). Indeed quadratic corrections divisible by x may be removed by a unit multiplication and S belongs to every such ideal. The resulting W_λ is k[y,z]/(y²,z²) with x acting by λyz. No condition on the mutual positions of the different tangent groups is needed.

## Two full-Hom calculations

With full module Hom spaces, the Hom dimension between two principal branches is 4 on the same module, 3 for different parameters on the same tangent, and 2 between different tangents. This follows either by taking the annihilator of the source generator in the target, or by the intersection formula for the two ideals in O. Against O and J both Hom dimensions are 4 on either side. For example Hom(W,J) is W regarded as ann(h)⊂J and Hom(J,W) can be computed by duality against Hom(W,O/S), which is the kernel of h on O/S of dimension four. Here O is Frobenius, D(J)≅O/S and each W is self-dual.

Let n_g be the number of different parameters at tangent g. Then for the full endomorphism algebra on O,J and all the principal branches the o,t block has determinant 7 and eliminating it subtracts (16/7)11ᵀ. The Schur complement equals I+blockdiag(1_g1_gᵀ)−(2/7)11ᵀ. The determinant is therefore

    ∏_g(n_g+1) · (7−2 Σ_g n_g/(n_g+1)).

There are full-Hom negative units of this form: on four distinct tangent lines take n_g+1 equal to 3,7,43,1807, choosing a characteristic-two field with at least 1806 distinct scalars. The recursive denominators start with 2 and each new term is one more than the current denominator. Thus Σ1/(n_g+1)=(1−1/∏(n_g+1))/2, giving determinant −1. The point-support proof in three-generator-ideal-return.md still proves pd S_J=∞ when *all* such Hom spaces are adjoined. Dualizing all objects if necessary, evaluation at O has the unique non-point-support, nonprojective O/S at J, and every nonunit endomorphism of J remains multiplication through O. This last fact follows by extending a map J→O over the injective module O; a multiplier in J factors J→O by inclusion followed by O→J.

For the second calculation take the full ADR core M₀=⊕_{j=1}⁴ M_j, M_j=O/J^j. These are dual to the socle and three larger radical-layer ideals S,J²,J,O. The full endomorphism algebra on this core has finite global dimension by the standard Auslander–Dlab–Ringel radical-layer construction. In source-row Hom convention its Cartan matrix is

    1 3 3 1
    1 4 6 4
    1 4 7 7
    1 4 7 8

of determinant 1. In fact Hom(M_i,M_j) identifies with J^(max(j−i,0))/J^j (the leading nonzero homogeneous component of a class of smaller degree has nonzero product of the required degree, by exterior multiplication). The row and column against any W are both v=(1,3,4,4). They are computed by the annihilator of h on each truncated O, respectively by the annihilator of J^j on W. Direct elimination gives vᵀD⁻¹v=2. Thus adding the branches *with all module maps* gives determinant ∏_g(n_g+1). This is greater than one whenever any branch is present, so finite global dimension is impossible.

## A negative unit preserving all maps to the full ADR core

Keep every Hom between M₀ and each W on both sides, and all Hom in M₀. Between new objects include identities and all maps through M₀, allowing any further O-linear maps as long as they form an additive category. The core trace between W_λ,W_μ on the same tangent is precisely the socle line as recorded by evaluation at 1 in the target k[y,z]/(y²,z²). Indeed maps via k factor there by the socle. Via M₂ they use a degree-at-least-one class in M₂ (the tangent x acts nontrivially in degree one) followed by an element of rad W_μ. Via M₃ the first map has value in span{x,xy,xz,yz}; all four evaluate into the socle on passing through any map M₃→W_μ. Via O the first map lands in (x+λyz) and the composite is a multiple of (λ+μ)yz. This also proves containment in the socle when λ=μ. Between distinct tangent groups every Hom already factors via O: the class of the source's h in W_μ has nonzero linear part in its two-variable quotient and is self-annihilating there, so the allowed generator images are exactly its multiples.

In particular take two distinct W's on one tangent and no extra maps between them. Their diagonal dimensions are two and off-diagonal dimensions one. Schur-complementing the core gives

    0 −1
   −1  0

of determinant −1. This preserves all stable maps with the core, including the full known radical-layer resolution. The following obstruction works in every allowed intermediate category on any nonempty collection of pairwise nonisomorphic principal branches.

## Infinite projective dimension of an added branch in each tangent group

Let A be this partial endomorphism algebra and write projectives contravariantly as P_D=Hom_category(M,D), where M comprises all chosen objects. If N is an external ordinary O-module, write F(N)=Hom_O(M,N) with its natural right A-action. For a tangent group g select any added W_i with h_i=x+λ_i yz. In O-modules the following exact complex gives a right core resolution:

    0 → M₁ → M₂ → M₃ → W_i → 0.

Here 1 goes to x in M₂ on the first map, to h_i in M₃ on the second, and to 1 in W_i on the last. The kernel in M₃ is the cyclic submodule generated by h_i, isomorphic to N=O/(x,J²) with basis 1,y,z; its embedding into M₃ sends 1 to h_i. The arrows are exact by the monomial bases, and applying Hom(M_j,−) preserves exactness for every j. In detail, maps into W_i from M₁ have image in its socle and maps from M₂ have image in its radical, which lift respectively to J² and J inside M₃; maps from M₃,M₄ lift immediately. Maps from M_j into N lift to M₂: at j=1 choose lifts in rad M₂ for their radical images, and for j≥2 its full source constraint kills J². Left exactness gives the other positions.

Let G be the quotient on added objects after killing the core idempotent. Distinct tangent groups are orthogonal there. Within one group its radical consists of chosen linear radical maps modulo the factorizable socle, and squares to zero since products have images in the socle. The quotient projective at i, denoted B_i as an inflated A-module, therefore has composition factors only from its group. For the minimal choice of two W's on one tangent it is the simple S_i.

The corresponding complex of A-projectives P₁→P₂→P₃→P_(W_i) has cokernel B_i: all maps through the core into W_i lift to P₃, by the checked approximation. The projectives in the first two steps P_(W_i)→B_i and P₃→ker(P_(W_i)→B_i) are covers. The first has radical kernel, and the second map from the indecomposable P₃ is nonzero and surjective onto that kernel with a proper, hence radical kernel. Its own kernel is F(N), since all maps into M₃ are full (also at the W_j), and the condition for a zero composite with W_i is the ordinary O-module condition. Thus Ω² B_i=F(N).

The homology at P₃ of the above longer complex is one line for each W_j in g, and zero elsewhere. For W_j in g the evaluated M₁,M₂,M₃ terms have respective generator images k, span{x,y,z}, and span{x,xy,xz,yz} (in the three different target modules). The first map gives kx, the second has image span{xy,xz}, and the kernel of the next is span{h_i,xy,xz}. This yields the stated extra line. For a W_j on a distinct tangent with linear generator u_j not proportional to x, Hom(W_j,M₂) still has image rad M₂, while Hom(W_j,M₃) has image ku_j+J²/S. Its projection into W_i has rank two since u_j projects to a nonzero linear form modulo the tangent x and J² projects onto the socle. Hence the kernel has dimension two, equal to the image of the preceding map. In both cases the earlier kernel in P₂ is exactly the image of P₁, by the same multiplication by h_i on rad M₂. The core evaluations were already exact. Any radical between new objects acts trivially on the extra lines: on same-tangent generators precomposition multiplies h_i by a radical value, which lies in span{xy,xz}; maps through the core act trivially because that homology is supported only on the new simples. Consequently we have an exact sequence

    0 → D → Ω² B_i → ⊕_(j∈g) S_j → 0,       pd_A D ≤ 1,

where D is the image of P₂→P₃ with resolution 0→P₁→P₂→D→0.

The module Ω²B_i=F(N) is not projective. At each W_j in g, its map W_j→N sending 1 to 1 survives in the top of F(N) evaluated there. Any factorization through the core has radical image in N: via M₁ its image lies in the socle rad N, via M₂ or M₃ the first value lies in their radicals, and via O it lies in (h_j)⊂J. Any radical map to another W_k has radical image in that cyclic module, including endomorphisms of W_j. This uses that same-tangent modules have distinct parameters and hence a generator image with nonzero constant is impossible between them. Therefore projectivity of F(N) would require it to contain at least one copy of P_(W_j); evaluated at O that includes the entire four-dimensional W_j inside the three-dimensional N, a contradiction.

If all simples in g had finite projective dimension with maximum d, then pd B_i≤d by its composition factors. Nonprojectivity of Ω²B_i forces d≥3 and pd Ω²B_i≤d−2. In the displayed exact sequence the quotient has projective dimension d while the submodule has dimension ≤1 in projective dimension, so the middle has projective dimension d (use d≥3). This contradiction proves that at least one added simple in each tangent group has infinite projective dimension. In the minimal two-branch negative-unit example the two B_i are the two simples and their second syzygies are isomorphic to the same F(N). Both simples have infinite projective dimension. This completes the finiteness test after allowing all core maps, as well as after any partial selection of the remaining stable maps between pairwise nonequivalent principal branches.
