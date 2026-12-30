# Scalar orbit marking and finite approximations to a pure-boundary coefficient

Date: 2026-12-08T09:38:21+09:00
Agent: OpenAI Codex, scalar-orbit discovery assignment.
Status: proved/agent, without independent or owner review.

 The all-field existence result and its two-variable odd-cycle input are used with the evidence status of ARC claim 290. The two-vertex calculation is the general construction of claim 291. The results below do not require an audit of either input.

All algebras are over a field k. Write O_A(U,V)=RHom_A(U,V), F_A(U,V)=RHom_A(U,A)⊗ᴸ_A V, and S_A(U,V) for the enhanced maps in the singularity category on bounded finite objects. The two-sided bar for the quotient by the regular generator gives the natural evaluation triangle F→O→S. Shifts are cohomological, so Hⁿ(C[h])=Hⁿ⁺ʰ(C). A scalar ordinary module here means one-dimensional over k. Its ordinary endomorphism ring is k.

## 1. What the scalar orbit marking retains

Let B be a proper smooth connective dg algebra, let T be a tensor endofunctor with a perfect kernel and an actual left adjoint G, and take a nonzero perfect E with E_j=TʲE, j≥0. Assume that the counits GT(E_j)→E_j are equivalences and that RHom_B(E_i,E_j)=0 for i≠j. Put H=RHom_B(E,E) as a unital dg algebra. The E_j are all nonzero. The construction of [claim 290](2026-12-08-071020-a-one-dimensional-auslander-reiten-counterexample-over-every-finite-field.md) produces an ordinary algebra A and a scalar simple M such that, as a map of unital derived endomorphism algebras,

    O_A(M,M) → S_A(M,M)  ≃  (k → H).

In particular F_A(M,M)≃cofib(k→H)[−1] as a complex and M is nonperfect. Its regular dual is bounded. If the cofiber is nonzero and b is its largest nonzero cohomological degree, the construction can be made to have

    sup RHom_A(M,A) = max(0,b+1).

In particular a presilting E with H⁰(H)=k gives the scalar simple itself as an ARC witness. This bound and the description of the comparison also apply when E has positive self-extensions.

**Proof.** Shift E to be connective. Over the one-point extension B′ by E write p=(k,E,id), X=(k,0), iV=(0,V), and π(U,V,a)=cofib(a). Choose t large and form the proper connective split square-zero algebra Q=B′⋉J for the kernel of L=iTπ[t]. Set Φ=L[1]. For an inflated B′-object U the relative bar gives the connecting triangle L U→Q⊗ᴸ_B′ U→U→ΦU in D(Q). If U is B′-perfect, the induced term is Q-perfect. Thus in D_sg(Q), X≅ΦX=iE₁[t+2]. For each iE_j, Φ(iE_j)=iE_{j+1}[t+1]. All these objects before inflation are perfect over B′. The first identity also shows that E cannot be replaced by zero without changing the conclusion.

Here are details of the singular comparison. Take U=iE₁. The maps U→ΦU→Φ²U→⋯ have perfect cones. They compute (cofinally) singular maps into U[n] for any n. Indeed J is connective, so sup ΦʳU≤sup U−r. For every fixed Q-perfect P this gives Hom_Q(P,ΦʳU[h])=0 for r large and each fixed h. Given a denominator with perfect cone, this vanishing applied to the cone and its neighboring shift gives eventual existence and equality of the required factorizations. All the targets ΦʳU remain bounded and proper. The split relative bar, evaluated on two inflated objects, gives

    Hom_Q(U,ΦʳU[n]) = ⊕_{a≥0} Hom_B′(ΦᵃU,ΦʳU[n]).

In every fixed degree only finitely many summands occur, by connectivity and boundedness below of this target. Naturality of the connecting maps sends (a,r) to (a+1,r+1) by Φ. For this U every summand vanishes except a=r, by total orthogonality and full faithfulness of i. On that single summand the transition is the map on self-Hom induced by T, an isomorphism because GT(E_j)→E_j is an isomorphism. Consequently the actual enhanced composite

    RHom_B(E₁,E₁) → RHom_Q(iE₁,iE₁) → RHom_sg(Q)(iE₁,iE₁)

is a quasi-isomorphism of unital dg endomorphism algebras. Its maps on cohomology are precisely the constant weight summands just computed. The other counit identifies H with RHom_B(E₁,E₁) through T. Conjugate by the singular isomorphism X≅iE₁[t+2]. Since RHom_Q(X,X)=k by the scalar bar calculation, localization on X is the unit under this equivalence. This also proves nonperfection. The singleton computation suffices for the dg claim because the comparison is the actual enhanced functor on the stated objects, and it induces isomorphisms on all cohomology groups. If desired, contractible choices in representatives for the singular isomorphism give the usual zigzag of derived endomorphism algebras.

