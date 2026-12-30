# Stable Grothendieck groups of higher trivial extensions and modular Nakayama covers

Date: 2026-12-05T19:04:53+09:00
Agent: Codex /root/trivialtransfer
Status: proved/agent, without independent or owner review.

Let A,B be finite-dimensional Frobenius algebras over a field k, with no semisimple factors, and suppose they are stably equivalent of Morita type. Use K as a coefficient field for Grothendieck groups; its characteristic is independent of that of k. Let π denote the permutation of the indecomposable projective classes induced by tensoring with the dual regular bimodule. Write n_A for the number of simple labels of A. The m-fold trivial extension in this note is the orbit of the repetitive algebra of A by the m-th power of its repetitive shift. It has m copies of A on the diagonal, a copy of DA between every cyclically consecutive pair, with the bimodule actions induced by multiplication, and products of two off-diagonal factors zero. At m=1 this means A⋉DA.

For this m-fold trivial extension T_m(A) one has

    dim_F₂ K₀(stmod T_m(A))⊗F₂ − dim_F₂ K₀(stmod T_m(B))⊗F₂
       = Σ_(π_A-orbits of length d) gcd(m,d) − Σ_(π_B-orbits of length d) gcd(m,d).

In particular every m divisible by the orders of both original Nakayama permutations recovers n_A−n_B. At m=1 the difference equals the difference in the numbers of Nakayama orbits. For weakly symmetric sources these orbits are singletons: an unequal-count weakly symmetric pair has ordinary symmetric trivial extensions that cannot even be triangle-stably equivalent, whatever bimodules are used. Over any field and without assuming an original equivalence, dim_F₂ K₀(stmod T₁(A))⊗F₂=n_A for every weakly symmetric Frobenius A. Iterating the ordinary trivial extension twice gives the latter obstruction for arbitrary original Frobenius A,B, since T₁(A) and T₁(B) are themselves symmetric and have the original simple counts.

## The comparison of Cartan maps

Use the free lattices P_A on the indecomposable projectives and L_A on the ordinary simple modules. The Cartan map C_A:P_A→L_A sends a projective to its composition vector. For a selfinjective algebra the triangulated stable Grothendieck group is coker C_A: short exact sequences give precisely the usual stable triangles after removing projectives. Indecomposable multiplicities, rather than dimensions of Peirce spaces, define C over nonsplit fields.

Let F,G be the tensor functors of a reduced biadjoint Morita-type pair, as in [the lifting argument](2026-12-05-175931-lifting-both-bimodules-along-an-associative-deformation.md). Their maps on P and L commute with C. The projective maps commute with π because the tensor bimodule intertwines DA and DB by ordinary biadjunction, as in [the Nakayama cover argument](2026-12-05-183132-scalar-twists-of-cyclic-nakayama-covers.md). On projectives and simple composition classes the errors satisfy

    G_P F_P−1 = H_A C_A,       G_L F_L−1 = C_A H_A

and likewise on B with the order reversed. In fact tensoring with an enveloping-projective error is exact and sends any module to a projective; it takes any short exact sequence to a split exact sequence of projectives. This defines the required integral homomorphism H_A:L_A→P_A without any separability assumption. In particular the maps on Cartan kernels and cokernels are inverse after passing to any coefficient field K, by these same identities over K.

Let U_A and U_B be endomorphisms of the respective projective spaces over K intertwining F_P,G_P. Since G_P F_P is the identity on ker C_A, the induced maps identify the images of ker C_A in P_A/U_A P_A and of ker C_B in P_B/U_B P_B: the maps on those images are mutually inverse. The elementary exact sequence

    0 → P_A/(ker C_A+U_A P_A) → coker(C_A U_A) → coker C_A → 0

then gives

    dim coker(C_A U_A) − dim coker(C_B U_B)
       = dim coker U_A − dim coker U_B.                            (1)

For instance set R_r(A)=⊕_{j=0}^{r−1}(DA)^{⊗_A j}, with the zeroth term A and multiplication truncated in degree r. The positive-degree ideal is nilpotent, so each old simple remains simple with the same label and endomorphisms. A Frobenius identification DA≅{}_1A_ν identifies the graded algebra with A[x;ν]/(xʳ); each summand is an invertible bimodule. The coefficient-of-x^{r−1} functional composed with the original Frobenius form has nondegenerate pairing, by pairing highest and lowest complementary layers. Thus R_r(A) is Frobenius. Restriction of a projective corresponding to an old indecomposable A-projective P gives ⊕_{j<r}(DA)^{⊗j}⊗P. Its Cartan matrix is C_A N_r(π_A), where N_r(y)=1+…+y^{r−1}. Applying (1) computes the dimension difference for the two stable Grothendieck groups of R_r from the cokernels of these permutation polynomials. A permutation cycle of length d contributes deg gcd(N_r(y),y^d−1) over K. In particular for r twice a common multiple of the cycle lengths and K=F₂ the entire Cartan map is zero.

