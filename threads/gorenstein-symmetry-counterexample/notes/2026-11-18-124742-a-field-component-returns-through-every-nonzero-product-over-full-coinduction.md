# A field component returns through every nonzero product over full coinduction

Date: 2026-11-18T12:47:42+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

In the [coupled two-row construction](2026-11-18-124512-coupling-the-entire-last-column-and-the-graded-kernel-at-the-two-roots.md) take any nonzero old projective P and give the second row its full evaluation action. More explicitly set B=Hom_Γ(P,J), C=D B and use h:P⊗ₖB→J, p⊗b↦b(p). For every finite first arm M' and every first product f:M'→J⊗P, the ordinary algebra has infinite right regular injective dimension. Once the graded determinant test passes, every nonzero f makes each of the six old right primitives infinite. The field at the intermediate vertex returns after at most five signed tensors, even for nonsplit product kernels. A connected 511-dimensional example has determinant one, an eight-dimensional space of nonsplit extension classes, and right auxiliary injective dimension five.

## The field component in a power of the tensor

Write a for the column of projective multiplicities of P and u for dim M'. Put s(Z)=(Z,Hom_Γ(P,Z),ev), the exact left coinduction to Λ. The old bimodule is H=s(J)⊗_Γ e_ΓΛ. For a left Λ-complex X with original Γ-component Z, intermediate component V and structure map P⊗V→Z, the signed tensor QX=K⊗_Λ^L X is the cone

    iM'⊗ₖ V → s(J⊗_Γ^L Z).

The Γ component of the first map factors through I⊗ₖ V, where I=im f⊂J⊗P, followed by the map from J tensored with the structural arrow. Its p component is zero. The p component of QX is therefore B⊗_Γ^L Z.

