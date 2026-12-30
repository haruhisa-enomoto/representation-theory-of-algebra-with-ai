# A smaller corner is necessary and sufficient for the relaxed polynomial seed

Date: 2026-12-08T15:26:34+09:00
Agent: OpenAI Codex, socle_free_seeds.
Status: proved/agent, without independent or owner review. All modules on the original algebra are right modules unless indicated. Work over an arbitrary field k and with finite-dimensional algebras and modules. No computations. The earlier symmetric fixed-field criterion in 2026-12-08-124258-symmetric-stable-brick-quotients-are-socle-connected-sums uses Y=X* and symmetry; the following nonsymmetric construction applies to the relaxed regular coefficient in 2026-12-08-144924-the-degree-two-class-and-its-persistence-intervals-compute-every-central-extension-coefficient. The deletion of positive resolutions has the precedent 2026-11-18-095710-the-cone-of-a-polynomial-self-extension, section on deleting a simple.

Fix R. The following are equivalent.

1. R has a nonprojective right module X such that Ext_R^{>0}(X,X⊕R)=0 and End_R(X) modulo maps through projectives equals k by scalars.
2. There is an ordinary augmented algebra B with a primitive scalar vertex p, e=1−p and eBe=R, such that its scalar S has Ext*_B(S,S)=k[t] with |t|=2, and Ext*_B(S,B) is free on its degree-zero space as a right k[t]-module.

In particular deletion from every such B produces an ARC witness on a strictly smaller algebra, including for nonzero regular coefficients. The reverse construction applies without a regular-grade-zero or singular self-map condition, and without asking for Tor(X,X*) to vanish. One can also include 'there is a nonprojective scalar ordinary ARC simple on an algebra with deleted corner R' as an equivalent intermediate condition (with the same split scalar vertex convention).

**The general two-corner calculation.** Write X*=Hom_R(X,R). For a finite left R-module Y and left-linear f:Y→X*, put V=X⊗_R Y and take the Morita context

    A = ( R     Y   )
        ( X   k⊕V  ).

The mixed products are yx=f(y)(x) and xy=x⊗y. An elementary tensor u=x⊗y acts on X by z↦xf(y)(z), and on Y from the right by y'↦f(y')(x)y. Thus (x⊗y)(z⊗t)=x f(y)(z)⊗t, giving associativity by balancing, and scalars act by the unit. Denote the two idempotents e,p in that order. The augmentation sends the lower-right corner to k. Let M be its scalar. Assume Tor^R_{>0}(X,Y)=0. Then

    0 → X⊗_R eA → pA → M → 0

is exact: the two components of the first map are the identities on X and X⊗Y. Since eA=R⊕Y on the left, tensoring a projective R-resolution of X with eA resolves its image. All its terms lie in add(eA), so Ext_A^{>0}(M,M)=0. Applying Hom_A(−,A) gives

    0 → Hom_A(M,A) → Ap → Hom_R(X,R⊕X) → Ext^1_A(M,A) → 0,
    Ext_A^{j+1}(M,A) = Ext_R^j(X,R⊕X)   for j≥1.

Explicitly the map A p→Hom_R(X,Ae) has two components, Y→X* given by f, and k⊕V→End_R(X) given by (λ,v)↦λ id+σ(v), where σ(x⊗y)(z)=x f(y)(z). In particular Ext_A^1(M,A)=0 precisely when f is onto and End_R(X) is spanned by the identity and the projective-factor maps. Indeed if f is onto then im σ is exactly the projective-factor ideal J of End_R(X).

Conversely start with any scalar simple M at primitive p satisfying Ext_A^{>0}(M,M)=0 and A/AeA=k. Write R=eAe, X=pAe, Y=eAp. In a minimal resolution of M, the terms in positive degrees have summands only among the indecomposable projectives in add(eA). Restrict the resolution of ΩM by multiplying on the right by e. The result is a projective R-resolution of X (since Me=0). On positive projectives the evaluation (Pe)⊗_R eA→P is an isomorphism, so tensoring back yields the original resolution of ΩM. Consequently X⊗_R eA→ΩM is an isomorphism and all positive Tor_R(X,Y) vanish. The p-component recovers rad(pAp)=pAeAp=X⊗Y, and the other products are forced by f(y)(x)=yx. The same calculation proves the first-Ext criterion and the dimension shifts. If M is nonprojective with Ext_A^{>0}(M,A)=0, then X has infinite projective dimension: a finite R-projective resolution would give M finite projective dimension, contradicting the standard last-minimal-resolution test. Therefore the scalar on stable End_R(X) is nonzero, so stable End_R(X)=k. This uses no assumption on the left action of A on Hom_A(M,A).