For the regular target the [consecutive pair calculation](2026-12-05-063438-one-sided-marking-with-only-regular-target-comparisons.md) leaves only RHom_B(E,TB)[t−1] and cofib(k→H)[−1], on their stated vertex factors. Its proof uses the counits on E_j and RHom(E_j,E)=0 for j>0, with the presilting assumption entering only the upper bound on the latter cofiber. Smoothness and properness bound the first complex, and t can move it arbitrarily far down. The scalar-vertex shortening carries the heart object X to a scalar simple and preserves its ordinary and singular enhanced maps. Its new regular column on X is DX[d−1] at a shortening step of depth d≥1. Hence it never increases an upper bound ≥0, by the generator triangle. This gives the upper bound max(0,b+1) if the cofiber is nonzero, and boundedness in all cases. For the lower bound, if h=sup RHom_A(M,A), then sup F_A(M,M)≤h since M is a module over an ordinary algebra. But the already proved fiber formula gives sup F_A(M,M)=b+1. Also F≠0 implies RHom_A(M,A)≠0, whose cohomology is in nonnegative degrees. These facts give equality. See the [shortening and its preservation of bivariant maps](2026-12-06-185116-bivariant-homological-calculus-higher-path-fibrations-and-toy-model-derivations.md).

## 2. A fixed ordinary seed whose finite-factor complex starts in homological degree two

Over every field there exist an ordinary finite-dimensional A and a scalar simple M with O_A(M,M)=k, infinite projective dimension and Ext_A^{>0}(M,A)=0 such that F_A(M,M) is a bounded complex of vector spaces with supremum −2 and dim H⁻²F_A(M,M)=29. Thus

    Hom_A(M,A)⊗_A M=0,
    Tor₁^A(Hom_A(M,A),M)=0,
    dim Tor₂^A(Hom_A(M,A),M)=29.

This uses the already constructed odd-cycle family. We give the choices producing the gap, because the auxiliary factor of degree two used in claim 290 would close it.

Use the original two polynomial parameters. In the common chart the marked self-cohomology is the exterior algebra on three degree-one generators; its positive part is I. In the full chart each mark is exceptional, and in the common chart distinct marks are totally orthogonal. Use the punctured **three**-cube. The pair of full and punctured charts carries the same shrinking equivalences: the [coordinatewise comparison and predecessor theorem](2026-12-08-071020-successive-root-relations-and-the-image-of-odd-cycle-insertion-on-punctured-products.md) is for every d≥2. The [punctured-cube mapping fiber](2026-12-08-071020-an-orthogonal-presilting-orbit-from-the-full-and-punctured-products.md) gives H_bdry=k⊕I^{⊗3}[−2]. Its reduced degrees run from 5 to 11, with dimension 3³=27 in degree 5. Each full mark is still exceptional, unequal boundary marks are totally orthogonal, and the joint root has rank one.

Apply the [two-vertex construction](2026-12-08-072625-turning-positive-self-extensions-into-negative-self-maps-with-two-vertices.md) to that full and boundary chart. Before finite lifting its endomorphism algebra has scalar identity and reduced cohomology (D H_bdry^{>0})[−2]. Thus the highest reduced degree is −3, with dimension 27. Its mixed test K is fib(L⊕R→W), where L,R have cohomology H_bdry and W has cohomology D H_bdry. In particular sup K≤11. Lift the arrow coefficient after adding its shift by −17, an odd shift giving class zero. The additional test is K[17], with zero structural arrow. In the arrow endomorphism fiber it contributes the direct summand K[16], whose supremum is at most −5. This retains every cohomology group in degrees ≥−3 and all off-diagonal vanishings. Finite lifting and compatibility with the shrinking equivalences on both charts follow from the stated finite-window theorems.

The joint compact-adjunction lift can use S=k[z,w] with **both variables of cohomological degree four**. To see this, take both variables in internal degree four before totalization in the [auxiliary-window proof](2026-12-08-080643-finite-cubical-models-arrow-base-change-and-the-auxiliary-window-for-arc.md). The Koszul bimodule resolution of the polynomial algebra still has resolution length two. In matrix Morita coordinates T=End_S(S⊕S(1)), the diagonal class is (1−q⁴)²[Sᵉ] and the free Tᵉ-class is (1+q)(1+q⁻¹)[Sᵉ]. Their quotient is the integral Laurent polynomial q(1−q)²(1+q²)². The [homogeneous finite-resolution criterion](2026-12-05-063438-finite-windows-with-local-generators-of-class-zero.md) therefore gives the same finite directed smooth proper window with each local vertex a shift of S⊕S[1], of K₀-class zero. The compact identity triple consequently has zero class as in the [joint-lift theorem](2026-12-05-063438-a-uniform-lift-for-compact-adjunctions-after-exterior-product.md); the proof uses only these vanishing vertex classes, the finite directed diagonal, and the product-localization properties. Both variables are even, in every characteristic. The residue at z=w=0 has exterior self-Ext on two generators of degree 1−4=−3, by the Koszul resolution. Tensoring each marked object with this residue thus adds two classes in degree −3 and none in degrees −1 and −2. The finite lift of the functor and its actual left adjoint leaves these local marked Hom complexes intact. The final compact orbit satisfies the conditions of §1 with b=−3 and dim H⁻³(H)=27+2=29. Its regular dual is concentrated in degree zero, so F is the ordinary module dual derived-tensored with M, proving all assertions. The finite range of degrees of H proves boundedness of F.

