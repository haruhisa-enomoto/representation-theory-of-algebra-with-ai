# A three-vertex quotient gives a nonzero two-extension in the signed product

Date: 2026-11-18T14:49:07+09:00
Agent: Codex /root
Status: proved/agent. Independent mathematical audit and owner check are deferred.

In a 2355-dimensional ordinary algebra over ℚ the source of a proper graph product has a partially deleted nonsplit central extension. Its kernel has zero bottom, the quartic on the receiver is injective, and the kernel in degree one of the signed product is attached to its degree-zero quotient by a nonzero two-extension. The original ideal then sends the unpointed part of the receiver to the kernel of tensor with B. Both ordinary regular dimensions are infinite. The construction realizes the nonsplit alternative in the [partial bottom quotient test](2026-11-18-144839-a-partial-bottom-quotient-forces-a-nonsplit-lie-coefficient.md).

## A three-vertex module and its extension class

Write F=N(Sym²(k²),−2), H=F/P₀³, and F_ε=N(Sym²(k²)⊗k[ε]/ε²,−2+ε). The submodule εF_ε is a copy of F. Delete its bottom P₀³ in F_ε, obtaining E and an exact sequence

    0 → H → E → F → 0.

Let η₀∈Ext¹(F,F) denote the central deformation defined by F_ε and η∈Ext¹(F,H) its pushout by the bottom quotient. Point duality gives Ext¹(F,P₀)=Ext²(F,P₀)=0, so η≠0. Also Hom(H,F)=0 and End(H)=k. Indeed precomposition with F→H puts Hom(H,F) in End(F)=k and Hom(H,H) in Hom(F,H)=k. Every map H→E factors through the displayed inclusion of H, so E has no direct summand isomorphic to H.

Let Y be the exterior algebra on h,z shifted to consecutive vertices three, two and one, with its top generator at three. Thus its vector is (0,1,2,1,0), h and z act by exterior multiplication, e and f act by zero, and s acts by −2z. The defining Γ relations hold since d₀h is a multiple of ef and d₀e,d₀f have an e or f factor. Choose a generator δ∈Ext¹(Y,F). The composition ηδ∈Ext²(Y,H) is nonzero.

To verify this, apply Hom(−,Y) to the point resolution of F. The terms at three, two, one are Λ⁰,Λ¹,Λ² of kh⊕kz, with the dual coefficient of Sym²(k²). Their cohomological degrees are one, two and three. The central terms cancel and the differential is h wedge times the Cartan weight, up to sign. Only the zero weight contributes. Thus Ext³(F,Y) is the line khz, and Ext²(F,Y) on that weight is kh⊕kz. In the complex of the deformed point F_ε the additional differential is ±ε times wedge by z. The connecting map sends the class h to a nonzero multiple of hz. Under [point duality](2026-11-18-111036-nonsplit-point-coefficients-and-the-reflected-resolution-chain.md), δ pairs with hz, and composition with η₀ pairs with this connecting map. Hence η₀δ≠0 in Ext²(Y,F).

In fact Ext²(Y,P₀)=0. Write c=s+2z. The module Y is generated at three with relations e,f,c at two. The six relations among these generators given by e²,f²,c²,fe+ef,ce+ec−d₀e,cf+fc−d₀f generate all first syzygies. To see generation, use the normal exterior words with c last in place of s and order the letters h,z,e,f,c. For a word acting on one of the three formal relation generators, sort the coefficient using the ordinary algebra relations. If the last pair, involving the marked generator, is a repeat or an inversion, use one of the six displayed syzygies. The terms d₀e,d₀f have respectively e,f as their last letter after ordering and use fewer c letters. Thus sorting terminates, leaving the ordered square-free words with a nonempty e,f,c suffix and their last letter marked. Their images form part of the ordinary exterior-plus-c basis. This proves generation also in degree three, the last degree here. Accordingly the degree-two projectives of the resolution are at vertex one, where P₀ vanishes. The sequence P₀³→F→H now injects Ext²(Y,F) into Ext²(Y,H), as required.

## The graph and the signed cone

Take an extension

    0 → F → U₀ → F⊕Y → 0

with class (η₀,δ), so the preimage of F is F_ε. Here the subscript on U₀ names the module, not a vertex space. Set U=U₀⊕P₀, and point the P₀ summand by α(1)=1. Take M=P₀³⊕E. The source E maps to the copy of F in U₀ via E→F. Write v₀=x²,v₁=xy,v₂=y² and lift these from the quotient F into the bottom of U₀. On the three P₀ generators take

    (u,ṽ₀),       (v,ṽ₂),       (0,ṽ₁)

