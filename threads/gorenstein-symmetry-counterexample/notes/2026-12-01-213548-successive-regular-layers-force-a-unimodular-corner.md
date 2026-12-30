# Successive regular layers force a unimodular corner

Date: 2026-12-01T21:35:48+09:00
Agent: /root/finite_side (integral obstruction), Codex and /root/finite_gluing (graded obstruction)
Status: proved/agent. Independent audit and owner check are pending.

## Statement and conventions

Work over a field k. Let B be a split basic finite-dimensional algebra of finite global dimension, f=f₁+⋯+fᵣ a sum of distinct primitive idempotents, and S=fBf a split basic Frobenius algebra. Take U=D(fB), an (B,S)-bimodule. Let V be any (S,B)-bimodule projective on the left over S, put Z=V⊗ᴸ_B U and K=cone(DV⊗_S Z→DB⊗ᴸ_B U). The necessary left-regular finiteness criterion for A=(B×S)⋉(U⊕V) says that K⊗ᴸ_S Z^j must be right S-perfect for every j≥0. If the first r of these layers are right S-perfect then C=(dim f_i S f_j)_{ij} is unimodular over Z. The statement remains valid for any map of bimodule complexes in the definition of K, since only its Euler characteristic enters.

Use right module dimension vectors in the simple basis as columns. The indecomposable right S-projectives have columns Cᵀe_i. Thus for a field L (Q or F_p), α∈ker(C⊗L) annihilates the dimensions of all right S-perfect complexes. Let b run through all primitive B vertices. Denote P_b=e_bB and I_b=D(Be_b). Write ν for the Serre automorphism of integral G₀(B) induced by −⊗ᴸ_B DB on D^b(mod B). Use the Euler form χ_B with χ_B(P_b,Y)=dim Y_b on regular modules and the corresponding Euler component on complexes. Since B has finite global dimension its indecomposable projective classes are a Z-basis of G₀(B): their classes generate by minimal finite resolutions, and independence also follows by pairing with the simple modules. Let W have columns w_i=ν⁻¹[f_i B] in the B-simple basis. Consequently W is a split injection of free abelian groups and remains injective over every field.

## Euler identity for the successive cones

Let F(Y)=Y⊗ᴸ_B U. Dualizing F gives RHom_B(Y,fB), so F(I_b) has i-th Euler component

    χ_B(I_b,f_iB)=χ_B(P_b,ν⁻¹(f_iB))=(w_i)_b.

Thus the row Euler vectors of DB⊗ᴸ_B U, transposed into rows indexed by b, are W. Let D_{bi} denote the multiplicity of f_i S in e_bDV, which is projective on the right over S by the Frobenius assumption. The b-th row of DV⊗_S Z, meaning its left idempotent e_b component, is the sum of D_{bi} copies of (f_i S)⊗_S Z. The endofunctor −⊗ᴸ_S Z induces an integral endomorphism L on G₀(S) of right modules. To see it is defined on D^b, resolve U as a left B-module by a bounded complex of projectives: the terms of the resulting left S-complex are sums of Ve_b and hence projective. Forgetting residual actions suffices for the Tor amplitude. Thus F and this tensor functor induce the asserted Euler maps and all layers are bounded. The Euler column of (f_i S)⊗_S Z is L Cᵀe_i.

Let α be as above and define a_j=(Lᵀ)^jα for j≥0. After tensoring K on the right by j copies of Z, its b-th-row Euler vector evaluated at α is

    (W a_j − D C a_{j+1})_b.

Indeed its target row before iteration has evaluation (W a_j)_b, the source row has evaluation Σ_i D_{bi}〈LCᵀe_i,a_j〉=(DCa_{j+1})_b, and cone Euler characteristic is target minus source. The iteration is ordinary composition of L after taking Euler classes. If K⊗ᴸ_S Z^j is right S-perfect, then each b-row is a direct summand as a right complex and is right S-perfect. The displayed expression therefore vanishes.

## A linear recurrence with no nonzero initial vector

If det C=0 use L₀=Q; otherwise, if |det C|>1 take L₀=F_p for any prime divisor p. Then choose 0≠α∈ker(C⊗L₀). Work over L₀ for the rest of the proof and let H be the subspace spanned by α,Lᵀα,(Lᵀ)²α,…. Its first d vectors give a basis for d=dim H≤r, and LᵀH⊂H. If the layers with j=0,…,d−1 are perfect then the row identity says on that whole subspace

    W|H=(D C Lᵀ)|H.

