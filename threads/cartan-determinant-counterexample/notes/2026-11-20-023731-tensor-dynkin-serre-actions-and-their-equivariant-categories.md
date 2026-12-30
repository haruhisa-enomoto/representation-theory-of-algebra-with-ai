# Invariant Euler signs and cyclic actions on tensor products of Dynkin hosts

Date: 2026-11-20T02:37:31+09:00
Agent: /root/transport
Status: proved/agent, unaudited.

Work in characteristic zero, and over ℚ in the odd cyclic construction.

## Positive sign for the entire factorwise class

Let C be a tensor product of bounded derived categories of split Dynkin quivers. Its Euler lattice is the exterior product of the vertex lattices: the exterior projectives form a full exceptional basis. Suppose a finite group acts on this lattice by tensor products of Euler isometries of the factors, permutations of isometric factors, and optional global signs from shifts. This allows normalized fractional Serre actions and differences of Serre actions. The determinant of the restriction of the Euler *form* to the real invariant space is strictly positive, including the empty determinant. This assertion puts no requirement on the existence of invariant silting objects.

For a single factor write b for its Euler form and g=(b+bᵀ)/2. The symmetrized Dynkin form is positive definite (in the simple basis it is half the usual Dynkin Cartan form). Every factor isometry preserves all the forms b_t=g+t(b−g) for 0≤t≤1. They are nondegenerate because b_t(x,x)=g(x,x)>0 for x≠0. Tensor all the b_t at the same value of t; the product form is still nondegenerate and invariant, and a global sign on both arguments cancels. A finite group's fixed-space restriction of a nondegenerate invariant bilinear form is nondegenerate: a fixed vector pairs against any vector as it does against that vector's average. The determinant therefore has the sign it has at t=0. At that endpoint the tensor metric is positive definite. In a genuine semilinear descent with permuted projective summands, passage from their orbit-sum Gram matrix to the descended Cartan matrix divides rows or columns by positive residue dimensions, preserving this sign.

More generally identify the varying product form with an operator using the fixed positive tensor metric. These equivariant operators give a path from the identity through invertible operators. Consequently the orientation on every real isotypic multiplicity space also stays positive. This uses the positive symmetrization of each factor even where the symmetrization of the product itself is indefinite.

## Which fractional actions can preserve a basic silting object?

For the linearly oriented A_(h−1) let S be its Serre functor and τ=S[−1]. There is an isomorphism τʰ≃[−2]. For an interval M[a,b] that ends before the last vertex, τ sends it to M[a+1,b+1]. For the projective interval M[a,h−1] it gives the injective interval M[1,a][−1]. The first formula follows from the interval's length-one projective resolution; the second uses S(P_a)=I_a. On unordered endpoint pairs {a,b+1} in ℤ/h these rules rotate by one and shift by −1 when an endpoint wraps. There are two wraps in h steps. This identifies τʰ on projectives up to the common shift. Its scalars on the directed line's generator maps can be absorbed by changes of bases on successive projectives, giving the claimed isomorphism of standard derived functors. On K₀ the action of τ is the h-cycle on the sum-zero lattice of ℤʰ (in simple roots e_i−e_(i+1) it sends each nonterminal simple to the next and the terminal simple to minus their sum).

Thus for a tensor product with Coxeter numbers h_i, the standard functor F=[t] ⊠_i τ_i^(a_i) has a finite power isomorphic to the identity if and only if

    t = 2 Σ_i a_i/h_i.

Indeed after a common multiple of the h_i the residual global shift is the corresponding multiple of the difference, and a nonzero global shift cannot be periodic on a nonzero bounded category. This calculation of periods is in the group of derived equivalences; coherent realizations are given below in the examples. For any integer k the numerical trace is

    tr(F^k) = (−1)^(kt + r_k)  ∏_(i:h_i divides k a_i) (h_i−1),

where r_k counts the other factors. If F preserves a basic silting object, it permutes its indecomposable summands, whose classes are a basis. Hence every one of these traces must be a nonnegative integer. This criterion also applies to a silting object over a semilinear descended form: after separable base change its basic summands would give such an invariant basis when the split host and action are defined over the ground field. This trace obstruction is independent of the positive-sign result.

## A strict cubic difference action with an invariant tilting object

Take A=k(1→2), and consider perf Aᵉ, the category of kernels of endofunctors of perf A. Conjugation by S is the factorwise action S_A⊠S_(Aᵒᵖ)^(−1). Let T₀=P₂, T₁=P₁, T₂=S₁, so S(T_i)=T_(i+1), with T₃=T₀[1]. Put T^∨=RHom_A(T,A), E_i=T_i⊠T_i^∨, and Δ=A as a bimodule. Conjugation by S cyclically permutes the E_i and fixes Δ.

For every kernel K one has RHom(E_i,K)=RHom_A(T_i,K⊗_A^L T_i). This gives RHom(E_i,Δ)=k and RHom(E_i,E_j)=0 for i≠j, since the two opposite derived Hom spaces between distinct members of this cycle cannot both be nonzero. Also RHom(E_i,E_i)=k. The Serre translate of Δ in perf Aᵉ is the kernel DA⊗_A^L DA of S². The reverse Hom from Δ to E_i therefore vanishes: its dual is RHom_A(T_i,S²T_i), which reduces by rotation to RHom_A(P₂,S₁)=0. Finally RHom(Δ,Δ)=k; the diagonal resolution for the one-arrow tree computes this with the scalar difference map k²→k. These calculations are in all cohomological degrees.

