# A terminal receiver clears the first three extension groups and returns in degree two

Date: 2026-11-18T14:55:57+09:00
Agent: Codex /root
Status: proved/agent. Independent mathematical audit and owner check are deferred.

A 3477-dimensional rational ordinary algebra retains the nonzero two-extension in the signed product and satisfies Hom(M₁,U)=Ext¹(M₁,U)=Ext²(M₁,U)=0 for its receiver U. Its terminal quotient has four dimensions at vertex four. The bottom field comparison into the next B tensor is injective in both degrees, and all added homology above degree two vanishes there. Nevertheless two copies of iU recur in degree two and both regular dimensions are infinite. The same two independent extensions that remove maps from M₁ make the intermediate row miss that degree.

## A terminal quotient selected by the standard Lie point

Write M₁=N(Sym¹(k²),−1) for the first lowering point, and F=N(Sym²(k²),−1). The two are derived orthogonal in either order. In their Lie cochains the central characters cancel, while the sl₂ coefficient has no trivial constituent. The first and second Whitehead lemmas and the vanishing of invariants and coinvariants give zero in every exterior degree. The original ideal kills F because −1 is neither −2 nor 4 for highest weight two.

Let Y₋ have a generator t at three and its z image at two, with e=f=h=0 and s=−z. Let Y₂ be the exterior module on h,z generated at three, with e=f=0 and s=−z+2h. Form an extension Y₋→L→Y₂ by lifting the generator of Y₂ to u and setting

    (s+z−2h)u=zt.

The other actions are determined by exterior multiplication by h,z and anticommutation of s with h,z, and e,f act by zero. Explicit bases at three, two and one are (t,u), (zt,hu,zu), and (hzu). These rules respect the relations, since (s+z−2h)² acts as zero with e=f=0. The extension is nonsplit because s+z−2h kills t and the relation on u is nonzero.

The M₁ cochain on Y₂ contracts in the h direction since neither standard weight equals two. On Y₋ it consists of two copies of the dual standard coefficient in cohomological degrees one and two, with zero differential. Thus Ext¹(M₁,L) and Ext²(M₁,L) each have dimension two. The central self-extension of M₁ acts between them by exterior multiplication by z, an isomorphism. This follows by varying −1 to −1+ε in the point differential and using Y₋→L.

Take an extension

    0 → L → P → M₁² → 0

whose two components form a basis of Ext¹(M₁,L). At the top these classes are the maps ψ_a:Sym¹(k²)→kt, with ψ_a(v)=ℓ_a(v)t for a dual basis ℓ₁,ℓ₂. The connecting maps from Hom(M₁,M₁²) to Ext¹(M₁,L) and from Ext¹(M₁,M₁²) to Ext²(M₁,L) are both isomorphisms. The latter assertion uses the central self-extension just computed. The point self-cohomology of M₁ has dimension one in degrees zero, one, three and four and vanishes in degree two. Thus RHom(M₁,P) vanishes in degrees zero through two and has dimension two in each of degrees three and four. The terminal and bottom spaces of P come from M₁², so its quartic is invertible. Also B⊗^L P=0 by the exact s complexes on M₁, Y₋ and Y₂.

## The nonzero two-extension and the ordinary graph

Let F_ε be the central deformation of F, and put H=F/P₀³ and E=F_ε/P₀³, with deletion in εF as in the [previous construction](2026-11-18-145235-an-indecomposable-pointed-receiver-retains-the-two-extension-and-returns-in-degree-three.md). Write η₀ for the central self-extension of F and η for its projection to H. On Y₂ take δ₂∈Ext¹(Y₂,F) dual to the top Cartan class hz at weight two. Pull it back to L and extend it to δ_P∈Ext¹(P,F). This last extension is unique since Ext¹(M₁,F)=Ext²(M₁,F)=0.

The composition ηδ_P is nonzero already on L. Indeed Ext²(F,L) surjects onto Ext²(F,Y₂) since Ext³(F,Y₋)=0, and Ext³(F,L)→Ext³(F,Y₂) is an isomorphism for the same reason and Ext⁴(F,Y₋)=0. The central deformation takes the weight-two class h to ±hz, proving nonvanishing with target F by point duality. Also Ext²(L,P₀)=0. For Y₂ the relation c=s+z−2h and e,f give linear second syzygies, as in the preceding construction. For Y₋ the relations are e,f,h,s+z. Sorting with z first, then e,f,h,s+z, gives linear second syzygies in the same manner: all anticommutator remainders d₀e,d₀f,d₀h are quadratic in e,f,h and have fewer copies of s+z. The resulting marked normal words inject into the exterior-plus-s basis. Both modules are generated at three, so all second projectives occur at one. The sequence for L gives the stated vanishing, which injects Ext²(L,F) into Ext²(L,H).

Take U₀ in the extension F→U₀→F⊕P with class (η₀,δ_P) and put U=U₀⊕P₀, pointed by the last summand. Take M=P₀³⊕E. Map E onto the submodule F of U₀. On the three P₀ generators use (u₁,ṽ₀),(u₂,ṽ₂),(0,ṽ₁) in Je₀⊕U with original bottom basis u₁,u₂ and lifts of x²,xy,y² from the quotient F. As before the graph meets the structural bottom trivially and its residual vectors die under C. The receiver has injective quartic and the source has injective cubic on the quartic kernel. The kernel of the signed arrow in Q S(P₀) is H, and the connecting two-extension on the cokernel summand P is ηδ_P. Thus it is nonzero. The added P₀ in U contributes only degree four to the M₁ cochain, so U passes the [three necessary receiver comparisons](2026-11-18-145235-an-indecomposable-pointed-receiver-retains-the-two-extension-and-returns-in-degree-three.md). The quotient P has a terminal space and lies outside the [forced-splitting theorem for quotients below four](2026-11-18-145344-finite-side-tests-force-the-pointing-to-split-off-a-generic-receiving-extension.md).