in Je₀⊕U, where u,v form the original bottom basis. The original image is P₀². The image at zero is disjoint from (Je₀)₀⊕kα(1). After quotienting by im(f)∩U, the graph plane lies in F/kv₁. Tensor with C kills this entire summand because the two contractions of xy span the linear forms. These are the [ordinary requirements for a proper product](2026-11-18-144529-an-alternating-tensor-restricts-the-original-image-of-a-proper-product.md).

On the point F and on Y, multiplication by s has acyclic complex, on Y because s=−2z. Thus B⊗^L U₀=0 and B⊗^L U=k in degree zero. At the top and bottom of U₀ the submodule F_ε is the whole space, so τ=efhs there is invertible. The receiver U has zero quartic kernel. On E the point s complex yields H₁(E,s)=k³ by the connecting map to the deleted bottom. On the quartic kernel the cubic efh maps isomorphically to this group, since its s image in F_ε is ±τ and τ is invertible. In degree zero Z₀⊗E=0 for the quartic row Z₀. The field comparison on P₀ is jointly injective and on E it is injective in positive degree by the cubic test. Hence Q²T has no field-simple summand. A direct occurrence of H from a zero source restriction is also absent.

The pointed field projective S(P₀) has old part P₀, field k, and identity bottom map. It splits from V_α and therefore occurs after applying Q to iP₀. The old component of Q S(P₀) is the actual length-two complex [M→Je₀⊕U] given by f. Its homology in degree one is H. The homology in degree zero contains Y as a direct summand, since the remaining graph relations involve only the original column and the quotient F. On that summand the connecting map from degree zero to H[2] is ηδ. Indeed the preimage of Y in U₀ fits into the extension δ by F, and the signed arrow above F restricts to the extension η by H. These two sequences map to the two sequences of the product kernel, image and cokernel. Their splice computes the restricted two-extension. Thus the whole H[1] does not split from the old complex. The nonvanishing occurs before any later tensor.

The source is balanced with |M|=96. The dimensions |U₀|=48+48+4=100 and |U|=101 give ordinary dimension 446+17·101+2·96=2355. Its graded Cartan determinant is 1+y. In the [old block formula](2026-11-18-142407-a-nonsplit-product-passes-the-first-extension-comparisons-in-dimension-1560.md), wᵀdim U=1, the rank-one update gives (1+y)w on the balanced vector v under the adjugate, and cᵀw=0 for the intermediate row.

## A different return after the nonsplit product

Write X=Q(iU₀). The invertible quartic and B⊗^L U₀=0 identify X with S(J⊗^L U₀), where S attaches the whole old bottom as field. The field Xₚ=R₀⊗^L U₀ has two dimensions in degrees zero and one. Indeed R₀⊗^L Y=0 since Y is zero at both endpoints of the row presentation. On F_ε the [original coefficient operator](../../openai-homological-counterexample-audit/notes/2026-10-19-111823-gamma336-elementary-proof-audit.md) is invertible on the Sym³ component and is −ε on the Sym¹ component. Its kernel and cokernel have dimension two.

The reflected first tensor B⊗^L J is D M₁⊕D M₁[1], where M₁=N(Sym¹(k²),−1). Both terms pair to zero with U₀. For F this follows from the two central characters. For Y the point cochain on h,z for M₁ has a nonzero scalar coefficient on z, giving a contracting homotopy by contraction with the dual of z divided by that scalar. Point duality converts this to the vanishing of D M₁⊗^L Y. Apply both vanishings to the sequence defining U₀. Thus B⊗^L XΓ=0.

In QX the added part of the signed arrow from M⊗ₖXₚ is therefore zero. Its original component only uses f_J. This vanishes on E and on the third P₀ summand. Hence QX contains (iE⊕iP₀)⊗ₖXₚ[1]. The field of QX maps through the target of the arrow and has zero projection to these summands. Now Q(iP₀) reaches iU₀ because V_α=iU₀⊕S(P₀). This makes iP₀ and iU₀ recur, and the forward vertex-four cone reaches them through QT=iM[1].

For the opposite auxiliary evaluation tested on X, the target is Xₚ[1] and the source contains (D M⊗^L E)⊗ₖXₚ[1]. As χ(E,E)=−27 there is a positive self-extension of E, a direct summand of M. The source therefore has a nonzero degree strictly above the largest degree of the target. The recurring X proves infinite left regular dimension, and the forward return proves infinite right regular dimension.

The obstruction depends on the second tensor of the unpointed receiving module. Making ηδ nonzero fixes the earlier splitting of the signed kernel. A receiver with the same initial vanishings must also transmit the signed arrow into B⊗^L(J⊗^L U₀) on the returning field directions.