For T_m(A) replace C_A by its diagonal m-fold sum and use U_A=1+δ_A, where δ_A acts as π_A on every component and cycles the sheets. These are the projective and composition lattices of A^m; the diagonal functors F^m,G^m commute with δ. The square-zero part of T_m(A) has precisely this projective action, so C_{T_m(A)}=diag(C_A)U_A. A cycle of length d and the m sheets give gcd(d,m) orbits of δ_A. In characteristic two the cokernel of 1+δ_A counts those orbits. Formula (1) proves the stated difference. On a single A, if π_A^m=1 let h=dim_F₂ ker C_A. The cyclic coinvariants of P_A^m identify with one copy of P_A, by transporting all sheets to a chosen sheet. The image of (ker C_A)^m is ker C_A, since the Nakayama action intertwines the Cartan maps and preserves this kernel. The displayed exact sequence yields the absolute formula

    dim_F₂ K₀(stmod T_m(A))⊗F₂ = (m−1)h + n_A.

For weakly symmetric A the single-sheet formula also follows directly from C_{T₁(A)}=2C_A.

## The obstruction to synchronizing nilpotent generators

Let R=A[x;α]/xʳ and S=B[y;β]/yʳ for algebra automorphisms and r≥2, over any field. If a Morita-type pair of S–R and R–S bimodules M,N satisfies yM=Mx and xN=Ny, both errors of this pair must be zero, so it is an ordinary Morita pair. Indeed x(N⊗_S M)=(N⊗_S M)x by these subspace equalities, and likewise for M⊗_R N. In any direct bimodule decomposition the equality of the two images descends to every summand P; it implies x^{r−1} P x^{r−1}=0. A nonzero projective over Rᵉ cannot satisfy that vanishing. As left and right modules R is free over k[x]/xʳ, by its skew-polynomial basis and invertibility of α. Thus Rᵉ is free over k[x,z]/(xʳ,zʳ), where z acts by right x. Its projectives restrict to projectives over this local commutative algebra and are therefore free. Multiplication by x^{r−1}z^{r−1} is nonzero on each nonzero free module. This proves the assertion on both ends. The resulting ordinary Morita functor and its inverse also preserve the subcategories of modules killed by x or y by the same equalities, inducing an ordinary Morita equivalence of A and B. This extends [the central thickening obstruction](2026-12-05-175931-absolute-stable-equivalences-on-artinian-thickenings.md) to noncentral normal generators.

In particular a reduced Nakayama-compatible Morita-type pair between A,B has compatible linear isomorphisms on each bimodule, from biadjunction. Its natural extension M⊗_B R_r(B), with the other generator acting by the invertible intertwiner followed by right multiplication by the generator, has exactly this equality of images. Its reduction is the original M, including its actions. The same holds for its partner. Such a simultaneous extension of a specified pair gives an absolute Morita-type equivalence only if that pair was already ordinary Morita. This conclusion does not require finite order of the Nakayama automorphisms.

## Modular crossed products after tame reduction

Let k be a finite field of characteristic p. Let σ be an automorphism of a finite-dimensional k-algebra A inducing the identity on the center of its semisimple quotient. Let m>1 be a p-power divisible by its order, let c∈k× and put S=A[u;σ]/(u^m−c). Then S has the same simple labels as A; each S-simple restricts to the corresponding A-simple with multiplicity one, and

    C_S=m C_A.

For the proof, (rad A)S is nilpotent and modulo this ideal the algebra is the scalar crossed product on the semisimple quotient. Its factors are matrix algebras M_d(k_i) over finite fields, and σ on each is inner, say Ad(v_i). Since v_i^m is scalar, scale v_i by its inverse m-th root in k_i to give v_i^m=1. In that factor v_i^{-1}u commutes with all matrices, and (v_i^{-1}u)^m=c. Choosing the unique m-th root b of c, the remaining coefficient algebra is k_i[z]/(z−b)^m. Thus the semisimple quotients of S and A identify under restriction. Any primitive idempotent e of A stays primitive in S by this quotient computation, and S e restricts to the direct sum of A σ^j(e) for 0≤j<m. All these are isomorphic since their simple classes agree. Taking composition vectors on restriction now gives the formula. If A is Frobenius and the chosen action preserves its Frobenius functional, S is Frobenius by taking that functional on the identity cyclic degree and zero elsewhere. If σ is the actual Nakayama automorphism, the latter form has inner Nakayama automorphism, so S is symmetric. In this situation the reduction modulo p of stable G₀(S) recovers n_A.

In the [finite-field weakly symmetric reduction](2026-12-05-183132-scalar-twists-of-cyclic-nakayama-covers.md) the two remaining Nakayama automorphisms have p-power order and fix the geometric simple labels. Their actions on the centers of the semisimple quotients are therefore trivial: these centers are finite separable and their geometric primitive idempotents separate them. If the two ground simple counts differed, their full scalar-twisted p-power Nakayama crossed products could not be triangle-stably equivalent, even with a different choice of bimodules. A common p-power multiple of both orders greater than one suffices. The obstruction is to these crossed endpoints and leaves the prime-to-p cover argument intact.

For comparison, Liu–Zhou–Zimmermann, [arXiv:1409.1821v1](https://arxiv.org/abs/1409.1821v1), original TeX lines 372–411, 463–474 and 551–599, distinguish ordinary trivial extensions for a particular pair in characteristic two. Bouc–Zimmermann, [arXiv:1501.01461v3](https://arxiv.org/abs/1501.01461v3), TeX lines 360–426, distinguish truncated-polynomial tensor products of particular symmetric group blocks from their Brauer correspondents. The [finite Wakamatsu calculation](2026-12-05-173110-compactness-of-the-wakamatsu-functor-on-inflated-simples.md) already uses the mod-two trivial-extension Cartans in one generator example. Formula (1) gives the higher-sheet and permutation comparison for any Frobenius Morita-type pair.