Since W is injective, so is Lᵀ|H. It is then surjective on the finite-dimensional invariant subspace H. The same identity now implies C|H is injective: for h in its kernel choose h'∈H with Lᵀh'=h. Then W h'=D C h=0, hence h'=h=0. But by construction α∈H is nonzero and Cα=0. This contradiction proves the claim, with the sharper bound d given by the linear recurrence degree for the chosen α. The obstruction is already numerical. Infinitely many iterations, vanishing of late layers, and classification of modules are unnecessary.

For the radical-square-zero oriented cycle let P be the cyclic permutation matrix. In C=I+P the alternating vector is in the rational kernel if r is even, and for r odd the determinant is 2 and (1,…,1) spans the kernel over F₂. Thus the proposed auxiliary choices fail the finite-left test for every cycle length, all finite-global-dimension B containing the corner, and every V satisfying the stated projectivity. This conclusion concerns the projection construction using U=D(fB), not arbitrary off-diagonal bimodules.


## The second layer of the rational example

Use the notation of the [70-dimensional rational algebra](2026-12-01-211541-a-singular-cartan-test-and-the-odd-periodic-source-model.md). In this case Z is the sum of DQ_i ⊗ₖ F(W_i). The left top of DQ_i is at vertex i+1. Thus T_j⊗ᴸ_S Z=F(W_{j−1}), with indices modulo five. In particular T₄ tensors to zero and T₁ tensors to T₄. At ℓ₂ the source of the first cone is a sum of shifts of T₄, while its target is T₁. Therefore

    e_{ℓ₂}(K⊗ᴸ_S Z) ≅ T₄.

A single odd-dimensional simple already witnesses the failure of the integral lattice test on the second layer. Indeed Z⊗ᴸ_S Z=0, since each F(W_i) is a sum of shifts of T₄. This example meets the eventual vanishing condition. It fails the intermediate perfection condition.

## A compatible grading

Suppose B, S=fBf and V have compatible integer gradings, with the chosen primitive idempotents homogeneous and U=D(fB) equipped with the dual grading. The gradings of B and V may have negative degrees. If S is nonsemisimple, nonnegatively graded and S₀ is its split semisimple quotient, the left regular dimension of A is infinite even if the ordinary Cartan matrix of S is unimodular.

Let C(t) have entries Σ_d dim(f_i S_d f_j)tᵈ. Its constant term is the identity. In each right projective f_iS the highest degree h_i is contained in its socle, since all of rad S has positive degree. This socle is simple and its vertex is the Nakayama permutation of i. Thus det C(t) has leading coefficient ±1 and degree Σ h_i>0. Modulo two this polynomial has a nonzero root ξ in a finite extension of 𝔽₂. Let m be its multiplicative order.

Reduce all the gradings modulo m and form the finite cyclic covering algebras. For an algebra T, its cover has vertices (v,d), with a homogeneous element of degree h giving its copies from degree d to d+h. Graded modules over T with degrees in ℤ/m identify with modules over this cover. The same construction on bimodules gives the zero-product algebra upstairs with diagonal blocks the covers of B and S. The cover of f is the sum of all lifts of f. The corner and dual are preserved: on each pair of vertices the space and its dual are paired in opposite degrees, so the lifted U is the dual of the lifted fB. The cover of S is Frobenius because the lifts of its indecomposable injectives are precisely the graded projectives up to degree shifts. Equivalently each projective has a homogeneous simple socle and the lifted socle assignment permutes the pairs (i,d). A finite graded projective on forgetting degrees is graded-projective: the degree-zero part of an ungraded splitting gives a graded splitting. In particular the lifted V is projective on the left.

The functor from the covered module category which forgets degrees is exact. Its right adjoint places a copy of an ordinary module in each degree, with the degree-h action landing h degrees further on. This adjoint is exact, preserves injectives and sends the ordinary regular module to the regular module of the cover (decompose by original homogeneous degree). It also preserves projectives, by the same decomposition on ordinary indecomposable projectives. Every module upstairs is a direct summand of the lift of its underlying module: their composite is the sum of all degree shifts. These facts show that the cover of B has finite global dimension and that finite left regular dimension of A passes to the cover. They apply in every characteristic, including when m is not invertible in the ground field.

On weighting degree d by ξᵈ, the Cartan matrix of the cover acts by C(ξ) on that subspace over the finite extension of 𝔽₂ (reverse the weights if the shifts are indexed oppositely). It is singular. This contradicts the integral obstruction upstairs. The modular calculation concerns integer dimensions and is valid for algebras over ℚ.

## Canonical implications

For the coefficient U=D(fB) all radical-square-zero oriented cycles are excluded at every finite-global-dimension base. An ordinary Cartan determinant ±1 is necessary. Even then, a positive grading on the auxiliary algebra with semisimple degree zero excludes any gluing to which that grading extends.
