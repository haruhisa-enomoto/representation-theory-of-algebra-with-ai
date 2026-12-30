# A terminal kernel and a quartic off-diagonal entry reach the second homology

Date: 2026-11-18T14:59:27+09:00
Agent: Codex /root
Status: proved/agent. Independent mathematical audit and owner check are deferred.

A 4293-dimensional ordinary rational algebra has a nonzero two-extension in its signed product and the three required vanishing groups from M₁ to the receiver. Its terminal kernel lifts the previously lost top vector. On the next degree-two field the map to the original row is injective and the map to the added coefficient is surjective. The original component of the lifted class remains nonzero after imposing the signed product. Both regular dimensions are infinite through a separate ordinary comparison on a quotient of the receiver.

## Two extensions along the same top vector

Write M_j=N(Symʲ(k²),−j) and F=N(Sym²(k²),2). The original ideal kills F, as its two active central scalars are −2 and 4. Let Y have top generator t at three, bottom generator zt at two, and relations

    ht=3zt,      st=2zt,      et=ft=0.

Let Y⁺ be the exterior module on h,z with top at three, e=f=0 and s=2z. Take Y→L→Y⁺ by prescribing (s−2z)u=zt on the lifted generator u. This gives bases t,u at three, zt,hu,zu at two, and hzu at one. The operator s−2z squares to zero and anticommutes with h,z on these modules. Since it kills t, the extension is nonsplit.

In the point cochain of M_j on Y the differential on Cartan weight μ is multiplication by the scalar 2+j−3μ from degree one to two. The unique matching weight is +1 for M₁ and +2 for M₄. The cochains on Y⁺ contract in the z direction for both points. Thus each of Ext¹(M_j,L) and Ext²(M_j,L) is a line for j=1,4, and the central self-extension acts as an isomorphism between the two. Take

    0 → L → P → M₁⊕M₄ → 0

using both nonzero extension classes. Their degree-one representatives are ψ₁(v)=ℓ₁(v)t and ψ₄(v)=ℓ₂(v)t, with ℓ_μ projection onto the weight-μ coordinate. The two point types are orthogonal by their central characters. For M₁ the two successive connecting maps are isomorphisms and RHom(M₁,P) has a single dimension in each of degrees three and four. There is no map M₄→P either. All these modules have exact s complexes, and τ=efhs on P is invertible because its endpoints agree with those of M₁⊕M₄.

## Lifting the terminal cycle

Set Z=Tor₁(J,P). Since L₄=0, this is the kernel of the connecting map Δ:M₀⊕M₃→J⊗L from the two lowering tensors. At zero the target is zero. At four it is K⊗L₃, where K is the standard two-dimensional coefficient of the original ideal. By the [terminal row calculation](2026-11-18-145557-a-terminal-receiver-clears-the-first-three-extension-groups-and-returns-in-degree-two.md), Δ contracts the two lowering tensors in K⊗Symʲ with ℓ₁ and ℓ₂ and multiplies by t. Choose a weight basis k₊,k₋ of K. In polynomial coordinates the embedding of Sym^{j−1} in K⊗Symʲ is, up to a nonzero common scalar and choices of highest vectors,

    p ↦ k₊⊗yp − k₋⊗xp.

For j=1 the image after contraction is a nonzero multiple of k₋⊗t. For j=4, the polynomial x³ gives a nonzero k₊ coordinate, and x²y gives a nonzero k₋ coordinate. The terms xy² and y³ give zero. Consequently Z₄ is spanned, in (M₀⊕M₃)₄, by

    ω=(1,b x²y),       (0,xy²),       (0,y³)

for a nonzero scalar b fixed by the basis normalizations. Projection to M₀ now hits its top. The kernel of P→M₁ has the whole terminal space of M₄, in contrast with a kernel supported through vertex three.

The quartic τ sends ω to a nonzero multiple of x²y at the bottom of M₃. In fact τ is injective on Z₄, as projection to M₃ is injective there and its central operator is −3. To lift this class into the intermediate row one must also use an original row relation. The map on the relation spaces at four for R₀ has zero kernel on M₀ and kernel Sym²⊂K⊗Sym³ on M₃, by the original coefficient formula. Since Z₀=(M₀⊕M₃)₀, its kernel on Z is the intersection with K⊗Z₄. Both Cartan components must project to zero on M₀. The displayed lowering formula then gives exactly the line spanned by

    l = k₊⊗(0,y³) − k₋⊗(0,xy²).

Indeed requiring both xp and yp to lie in the span of xy²,y³ forces p to be a multiple of y². This identifies Tor₁(R₀,Z) without any information about the other vertex spaces of Z.

## The quartic entry of the intermediate row

