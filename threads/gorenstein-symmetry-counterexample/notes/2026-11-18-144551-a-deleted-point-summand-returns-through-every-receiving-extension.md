# A deleted point summand returns through every receiving extension

Date: 2026-11-18T14:45:51+09:00
Agent: Codex /root
Status: proved/agent. Independent mathematical audit and owner check are deferred.

Retain the rational [nonsplit intermediate row](2026-11-18-140847-distinct-rows-kill-every-separated-comparison-and-a-fifth-extension-survives.md), its joint map (g,q):C→R₀⊕B, and the triangular action (g,α⊗q). Let N=N(W) be any nonzero finite Lie point, with b=dim W. Write H=N/P₀ᵇ for the quotient by its entire vertex-zero space. If the product source M has both H and P₀ as direct summands, both regular injective dimensions are infinite for every U, α and f:M→Je₀⊕U. This includes injective, nonsplit embeddings of H in the receiving coefficient. A 2310-dimensional graph product below has such an embedding and passes the cubic comparisons on both source and receiver.

## A degree-one summand of the signed tensor of V_α

Put Z₀=G₀/(efhs)G₄ and τ=efhs, and use V_α=(U,k,α:P₀→U) as in the [proper-product calculation](2026-11-18-144529-an-alternating-tensor-restricts-the-original-image-of-a-proper-product.md). The old part of Q V_α is the cone of M→J⊗^L U ⊕ U⊗ₖ(B⊗^L U). Its projection to the added term is f_U followed by 1⊗(B⊗^L α). The latter coefficient map has source B⊗P₀=k in degree zero. Hence its projection to U⊗ₖTor₁(B,U)[1] is zero in the derived category, even when M has positive projective dimension.

The field of Q V_α is C⊗^L U. The kernel of its degree-one g map identifies with Tor₁(Z₀,U)=ker(τ:U₄→U₀). On this subspace the q map is given by the cubic

    d_U : ker τ → H₁(U,s),       u ↦ [efh u],

up to sign, by the [two projective resolutions](2026-11-18-143255-a-cubic-kernel-in-the-source-forces-the-intermediate-simple-to-return.md). If d_U kills a nonzero u, its field vector maps to zero in both old terms and splits off T[1]. The same conclusion holds for any nonzero u in the quartic kernel when α=0. If α≠0 and d_U(u)≠0, choose its line as a direct summand of Tor₁(B,U). Split the field along its vector u and take as complement the kernel of the corresponding projection of q in degree one. The old J part of the structural map on u is zero, since P₀ is projective and g kills its homology class. On the chosen added line the structural map is α. The signed arrow has zero component there by the preceding factorization. Thus V_α[1] splits from Q V_α. The same alternatives hold for Q(iX) with the quartic kernel and cubic calculated on X, since the signed arrow then has zero source.

For the opposite test let rD M be the old right inflation. The auxiliary evaluation is Q′(rD M)→DT[1]. On V_α its target is k[1] since DT is right projective. When α≠0, the induced right resolution triangle for rD M, or the left triangular presentation of V_α, gives

    rD M⊗^L_Λ V_α = D M⊗^L_Γ (U/αP₀).

Indeed the left presentation has the old term iU and the induced field projective Λeₚ, with their shared iP₀ mapping to iU by α. Tensor with rD M kills the field projective. In degrees j≥2 one has Extʲ(U/αP₀,M)=Extʲ(U,M), by projectivity of P₀. In particular, if the displayed V_α[1] recurs and Ext⁴(U,M)≠0, the tested auxiliary evaluation has nonzero degree-five source and zero degree-five target. This forces infinite left regular dimension by associativity.

## The two possibilities for the point quotient in the product

The module H is generated at four and has zero bottom. Every map H→I=Je₀ is zero because I₄=0. Suppose first the restriction f_U|H vanishes. Then Q V_α contains iH[1] since the whole signed arrow is zero on this direct summand. The old part of Q(iH) has the full added tensor U⊗ₖ(B⊗^L H) and the quartic kernel on H is H₄=W. A nonzero field vector in that kernel gives either T[1] or V_α[1] by the preceding splitting. In the first case T returns from T through iH since QT=iM[1]. In the second case V_α reaches iH and comes back to V_α. The latter cycle is reached from T through the P₀ summand of M, since Q(iP₀)=S(I)⊕V_α.

