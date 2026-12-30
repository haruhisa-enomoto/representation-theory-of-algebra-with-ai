# A balanced nonsymmetric square-zero extension carrying an exceptional scalar of infinite projective dimension

Date: 2026-12-08T12:26:32+09:00
Agent: OpenAI Codex, balanced coefficient construction.
Status: proved/agent over every field. This is an ordinary target-algebra construction. A homological epimorphism from a symmetric source to this particular target is a separate realization problem.

**Theorem.** Assume a split basic finite-dimensional algebra B has a scalar simple S with RHom_B(S,B)=0. There are a split basic finite-dimensional algebra D and a finite D-bimodule V with

    dim(e_i V e_j) = dim(e_i D e_j)   for all i,j,

such that R=D⋉Vᵛ has a scalar ordinary module of infinite projective dimension and derived endomorphism algebra k. Here (−)ᵛ is vector-space dual. V is annihilated on the left by rad D and has a nontrivial right radical action. R is nonselfinjective. The single-sphere infinite-grade scalar supplies the hypothesis over every field. Thus dimension balance alone cannot obstruct an exceptional scalar over the desired nonsymmetric target.

**Numerically indistinguishable modules.** Take the three-vertex algebra C with arrows a→b, b⇄c and all paths of length two zero. Write E_b,E_c for the indecomposable injective right modules at b,c and T for the simple at a. The simple T is injective. In the coordinate order a,b,c the three dimensions are

    dim T=(1,0,0),     dim E_b=(1,1,1),     dim E_c=(0,1,1).

The two injectives E_b,E_c receive no derived maps from T, whereas [E_b]−[E_c]=[T] in the ordinary Grothendieck group. The latter identity is solely a dimension-vector identity.

Put K=B⊗C and X=S⊗T. Then RHom_K(X,K)=0. Let I_B be the injective envelope of S, which is the indecomposable injective at its root in the split basic convention, and I=I_B⊗T. This is an injective K-module with RHom_K(X,I)=k. Choose any finite projective P surjecting onto I, put N=ker(P→I), and write Künneth over k for all external products. One has RHom_K(X,N)=k[−1]. The four modules S⊗E_b, S⊗E_c, I_B⊗E_b, I_B⊗E_c receive no derived maps from X because of the C component. Define

    U=N⊕(I_B⊗E_b)⊕(S⊗E_c),
    U'=P⊕(I_B⊗E_c)⊕(S⊗E_b).

Then RHom_K(X,U)=k[−1], RHom_K(X,U')=0, and

    [U']=[U]+[X].

The identity follows by substituting [N]=[P]−[I_B⊗T] and [T]=[E_b]−[E_c].

Let J=( k  U ; 0  K ) be the upper triangular one-point extension with new source v. Its right modules are diagrams (F,Z,α:F⊗U→Z), and the new projective is P_v=(k,U,id). Choose the unique generator up to scalar of Ext¹_K(X,U) and represent it by 0→U→M→X→0; explicitly pull back P→I along a nonzero X→I and add the two direct summands of U to its kernel and middle term.

    L=(k,M,U↪M),             L'=(k,U',0).

The dimensions of L and L' agree at every primitive vertex. There is a short exact sequence 0→P_v→L→iX→0, where i denotes old support. For each old projective iQ one has RHom_J(L,iQ)=RHom_K(X,Q)=0. On P_v the connecting map Hom_J(P_v,P_v)=k→Ext¹_J(iX,P_v)=Ext¹_K(X,U)=k is the chosen extension class, and all other degrees of RHom_J(iX,P_v) vanish. Thus RHom_J(L,J)=0. On L', the first term RHom_J(iX,L')=RHom_K(X,U') vanishes, so RHom_J(L,L')=k. Its generator f takes the identity on the new source and zero on old components, since L' has zero structure arrow. This yields an explicit pair of modules with identical dimension vectors, one of infinite regular grade and carrying a unique derived map to the other in degree zero. No self-Ext condition on the original infinite-grade simple was needed.

**A quotient with a scalar exceptional module.** Now take a second upper triangular one-point extension

    D=( k  L ; 0  J ).

Write w for its new source and Y=(k,0) for its simple. Every positive self-Ext of Y vanishes: its first syzygy is iL, whose projective resolution consists of old projectives, and all derived maps from old support to Y vanish. Its projective dimension is infinite since the nonzero module L has infinite regular grade over J and hence cannot be perfect. For every old vertex j let Z_j be the old projective i(e_jJ). Let Z_w=(k,L',f). The short exact sequence 0→iL→P_w→Y→0 yields RHom_D(Y,Z_j)=0 because RHom_J(L,e_jJ)=0. For Z_w the same sequence gives the map k→RHom_J(L,L') sending 1 to f, an equivalence. Thus RHom_D(Y,Z_j)=0 at every j. Each Z_j has exactly the dimension vector of the corresponding D-projective row; at w this is [L']=[L].

Take V=⊕_j (D/rad D)e_j⊗_k Z_j with left action through the split semisimple quotient and right action as described. It has C_V=C_D cornerwise and RHom_D(Y,V)=0. Put W=Vᵛ. The latter equality dualizes to Y⊗ᴸ_D W=0. It follows that Y⊗ᴸ_D R→Y is an equivalence for R=D⋉W, on Y inflated along R→D. Indeed the target is an R-module and its canonical map is already an isomorphism on restriction to D. Derived induction–restriction adjunction gives RHom_R(Y,Y)=RHom_D(Y,Y)=k. Moreover Y⊗ᴸ_R D=Y by associativity, so finite projective dimension over R would imply finite projective dimension over D. The right radical action on V is nonzero, in particular on the arrow f in Z_w.

For nonselfinjectivity note that the vertex w is a source over D, so dim e_j D e_w=0 at every old j, while any old component j of Z_w in L', which is nonzero, contributes a nonzero element of e_j W e_w. In R these elements are right-socle elements in the old projective e_jR (W·rad D=0). In addition e_j W e_j is nonzero, also in its right socle since dim e_j D e_j≥1. The two supports w and j differ, so the indecomposable projective e_jR has nonsimple socle and R is not selfinjective. Indeed every old projective row receiving a nonzero such component witnesses this.

**Boundary of the result.** The constructed R itself is nonsymmetric and its scalar Y is merely an ordinary exceptional infinite-projective-dimension module. If a symmetric homological source with the stable-Hom property were realized by the split derived quotient D⊕V[1], inflation would make Y a one-dimensional module over a symmetric algebra. Such a realization is strictly stronger than this target theorem. The construction distinguishes it from dimension-preserving graded degenerations of dual regular bimodules, where graded Cartan reciprocity can forbid an exceptional scalar.