For generation put K_ij=T_i⊠T_j^∨ for i,j=0,1. The one-arrow diagonal resolution has the triangle K₀₁→E₀⊕E₁→Δ. The short resolution T₀→T₁→T₂ expresses E₂ as a three-term complex with terms K₀₁, E₀⊕E₁, K₁₀. Truncating this complex now gives K₁₀ as well. All four exterior projectives generate. Consequently Δ⊕E₀⊕E₁⊕E₂ is tilting, with endomorphism given by the three-arrow D₄ star, with the evaluations E_i→Δ as arrows. Under this equivalence conjugation is the diagram triality, up to rescaling arrows, which is inner on this tree. This gives a strict order-three dg model. In the invariant lattice basis (ΣE_i,Δ), the Euler form has matrix [[3,3],[0,1]]. For semilinear descent the associated orbit-simple Cartan determinant is +1.

## Odd normalized tensor Serre actions without any equivariant connective model

For each odd h≥3 let A=(ℚA_(h−1))^⊗h, let S_A be the Serre functor of that tensor host, and take F=S_A[−(h−2)]. Its h-th power is the identity up to isomorphism by the interval calculation. Its action on K₀ equally equals that of [2]τ^⊠h. Every nonidentity power in C_h has trace −1, since h is odd. In particular the action is faithful and it cannot preserve a silting generator.

Here the order-h action admits a strict dg model. Write K for the invertible derived bimodule for F and choose an isomorphism e:K^⊗h→A. All bimodule tensors in this paragraph are derived. The two contractions from K^⊗(h+1) to K differ by a scalar λ∈ℚ× since End(K)=HH⁰(A)=ℚ. Moving e past h successive factors and then contracting the second block shows λʰ=1: the two total contractions are both e⊗e. As h is odd this forces λ=1. Use powers K^j, 0≤j<h, with reductions by e as the multiplication maps. These agree for both orders of reducing any product and hence give a coherent cyclic action in the derived Morita category. There are no further higher coherence obstructions: mapping spaces of bimodule equivalences here have zero positive homotopy groups, since Hom(K^j,K^j[−p])=HH^(−p)(A)=0 for p>0. This gives a finite group action on a Morita-equivalent strict dg model by strictification of a group diagram. Concretely one may take the category of transport-compatible sections after pulling the action fibration back to the contractible translation groupoid of C_h. Evaluation is an equivalence to the original fiber and deck translations act strictly. One need not make a finite-order algebra automorphism of the initial tensor quiver presentation.

The *linear equivariant category itself*, and not only a candidate invariant generator of the split host, has an obstruction to connective realization. It is smooth proper: in characteristic zero passage to a finite crossed product preserves properness and smoothness by the diagonal being a summand of the induced diagonal. Its Hochschild homology in degree −(h−2) is nonzero.

To see this, its Hochschild homology decomposes into the invariant twisted sectors HH_*(A,F^j)^(C_h). One way to see this decomposition is to work on a strict dg model with an orbit-sum compact generator, hence with a strictly acted-upon dg algebra. The skew group algebra computes the equivariant category after splitting idempotents by averaging. Compute its Hochschild chains relative to the separable subalgebra ℚC_h. Moving group labels around the circle leaves their product and the coinvariants of the ordinary Hochschild chains with that twisted coefficient. The product is a single group element since the group is abelian. Averaging identifies coinvariants with invariants and commutes with homology. Transport of trace with its bimodule under derived Morita equivalence gives the indicated expression on A. If the opposite convention labels sectors by inverses, interchange the labels.

For the sector F the kernel is DA[−(h−2)]. The ordinary coefficient DA has HH_j(A,DA)=DHH^j(A,A), by dualizing the Hochschild resolution term by term. In particular its degree-zero sector is the dual of the one-dimensional rational center. Shifting the coefficient by −(h−2) places that rational line in homological degree −(h−2). A cyclic group of odd order acts trivially on a one-dimensional rational space, so this line survives in equivariant Hochschild homology. A connective dg algebra has zero negative Hochschild homology: in a nonpositive-cochain dg model its Hochschild bar terms have nonnegative homological degrees, including the suspensions. By Morita invariance this equivariant category has no silting generator. This establishes the obstruction even if one does not seek a generator descending from the tensor quiver.

At h=3 one can determine all Hochschild groups of the equivariant category. The ordinary tensor host has HH⁰=ℚ and no higher Hochschild cohomology by the one-arrow resolution and Künneth. The inverse twisted sector uses A^![1], where A^!=RHom_(Aᵉ)(A,Aᵉ); tracing A^! gives RHom_(Aᵉ)(A,A) by duality of the perfect diagonal. It yields one invariant line in homological degree +1. The untwisted coefficient contributes only HH₀, generated by the eight exceptional vertex characters. Its fixed dimension is (8−1−1)/3=2. Thus the only nonzero homological dimensions are 1, 2, 1 in degrees −1,0,1. The distinction between linear equivariantization and semilinear descent matters here: the twisted-sector argument concerns linear equivariantization, while absence of a silting generator on the semilinear form follows from the permutation trace test.

For comparison, the primitive invariant plane at h=3 has Euler form [[0,3],[−3,0]]. In the lexicographic tensor basis with one-factor Euler matrix [[1,1],[0,1]], one-factor Serre matrix [[0,−1],[1,1]] and F=−S^⊗3, its basis is

    (0,−1,−1,1,−1,1,1,0),   (1,−1,−1,0,−1,0,0,1).

The last two coordinates certify primitivity. The determinant 9 is the determinant of a restricted bilinear form. A permuted projective basis needed to read it as descended Cartan data does not exist.