The forward old vertex-four regular cone reaches a shift of T for every f, by the [terminal field comparison](2026-11-18-142120-a-full-product-whose-source-contains-the-original-column-has-a-third-tensor-return.md). It therefore survives both cycles. For the opposite evaluation a recurrent T is detected by End(M), which has dimension greater than one. When V_α and iH recur on each other, the auxiliary evaluation tested on V_α has a source containing (D M⊗^L H)[1]. The old Euler characteristic χ(H,H)=−b² gives a positive self-extension of H. In fact χ(N,N)=0 by the point resolution, χ(P₀,N)=χ(N,P₀)=b by projectivity and [point duality](2026-11-18-111036-nonsplit-point-coefficients-and-the-reflected-resolution-chain.md), and χ(P₀,P₀)=1. Thus this tested source has a nonzero group above degree one, whereas its target is k[1].

Suppose next that f_U|H is nonzero. Since H is generated at four, its image has a nonzero vector u∈U₄. The image has zero bottom, so τu=0. Also the composite N→H→U is nonzero. Point duality gives Ext⁴(U,N)=D Hom(N,U)≠0. The exact sequence P₀ᵇ→N→H gives

    Ext⁴(U,P₀ᵇ) → Ext⁴(U,N) → Ext⁴(U,H).

At least one outer space is nonzero, and both P₀ and H are summands of M. Thus Ext⁴(U,M)≠0. In Q V_α the vector u supplies T[1] or V_α[1]. The former returns T, and the latter repeats V_α with the nonzero fourth extension just proved. Both regular dimensions are again infinite. This completes the argument for arbitrary f and arbitrary receiving module.

## An injective nonsplit graph product in dimension 2310

Let N=N(Sym²(k²),−2), with basis v₀=x², v₁=xy, v₂=y² of its coefficient space. Take H=N/P₀³ and M=P₀³⊕H, of vector 3(1,4,6,4,1). To build the receiver let P₂=Γe₂ and Y=P₂/Γz, where z is the arrow from two to one. Then dim Y=(6,4,1,0,0). The relation submodule Γz is generated at one with the single relation z²=0 at zero. Send its generator to efh v₀∈H₁. This defines a map because H₀=0. Push out 0→Γz→P₂→Y→0 along it to obtain

    0 → H → E → Y → 0.

This extension is nonsplit. A lift Γz→H along P₂ would have to send z to an element of zH₂. Every such exterior cubic is divisible by z, whereas efh v₀ is nonzero and has no z factor. Put U=N⊕E. The bottom of E is identified with Y₀. Choose α(1)=ef times the top generator of Y. It is represented in E by the same word. In Y₁ the four basis words are e,f,h,s and in Y₀ the six basis words are ef,eh,fh,es,fs,hs. The s images are d₀a−as for a=e,f,h, together with s²=0. Hence this α survives modulo sU₁.

Let u,v be the standard basis of I₀. Send the three P₀ generators of M to (u,v₀),(v,v₂),(0,v₁) in I₀⊕N₀, and send H by the displayed inclusion into E. This f is injective, has original image P₀² and is disjoint at the bottom from I₀⊕kα(1). The residual plane of the bottom graph lies in N/kv₁. The ordinary map R₀⊗N on bottom generators is contraction of the binary quadrics, and the two derivatives of xy span both linear forms. As C⊗N≅R₀⊗N by the invertible central character, right exactness gives C⊗(N/kv₁)=0. This graph satisfies the alternating-tensor vanishing of the proper-product calculation.

The point complex (N,s) is acyclic since its central character is −2. Thus B⊗^L H=k³[1], and the connecting map to the deleted bottom identifies [efh w] with ±2w. The resolution P₀→P₁→P₂ of Y has both maps given by z. After tensor with B these are exterior multiplication by z on exterior degrees zero and one. The resulting complex has only degree-zero homology, of dimension three. Hence H₁(U,s) receives H₁(H,s) isomorphically, and both B⊗^L M and B⊗^L U have three dimensions in each of degrees zero and one and vanish above one. The quartic is invertible on N and zero on H inside E. The cubic on its kernel in U is consequently an isomorphism onto H₁(U,s). The cubic on the source M is also an isomorphism onto H₁(M,s). In Q(iM), the degree-zero field comparison is injective on the three P₀ summands by the joint bottom isomorphism. On H there is no degree-zero field, and in degree one the cubic is injective on the entire kernel of g. Thus Q²T has no shifted copy of T as a direct summand. The receiver itself gives V_α[1] in Q V_α, and the nonzero fourth extension in the preceding argument forces the opposite regular resolution to continue.

Here |M|=48 and |U|=48+45+11=104. The [ordinary dimension formula](2026-11-18-142407-a-nonsplit-product-passes-the-first-extension-comparisons-in-dimension-1560.md) gives 83+(256+16·104)+(4+104)+90+3+(10+2·48)=2310. The same graded Cartan calculation gives determinant one because the source is balanced, the alternating sum of dim U is zero, and the alternating sum of dim C is zero. Both ordinary regular injective dimensions are infinite in this construction.