The dimensions are |L|=6, |P|=70, |U|=48+48+70+1=167 and |M|=96. The ordinary dimension is 446+17·167+2·96=3477 and the graded Cartan determinant is 1+y.

## The terminal comparison that loses degree two

Write X=Q(iU₀). Since Q(iF)=0 one has X≅Q(iP)=S(J⊗^L P). Its field R₀⊗^L P has dimension two in each of degrees zero and one. Indeed R₀⊗^L L=0 by its two endpoint spaces, and the first original tensor of M₁ is M₀⊕M₀[1]. Point duality on P now gives

    dim H_j(B⊗^L J⊗^L P) = 2,4,2      for j=0,1,2,

with zero homology in every other degree. This uses B⊗^L J=D M₁⊕D M₁[1]. The structural map from the field of X to this B tensor is injective on both field homology groups. After projecting P onto M₁² the map on R₀ tensors is an isomorphism. For M₁² the bottom inclusion on each shift of M₀ remains nonzero after applying B because B⊗M₀ is its full one-dimensional bottom. Naturality proves the asserted injection on P.

However H₂(C⊗^L J⊗^L P)=0. To see this, take the top component of the connecting map

    Δ : Tor₁(J,M₁²) → J⊗L.

Its source is M₀². Its target at four is K⊗L₃ on the w₄ generators, with K the two-dimensional original coefficient. In the [original row resolution](../../openai-homological-counterexample-audit/notes/2026-10-19-111823-gamma336-elementary-proof-audit.md), a generator of the kernel at four on one copy of M₁ is βs−βc_{K⊗Sym¹}, where β is the invariant tensor in K⊗Sym¹. It has rank two because it corresponds to a nonzero isomorphism between irreducible two-dimensional dual factors. Lifting the top through the extension P replaces s on the lifted coefficients by its prescribed point action plus ψ_a. In the w₄ component the prescribed point action and the K action cancel the second term of the kernel representative. The b₄ component maps to zero since L₄=0. Thus the two top images are, up to the common sign,

    (1⊗ℓ₁)(β)⊗t,      (1⊗ℓ₂)(β)⊗t.

They are independent. As Tor₁(J,L)=0, the top of H₁(J⊗^L P) is therefore zero. Since pd C=1, the degree-two field is Tor₁(C,H₁(J⊗^L P)), which vanishes by the presentation G₄³→G₀³ and the missing terminal space.

In QX the degree-two added homology iU[2]² receives no field map. The signed arrow into that added component also vanishes, because its coefficient map factors through Xₚ, which has degrees at most one. Hence both copies split. The module iU contains iU₀ and Q(iU₀)=X, so X recurs. The forward vertex-four cone reaches iU₀ through T, iP₀ and V_α. The opposite auxiliary evaluation on X has target Xₚ[1] in degrees one and two, while its source contains (D M⊗^L U)[2]. The nonzero map F_ε→E→U gives Ext⁴(U,M)≠0 by point duality and the deleted bottom sequence. This supplies nonzero degree six and proves infinite left dimension. The forward recurrence proves infinite right dimension.

## Changing all the lower-vertex relations

The degree-two loss holds more generally. Suppose 0→L→P→M₁ʳ→0 with r>0, L₄=0, B⊗^L P=0, and Extʲ(M₁,P)=0 for j=0,1,2. If the receiver has an unpointed summand A with Q(iA)≅Q(iP), then every product on the partial point source above gives both regular dimensions infinite. No hypothesis on the maps or dimensions of the other vertices of L is needed.

Since Hom(M₁,P)=0, the connecting map kʳ=Hom(M₁,M₁ʳ)→Ext¹(M₁,L) is injective. The point cochain for L has zero degree-zero term because L₄=0. Its r independent extension classes are therefore independent maps ψ_a:Sym¹(k²)→L₃. In the terminal row the same contraction with the rank-two invariant β identifies the space of these maps with K⊗L₃. Thus Δ₄ is injective for all r. All Tor₁(J,L) vanish since the original row relations lie at four. As before, H₂(C⊗^L J⊗^L P)=0.

On the other hand χ(M₁,P)=2wᵀdim P=0 by the B vanishing. Therefore dim Ext³(M₁,P)=dim Ext⁴(M₁,P). By point duality the latter is dim Hom(P,M₁), at least r by the quotient. Hence H₂(B⊗^L J⊗^L P) has dimension at least r. The field of Q(iP) has degrees at most one. In Q²(iP) the signed arrow misses all these degree-two added classes, and the field there has zero degree two. It follows that iU[2]ʳ splits off Q²(iP). If the product kills the partial source quotient the earlier return already applies. Otherwise Ext⁴(U,M)≠0. The forward cone reaches Q(iA) through iP₀ and V_α, and iU contains iA. The opposite auxiliary evaluation on Q(iA) then has nonzero degree at least six and target of degree at most two. This proves both infinities.

For an extension onto copies of the first lowering point, changing only the relations of a kernel supported below four therefore cannot repair the comparison. A kernel with its own terminal component changes both the representative space for the extension classes and the terminal-row quotient in this argument.
