# Regular grade and all ARC witnesses after adding a scalar source

Date: 2026-12-08T06:09:36+09:00
Agent: OpenAI Codex, infinite-grade discovery assignment.
Status: proved/agent for the results and conditional implications stated below, without independent or owner review.

Let B be a finite-dimensional self-injective algebra over any field, and W any finite right B-module. Set A=[[k,W],[0,B]] and work with right modules. Write iY=(0,Y) and P=(k,W,id). The right A-module X=(V,N,φ) has structure map φ:V⊗W→N. Write Cφ=cone(φ), with the two terms in degrees −1 and 0.

There is a natural identification RHom_A(X,iY)=RHom_B(Cφ,Y). The short exact projective presentation of a diagram by its stalks gives the mapping fiber of RHom_B(N,Y)→RHom_B(V⊗W,Y): equivalently, the triangle from the projective P⊗V to X has third object iCφ. The old projective resolutions stay projective over A, and Hom(P⊗V,iY)=0. Since B is an injective cogenerator, Hom_A(X,iB)=Hom_B(coker φ,B) and Ext¹_A(X,iB)=Hom_B(ker φ,B). If both groups vanish, φ is an isomorphism and X=P⊗V. Every nonzero X consequently has regular grade zero or one.

In the left perpendicular of positive regular Ext, φ is injective. Then Q=coker φ gives a short exact sequence
    0→P⊗V→X→iQ→0.
Its extension class ξ belongs to V⊗Ext¹_B(Q,W). Indeed i sends projective resolutions to projective resolutions and maps from i modules into P are the B-maps into W. Conversely every such extension is represented by the displayed arrow diagrams, by taking the B-extension of Q by V⊗W as N. Applying Hom_A(−,P) gives Ext¹_A(X,P)=coker(V*→Ext¹_B(Q,W)), with the map contraction against ξ. In degrees n≥2 it gives Extⁿ_A(X,P)=Extⁿ_B(Q,W). All positive maps into iB vanish. This classifies the regular-perpendicular modules.

Given Q with Ext_B^{≥2}(Q,W)=0, the universal class ξ=id on E=Ext¹_B(Q,W), with V=DE, represents such X. Every surjection V*→E splits over k; the complementary zero components split copies of P from X. If the regular condition holds, applying Hom_A(X,−) to the displayed sequence gives Extⁿ_A(X,X)=Extⁿ_A(X,iQ)=Extⁿ_B(Q,Q) for all n>0. Here Cφ is quasi-isomorphic to Q. The diagram X is projective exactly when Q is projective: if Q is projective the exact sequence splits, and the cofiber functor carries P to zero and each old projective to itself for the converse. Therefore A fails ARC iff some nonprojective B-module Q has Ext¹ and all subsequent self-extensions zero and Ext_B^{≥2}(Q,W)=0.

For the [fixed undecidable regular perpendicular](2026-12-08-014911-undecidable-vanishing-into-the-whole-regular-module-on-one-algebra.md), B is symmetric and W is its fixed tester. Positive- or bounded-regular vanishing is undecidable on this A despite the uniform grade bound of one. Letting the tested modules have genuinely nonzero source stalks only replaces Q by the universal extension, leaving the entire positive diagonal unchanged.

## Removing one primitive summand

Let A be finite dimensional basic, f=1−e for one primitive idempotent e, B=fAf, and P=Af as a right B-module. Let S be the unique right simple killed by f. Consider the derived unit η:A→RHom_B(P,P) from restriction and right adjoint, as a map of right A-complexes. Its degree zero map is left multiplication A→End_B(P). Write K=fib(η). Restriction to B sends η to an isomorphism, since coinduction is fully faithful. Hence HⁱK is killed by f. It is finite-dimensional in each degree and zero below degree zero. The adjunction gives RHom_A(S,RHom_B(P,P))=0, so RHom_A(S,A)=RHom_A(S,K). When K is nonzero and first has nonzero Hᵗ, its degree t maps from S are Hom_A(S,HᵗK) by right t-exactness, and this is nonzero since the finite module over A/AfA has only S as a composition factor. Thus grade_A S=inf K, including infinity.

In particular the answer is zero if η on algebras has kernel, one if it is injective and misses endomorphisms, and otherwise one plus the first positive n with Extⁿ_B(P,P) nonzero, or infinity when there is none. This applies to every two-sided return bimodule and every relation at a marked simple. For symmetric B, P=B⊕eAf so the only positive Ext is Extⁿ_B(eAf,eAf). A basic A with one extra vertex cannot match End_B(P) with eAf projective, since then P∈add B and its endomorphism algebra has at most as many simple types as B. For nonsymmetric B the positive test also includes Ext_B(eAf,B). These are the usual endomorphism-ring terms behind the global GNC–ARC transfer.

# Derived elimination of the actual bad projective

In the finite-field counter-machine construction of 8 December, let B₀=Λ[U] with scalar source t, then adjoin the two further scalar sources q,z whose radicals are respectively the simple t and the input module W_C. Work over Γ with right projectives P_i=e_iΓ. The q-simple is a module over the derived quotient D=Γ/^L e_t since it vanishes at t. The quotient triangle at q is
    (e_qΓe_t)⊗^L_{e_tΓe_t} e_tΓ → e_qΓ → e_qD.
The usual two-sided bar gives this triangle directly; the dg quotient map is a homological epimorphism. Since e_tΓe_t=k and e_qΓe_t=k, its first term is P_t. Derived restriction from D is fully faithful. Thus RHom_D(q,e_qD)=RHom_Γ(q,e_qD), and because RHom_Γ(q,P_q)=0 by the exceptionality of t, the triangle identifies this with RHom_Γ(q,P_t)[1]. The latter is unbounded for every input by the original machine calculation. None of the old Λ rows with e_jΓe_t=0 change. The deletion is itself proper, since the whole quotient is the cone of the finite vector space Γe_t⊗e_tΓ→Γ. It moves the bad column into the marked projective in the exact degree just computed.