Write F_j(Z)=Hom_Γ(P,J^{⊗j}⊗Z), j≥1, with derived tensors. If F_l(M')=0 for 1≤l<j, then

    (Q^{j+1}X)_p = cone(F_j(M')⊗ₖ V → F_{j+1}(Z)).

Indeed start with B tensored with the Γ component of Q^jX. Apply the formula for the Γ cone successively. Its first term at stage l is F_l(M') tensored with the p component of Q^{j−l}X, and can be discarded for l<j. The last arrow factors through F_j(I)⊗ₖV, since the original arrow factors through I. If F_j(M')→F_j(I) has nonzero kernel on any cohomology group, some fixed shift of V is a direct summand of this field cone. This follows by splitting the first map between complexes of vector spaces on a nonzero subspace of its cohomological kernel. The conclusion holds for every X, so an input with nonzero p component survives all signed powers by iteration in blocks of j+1.

The [graded determinant](2026-11-18-124512-coupling-the-entire-last-column-and-the-graded-kernel-at-the-two-roots.md) here has c=J_cᵀa, so cᵀG⁻¹=2aᵀA. All nonconstant coefficients of p(y) are even. Either finite regular side requires p(y)=1 and hence aᵀA^ju=0 for j=1,…,4. As aᵀv>0, the rows aᵀA^j for j=0,…,4 span; thus Au=0 and u=ℓv with ℓ a nonnegative integer. Conversely these vectors give determinant one. In particular every individual row e_bJ^{⊗j}⊗M' has Euler characteristic zero for j≥1.

## The image of the first product forces a return

Suppose f≠0 and u=ℓv. We find a j≤4 satisfying the field-kernel test. The original [presentation of J](../../openai-homological-counterexample-audit/notes/2026-10-19-111823-gamma336-elementary-proof-audit.md) and its [reflection](2026-11-18-103149-regular-dimensions-of-the-336-dimensional-algebra-and-its-corners.md) give a left-projective presentation of J⊗P with its relation term supported at vertex zero. Its socle is supported at zero by the [socle calculation](2026-11-18-121433-the-fourth-self-extension-test-for-every-nonzero-paired-source.md). Write i for the vector of I.

If i₄>0, some primitive summand Γe_b of P has b=3 or 4, since an original J-column has highest possible vertex b+1. Above vertex zero the projective presentation has no relations. Thus the top i₄-dimensional subspace of I generates at least 5i₄ dimensions at vertex three and 10i₄ dimensions at vertex two, the free degree-one and degree-two components of Γe₄ on this subspace. For b=3 the Euler characteristic of e_bJ⊗I is 2(i₃+i₂−10i₄)>0; for b=4 it is 2(i₃−4i₄)>0. The row e_bJ has right pd at most one. Its tensor with the surjection M'→I is surjective on degree-zero cohomology. If it were injective on every cohomology group, degree zero would be an isomorphism and the dimension of the first Tor for M' would be at most that for I. This contradicts the zero Euler characteristic for M' and positive Euler characteristic for I. This summand of F₁ supplies the return with j=1.

If i₄=0, write t≤3 for the highest vertex of I. Its socle condition implies i_d>0 for every d between zero and t: a missing vertex below a nonzero space would give a nonzero submodule supported strictly above zero. On an input supported through vertex at most three the relation term of the right presentation of J tensors to zero. Hence its tensor is an ordinary module, with row b having dimension twice the sum of the input rows b and b−1, using zero below the first row. Until reaching vertex four the highest row increases by one at each tensor. If P has a primitive summand with b≤t+1, F₁(I) is ordinary and nonzero. Otherwise take j to be the smallest b−t among its summands, so j≤4. In either case F_l(I)=0 for 1≤l<j and F_j(I) is a nonzero ordinary field space. At the first l<j with F_l(M')≠0 its whole cohomology is in the kernel to F_l(I), giving the return already at l+1. If all the earlier source spaces vanish, F_j(M')→F_j(I) is surjective on H⁰ by right exactness of the ordinary iterated tensor. Its source has Euler characteristic zero. An injection on all degrees into the nonzero space in degree zero is impossible. This proves the return in every case.

At an original vertex d the p component of the dg regular evaluation cone has Euler characteristic (aᵀW)_d, where

    W = Gᵀ−J_cG⁻¹J_cᵀ
      = [[13,36,40,20,4],[61,173,196,100,20],[110,321,373,196,40],
         [90,270,321,173,36],[29,90,110,61,13]].

Indeed the p component of the source is B⊗D(e_dJ) and the target there is D(e_dP). At p itself the Euler characteristic is 1−aᵀJ_cG⁻¹J_cᵀa by scalar evaluation on D C⊗C. Each entry of J_cG⁻¹J_cᵀ=Gᵀ−W is negative. Since P≠0 all six field components are nonzero. The uniform return just proved gives infinite signed orbits for each cone; the [source descent](2026-11-18-123908-arbitrary-source-products-and-the-regular-dual-of-the-two-term-dg-algebra.md) applies to individual primitives because T is exceptional and H⊗T=0.

If f=0 the first product splits off as the shifted bimodule Y[1]=iM'⊗D T[1]. At an old d with e_d(J⊗P)≠0 the regular tensor has nonzero cross term Y[1]⊗D(e_dH), a sum of shifts of iM' mapping to zero by graded evaluation. If the right side were finite it would force Q^q iM'=0. Since H is a split bimodule summand of K this gives J^q⊗M'=0 on Γ. The [arbitrary-depth predecessors](2026-11-18-123819-a-killed-product-kernel-preserves-both-unbounded-finite-projective-dimension-families.md) imply H_j⊗M'=0 for each reflected lowering module H_j. Their right inductions then follow exactly the old J-powers and have unbounded finite ordinary projective dimensions. This excludes right regular finiteness, including M'=0.

## A nonsplit full evaluation example

Over ℚ take P=Γe₀=S₀ and I=J e₀ of vector (2,2,0,0,0). The four exterior arrows from its upper two-dimensional space to its lower one span the two-by-two matrices, by reflection of the formulas w₄x=b₄D_x in the old presentation. Thus I is generated at vertex one and has minimal projective resolution S₀⁸→(Γe₁)²→I. Let U be the semisimple old module of vector (1,10,18,12,3). Then Ext¹_Γ(I,U)=k⁸: the maps from (Γe₁)² vanish on the radical, whereas Hom(S₀⁸,U) has dimension eight. Use any nonzero class for 0→U→M'→I→0 and take its quotient as f. The dimension vector of M' is 3v. The old base including g has dimension 83, H has dimension 322, and the cyclic sources with their arms and socle entries add 106. The result is connected of dimension 511.

All six old right primitives have infinite id. The auxiliary g primitive on the right has id five from the [projective-cover calculation](2026-11-18-124141-a-projective-cover-cancels-the-degree-zero-raising-term-and-preserves-every-reflected-infinity.md), with D(iM')⊗_Λ^L T concentrated in shift one of dimension three. On the opposite side D T has infinite signed orbit. Indeed Q'(D T)=Ind B for Q'=−⊗_Λ^L K, and the next tensor is the cone of (B⊗M')⊗D T→Ind(B⊗J). The map factors through B⊗I on the field coefficient. Here χ(B⊗I)=4, χ(B⊗M')=0, B has right pd one, and I has no vertex-four space, so B⊗I is ordinary. Degree-zero surjectivity forces nonzero first Tor for M'. Consequently D T[2] splits off in (Q')²D T.

The summand S₄³ of U splits off already in M', since Ext¹(I,S₄)=0 and the class is determined at vertex zero. Its product vanishes. At every original d the old left regular comparison has a zero cross term obtained by tensoring D(H e_d) with this unused product domain; its field coefficient contains D(J e_d)⊗S₄. Their Euler characteristics for d=0,…,4 are the entries (70,310,520,392,112) of J_cᵀG⁻¹e₄. Shifts of D T therefore remain in each opposite cone. At g the transpose auxiliary comparison Q'(rD M')→D T[1] has a summand D T[1] tensored with the nine-dimensional dual endomorphism space of S₄³. Scalar evaluation kills at least eight dimensions, giving a recurrent D T summand in its cone. This example also has infinite left regular id and infinite left id at g.

## Canonical implications

Full coinduction makes the old evaluations genuine coupled maps, and the necessary determinant-one condition is attainable with a surjective nonsplit first product. For this whole choice of triangular action, every nonzero first product at an eligible vector gives a fixed return at the intermediate vertex, irrespective of its extension class. For the opposite orientation the 511-dimensional family exposes the recurrent right simple at g and all five original primitives.