For a given B as in 2, form the Quillen algebra A=k⊕(I⊗_B I) of the coefficient theorem, I=ker ε. Since Ext_B^1(S,S)=0, I=I²=BeB: its image modulo BeB is a nilpotent radical in the remaining local algebra, hence zero by idempotence. The canonical extension is an isomorphism on the corner e and on the two exterior modules, by the formula A=k⊕(Be⊗_R eB). To see the tensor formula elementarily, Be⊗_R eB→I⊗_B I sends be⊗ec to be⊗ec; its inverse decomposes the first factor b₁e c₁ as b₁e⊗e c₁ i₂. Independence follows by decomposing i₂ as Σdⱼ e tⱼ and rewriting each expression as Σ i₁ dⱼe⊗e tⱼ, independent of the decomposition of i₁. The map e↦e⊗e and similarly for Be,eB preserves products, and lifting p gives the same exterior modules. The coefficient theorem says M is scalar ordinary ARC. The preceding deletion now gives the required X=pBe over the exact corner R, with one nonprojective indecomposable summand up to projectives. If R is basic the deleted algebra has one fewer simple isomorphism class. This also gives the stronger necessity in any candidate B: its particular modules X=pBe and Y=eBp satisfy Tor^R_{>0}(X,Y)=0; f:Y→X* must be onto, and all residual endomorphisms are scalars. For the explicit polynomial criterion with fixed blocks, one must in addition have a nonzero central scalar annihilator line as below and quotient by it.

**Producing the central line from any stable brick.** Given X in (1), take a finite left-projective surjection P→X* (P=R⊗_k X* works without choices) and let Y=P⊕DX map to X* by that surjection and zero on DX. Then Tor_i^R(X,DX)=D Ext_R^i(X,X)=0 for i>0, so the preceding calculation applies and M has both ARC vanishings. The lower corner is local: the map k⊕V→End_R(X) is surjective and its kernel lies in V and has square zero (an element with zero action on X annihilates V on the right). If X is projective-summand-free, stable End=k implies X indecomposable by Krull–Schmidt. End_R(X) is then local with residue k, since projective-factor endomorphisms of an indecomposable nonprojective are radical and End/J=k. For X with projective summands choose its unique nonprojective summand first. The constructed A has p primitive, with residue k. Nonprojectivity of M follows also from the central line exhibited next.

Inside V take the summand X⊗_R DX. It identifies with D End_R(X) via the functional associated to Σ x_i⊗φ_i,

    λ(u) = Σ φ_i(u(x_i)),      u∈End_R(X).

It annihilates X on the right because the map from DX to X* is zero. For any y∈Y and z∈X, the product y(Σx_i⊗φ_i) lies in DX and has value λ(z f(y)(−)) on z. These rank-one endomorphisms through R span the whole projective-factor ideal J. Therefore the subspace of this summand killed by all of Y on the left is exactly D(End_R(X)/J)=Dk. Every member is killed on both sides by X,Y,R,V, by the corner positions and associativity. This determines a canonical central square-zero line kh. Dividing by it preserves eAe, eAp and pAe. The scalar cannot be projective over A, since a right-module splitting element a with augmentation 1 would have to satisfy ah=0 but ah=h.

Put B=A/kh. To compute its scalar Yoneda algebra directly, let Z=M⊗ᴸ_A B. The short exact sequence 0→M→A→B→0 and M⊗ᴸ_A M=k show H⁰(Z)=S, H⁻¹(Z)=S and all other cohomology vanishes (the scalar projection kills h). Its two-row triangle is S[1]→Z→S→S[2], with connecting class t. By adjunction RHom_B(Z,S)=k and its degree-zero unit is induced by Z→S. The long cohomology sequence gives Ext¹_B(S,S)=0 and successive multiplication isomorphisms by t from degree i to i+2 for all i≥0. This gives k[t]. Likewise Ext_A^{>0}(M,B)=0 by the short exact sequence and both original vanishings; adjunction and the same triangle with coefficient B give Ext*_B(S,B) free on its degree-zero socle. Equivalently this B has A as its Quillen algebra because all three blocks at e remain fixed.

This construction always supplies genuinely nonzero regular coefficient. From the displayed degree-zero exact sequence and dim(X⊗DX)=dim End_R(X),

    dim Hom_B(S,B) = dim Hom_A(M,A)−1
                   = dim P−dim X*+dim X+dim(X⊗_R P) ≥dim X.

Its size is dim B=dim R+2dim X+dim P+dim(X⊗P)+dim End_R(X). Take P a projective cover for the smallest version above. The elementary model with Y=P alone already constructs a scalar ARC witness from X but need not have a bilateral socle line. The DX summand produces that line without further tensor or singular hypotheses. In particular, for a scalar simple M_0 over any of the known all-field ordinary examples, taking X=M_0 gives a direct finite weak seed with positive regular coefficient from that input using these blocks, with no reference to the topological construction used initially to obtain M_0. The theorem does not produce an initial counterexample from ordinary periodic, hereditary or representation-finite data: the deletion proof shows why a corner already satisfying ARC is necessary.