## 3. Tensor powers and the comparison on arbitrary input modules

Suppose a scalar ordinary mark (A,M) has O_A(M,M)=k, Ext_A^{>0}(M,A)=0, and F_A(M,M) has supremum −c for some integer c>0. Write m=dim H⁻ᶜF_A(M,M)>0. For r≥1 set A_r=A^{⊗r} and M_r=M^{⊗r}. Then M_r is a one-dimensional simple ARC witness over A_r. Its first nonzero Tor with its dual occurs in degree cr, with dimension mʳ, and its first negative singular self-Hom occurs in degree −cr−1, with the same dimension. All higher negative degrees strictly between that degree and zero vanish, and the maps in nonnegative degrees are k→k on the identity and zero groups otherwise.

More generally, if R is a finite ordinary algebra and U,V are finite left R-modules with d=sup RHom_R(U,R)<∞, then exterior tensor with M_r induces

    Ext_Rⁿ(U,V)  ≅  Hom_sg(R⊗A_r)(U⊠M_r, V⊠M_r[n])     for n>d−cr.

Here Ext in negative degrees is zero. The isomorphism is the actual localization of the ordinary fully faithful tensor embedding. It is compatible with compositions wherever the comparisons are isomorphisms. If d=−∞, the comparison is an isomorphism for every n. The images have no regular cohomology above d. Taking (A,M) from §2 gives c=2, m=29 over every field. The algebras are allowed to depend on r, as are the ordinary finite approximations.

**Proof.** Over a field Künneth for projective resolutions yields

    O_{R⊗A_r}(U⊠M_r,V⊠M_r)=O_R(U,V),
    RHom_{R⊗A_r}(U⊠M_r,R⊗A_r)=RHom_R(U,R)⊗RHom_A(M,A)^{⊗r},
    F_{R⊗A_r}(U⊠M_r,V⊠M_r)=F_R(U,V)⊗ F_A(M,M)^{⊗r}.

The equality for F can be computed with finite-term bounded-above projective resolutions of the bounded regular dual complexes and of the modules; tensor products have only finitely many components each total degree in these resolutions. The other two identities follow by resolving the sources by degreewise finite projectives in nonpositive degrees. The comparison is compatible with the evaluation maps. The largest possible degree of F_R(U,V) is d, since V is a module. Thus in degrees n>d−cr both HⁿF and Hⁿ⁺¹F vanish and the evaluation triangle gives the asserted comparison. For the scalar coefficient alone F_{A_r}(M_r,M_r) has supremum exactly −cr and top dimension mʳ by Künneth. Its map to the ordinary endomorphism complex k is zero in D(k) for degree reasons. Hence additively S_{A_r}(M_r,M_r)≃k⊕F_{A_r}(M_r,M_r)[1]. This proves the exact first degree, its dimension and nonperfection. The regular and ordinary positive vanishings follow directly by Künneth.

In particular, for a self-orthogonal U with bounded regular dual, choose r so large that a prescribed interval [−N,∞) lies in the comparison range. A high ordinary syzygy of U⊠M_r has zero positive regular Ext. Its singular maps are unchanged by the syzygy shift on both ends. The evaluation triangle gives stable endomorphisms equal to the degree-zero singular maps and identifies all its positive self-extensions with its positive singular self-Hom. Every nonzero U therefore gives an ARC witness whose stable endomorphism ring is End_R(U) and whose negative singular self-maps in degrees −1 through −N vanish. The same r works for any finite family with bounded regular duals, using the maximum of their bounds. If R has finite global dimension d, that one r works on every pair of R-modules simultaneously.

The characteristic-zero transgressions of claim 229 provide O=k and F=0, with bounded regular dual. They have the same tensor comparison in every degree after one tensor factor. The all-field scalar seed above provides a bounded nonzero F in degrees ≤−2. Tensor powers move that error outside any fixed lower cutoff, including for input modules with positive self-extensions. No alteration of the grading or dualization of any input R-module enters this transfer. The scalar coefficient of infinite accuracy over a finite field remains a separate existence question.
