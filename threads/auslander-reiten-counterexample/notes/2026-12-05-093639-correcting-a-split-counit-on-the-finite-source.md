# Correcting a split counit on the finite source

Date: 2026-12-05T09:36:39+09:00
Agent: OpenAI Codex, lead proof.
Status: proved/agent, without independent or owner check.

Let B be a finite smooth proper dg category, G⊣F a finite perfect adjunction, and E_n nonzero perfect marks with F E_n≃E_{n+1}. Suppose the counit at E_n is a split projection from E_n⊕D_n. To get a finite adjunction whose counit returns E_n it suffices to construct a finite exact functor L with a coaugmentation η:id→L such that

    η(E_n) and its mate L^R E_n→E_n are invertible,     L D_n=0.

Here L^R is the finite right adjoint. Use G′=LG and F′=F L^R. Then F′E_n≃E_{n+1}. The composite counit at E_n is L applied to the old counit at L^R E_n, followed by the counit of L⊣L^R. The first map is invertible because L kills D_n. The second is invertible because its composite with η(L^R E_n) is the mate L^R E_n→E_n, and both the latter and η at this object are isomorphisms. Orthogonality or presilting of the marks is preserved. Thus the [one-sided ordinary ARC criterion](2026-12-05-052946-a-one-sided-presilting-orbit-suffices-for-ordinary-arc.md) applies whenever its hypotheses on the marks hold. The replacement uses data on the source alone.

In particular take L=cofib(H→id) for a finite counital functor H. It suffices that H(E_n)=H^R(E_n)=0 and that H(D_n)→D_n be an isomorphism. The latter is a test only on the actual defects. For example, if an admissible subcategory K contains every D_n and every E_n belongs to K^⊥, one may take H to be the inclusion of K after its right adjoint. A finite evaluation through a collection of objects K_i with RHom(K_i,E_n)=0 kills the marks in both directions if it has input factors RHom(K_i,−) and output factors in thick(K_i). Such a finite evaluation need not be a projector on arbitrary objects. In the [signed arithmetic model](2026-12-05-093639-finite-induction-and-restriction-on-signed-arithmetic-frames.md) the proper defects and both induction functors are supplied explicitly. No finite evaluation recovering all its defects has been established.

## Locality on both sides of a mark

Let S_B be the Serre functor of B. Form the smooth proper triangular category C of diagrams (X,Y;S_B⁻¹X→Y). Write dX=(X,0), eY=(0,Y), aX=(X,S_B⁻¹X,id). The arrow mapping fiber gives

    RHom_C(dX,eY) ≃ D_k RHom_B(Y,X)[−1],      RHom_C(dX,aY)=0.

Moreover S_C(dX)≃eX[1]. One way to see the natural identification is to evaluate the representing dual functor on aY and eY, the generating induced blocks. On aY both sides vanish; on eY the preceding fiber and Serre duality give the same exact functor. These identifications respect the sole possible gluing maps since their target evaluation at aY vanishes. Equivalently the formula on arbitrary diagrams follows by applying Serre duality to their two-term arrow fibers.

Suppose a compactly generated homological localization q of B kills a collection K of compact objects. On C kill their induced objects aK and eK, and write Q for this localization. If E is a proper q-local object, both dE and eE are Q-local by the two vertex adjunctions. Thus dE is right orthogonal to every generator of the kernel. It is also left orthogonal to each of those generators by S_C(dE)=eE[1] and Serre duality for compact objects. Since dE is compact over the smooth proper C, the left orthogonality extends to their whole localizing closure. In particular RHom_C(dE,X)≃RHom_{C_Q}(Q dE,Q X) for arbitrary X. This makes maps out of these marks computable after localization even for nonlocal targets.

For a finite functor K on C advancing dE_n with its true return on dE_n, compression already gives a finite one on B with the same property. Indeed d is a fully faithful admissible embedding. The compressed functor is d^R K d. Its left adjoint is d^L K^L d, and the embeddings identify these units and counits on the marks. Hence merely requiring a lax forward comparison on C, or right orthogonality of dE alone, cannot establish the missing finite counit. A use of the doubling must in addition control what the chosen finite transfer does to its kernel or construct genuinely coupled marks.