Present C as an extension of R₀ by the usual row Zᵣ=G₀/τG₄. In the presentation G₄³→G₀³, above the two columns of the R₀ relation matrix one may place any row of quartic words ξ=(ξ₊,ξ₋). Its remaining column has entry τ. Set ξ₊=0 and choose ξ₋ to be a scalar multiple of θ_e s, where θ_e is the exterior cubic complementary to e. On a point, θ_e s acts from top to bottom by the raising operator x∂ᵧ up to sign and the choice of volume. Since x∂ᵧ(xy²)=2x²y, choose its scalar so that

    τω + ξ l = 0.

The resulting C has a quotient q to B=D M₀. All the added quartics lie in sG₁ by unimodularity, so the original two bottom generators can be sent to zero and the bottom of Zᵣ to the generator of B. The joint map (g,q) onto R₀⊕B is surjective.

As pd C=1, the group H₂(C⊗^L J⊗^L P) identifies with Tor₁(C,Z). It is one-dimensional, generated by (ω,l). Indeed g must take it into the line kl and the kernel of g there is Tor₁(Zᵣ,Z)=ker τ=0. Thus g induces an isomorphism onto H₂(R₀⊗^L J⊗^L P). In the projection to J⊗^L M₁, the coordinates l vanish and ω maps to the top of M₀ in its degree-one summand. The chain lift of q on that coordinate is ±efh. Its class in the trivial point s complex is nonzero because d₀ on exterior degree two has only z-divisible images in degree three and efh has no z factor. Hence the map on degree two induced by q is nonzero. The target is one-dimensional since B⊗^L J=D M₁⊕D M₁[1] and the only M₁ cohomology of P is in degrees three and four. This proves surjectivity on the added component. It also proves that C is nonsplit. On a split row q would vanish on an R₀ section by Hom(R₀,B)=0, and Tor₁(Zᵣ,Z)=0 leaves no contribution on the other summand.

In X=Q(iP)=S(J⊗^L P) the field is supported in degrees zero and one. In QX the degree-two field class just constructed therefore retains its nonzero original component, since the source of the signed arrow has zero homology in degree two. Its projection reaches the full degree-two added coefficient as well. This calculation addresses both maps at the step that failed in the 3477-dimensional product.

## The signed product and the return in degree zero

Take the central deformation F_ε with scalar 2+ε, write H=F/P₀³, E=F_ε/P₀³ with deletion in εF, and M=P₀³⊕E. Write η₀ for the central self-extension and η for its pushout to H. The degree-one extension δ of P by F has ηδ≠0 for the same Cartan pairing as in the terminal construction. More explicitly, on Y⁺ at weight zero the central deformation takes h to ±hz in the point cochain of F. The morphism Ext²(F,L)→Ext²(F,Y⁺) is onto and the degree-three map is an isomorphism because Y is supported at three and two. Point duality gives a class in Ext¹(L,F) with nonzero central composition. It lifts to P since the two quotient point types are derived-orthogonal to F. Its composition remains nonzero after projection to H already on L, since Ext²(L,P₀)=0. For Y⁺ the defining relations e,f,s−2z at vertex two have linear syzygies. For Y they are e,f,h−3z,s−2z, with the same ordering proof: sorting the four marked generators after z produces anticommutator remainders with e or f as a factor and fewer copies of s−2z. Both second projective terms occur at one. The extension sequence then gives the asserted vanishing on L.

Take F→U₀→F⊕P with components η₀,δ and U=U₀⊕P₀ with its last summand pointed. Use E→F inside U and on the three bottom generators of M use (u₁,ṽ₀),(u₂,ṽ₂),(0,ṽ₁) in Je₀⊕U, with original basis u₁,u₂ and lifts of x²,xy,y² in the quotient F. The old signed complex of Q S(P₀) has kernel H and its connecting two-extension on the cokernel summand P is ηδ. The quartic is injective on U, the cubic comparison on the source is injective, and Extʲ(M₁,U)=0 for j=0,1,2. Since Q(iF)=0, Q(iU₀)=Q(iP). Here |P|=6+32+80=118, |U|=48+48+118+1=215 and |M|=96. The ordinary algebra has dimension 446+17·215+2·96=4293 and graded Cartan determinant 1+y.

The receiver surjects onto M₄. The [ordinary quotient comparison](2026-11-18-145907-quotients-of-the-receiver-force-the-ordinary-comparison-through-the-first-lowering-point.md) therefore kills at least four independent directions after the structural bottom map is tensored with B. This forces both ordinary regular dimensions infinite. On the separate unpointed summand X the ordinary field has dimension five, whereas H₀(B⊗^L J⊗^L P) has dimension one. The degree-two repair coexists with this degree-zero loss.
