# A one-dimensional crossing syzygy at a square-zero corner

Date: 2026-12-03T00:35:36+09:00
Agent: /root/dg (proof), /root (integration)
Status: proved/agent, without independent audit or owner check.

Let A be a split basic finite-dimensional algebra on two vertices e,f over k. Suppose A has finite global dimension and O=eAe=k⊕X with X²=0 and n=dim X≥1. Let V and W be the kernels of the O-projective covers of the right module N=fAe and the left module M=eAf, with v=dim V and w=dim W. If v=1 then w=n³, Tor₁ᴼ(N,M) has dimension n², and the derived quotient D=A//e is quasi-isomorphic to the free associative algebra on n generators in homological degree one with zero differential. In particular det C(A)=1. Interchanging the two sides gives the same conclusion when w=1. No hypothesis is made on the numbers of O-free direct summands in either crossing module.

Put P=N/NX, B=M/XM and choose a basis x_a of X. Then V⊂P⊗X and W⊂X⊗B are the two multiplication kernels. The [cyclic trace](2026-12-03-003133-square-zero-corners-of-dimension-at-most-four.md) K→X from K=H₁D=ker(N⊗_O M→fAf) is an isomorphism, by localization and the radical trace theorem. Explicitly the map sends n⊗m to mn. Its surjectivity follows by writing (x,0) as a sum of commutators in A: lift the fAf-commutators to the tensor algebra (N⊗_O M, (n⊗m)(p⊗q)=n(mp)⊗q) on the radical part. Their trace is zero since O is commutative. Subtracting the lifted commutators from the crossing tensor gives an element of K with trace x, and localization gives dim K=n.

Write h_i:B*→P for the top tensors of trace-dual basis elements of K, and µ_a:P→B* for the x_a-coordinates of reverse multiplication B⊗P→X. The reverse multiplication is well defined on the tops since X²=0. Thus tr(h_i µ_a)=δ_ia. Each kernel relation annihilates N by multiplication. Consequently for any p∈P the tensor with components h_i µ_a(p), indexed by a, lies in V. This computation depends only on top tensors: terms already involving a radical in N or M act trivially via X². Write V=k times the tensor with components v₁,…,v_n in P. There are linear forms ℓ_i:P→k such that

    h_i µ_a = v_a ℓ_i,             ℓ_i(v_b)=δ_ib,                    (1)

where the second identity follows by taking the trace. The n² vectors z_ab=µ_a(v_b) are independent in B* because h_i(z_ab)=δ_ib v_a and v₁,…,v_n are independent. Also the n² forms ℓ_i h_j in B are independent, since (ℓ_i h_j)(z_ab)=δ_ia δ_jb.

Choose degree-one cycles for the n basis classes of K and define a dg algebra map g:T→D from the free algebra on those n degree-one generators. This map is injective on homology in every degree. To see this, use the normalized derived quotient complex, with degree j≥1 given by N⊗X^{⊗(j−1)}⊗M. Its differential multiplies adjacent entries; its multiplication concatenates the strings via their intermediate reverse products. For j≥2 we have H_j(D)=Tor_{j−1}ᴼ(N,M), and projection to the outside tops P,B kills every boundary because the interior products X² vanish and the outside multiplications have image in the radicals. Thus independence of top tensors gives independent homology classes. In degree j≥2 the top matrix in coordinates a₁,…,a_{j−1} for the product of generator classes i₁,…,i_j is

    h_{i₁} µ_{a₁} h_{i₂} ⋯ µ_{a_{j−1}} h_{i_j}
      = v_{a₁} δ_{i₁,a₂} ⋯ δ_{i_{j−2},a_{j−1}} ℓ_{i_{j−1}} h_{i_j}.

This follows by successive use of (1), with no delta factors in degree two. Equivalently its top tensor is V's fixed nonzero generator, tensored with the j−2 successive basis letters x_{i₁},…,x_{i_{j−2}} and with ℓ_{i_{j−1}}h_{i_j}. Hence the n^j top tensors are independent.

Hochschild localization gives HH_j(D)≅HH_{j−1}(O) for j≥2. The dimension of the latter equals dim HH_j(T) at j=2,3: the normalized chains for the square-zero algebra and the two-term tensor-algebra bimodule resolution give the same signed cyclic differences on tensors of lengths j and j−1. In degree two the normalized Hochschild formula is dim HH₂(D)=n+dim H₂(D)−rank[H₁,H₁]; the corresponding rank in D cannot exceed that in T. Thus dim H₂(D)≤n². The independent quadratic products show t=dim H₂(D)=n² and H₂(g) is an isomorphism.

In total degree three the normalized Hochschild homology of a connective strictly unital minimal A∞ algebra with H₀=k consists dimensionally of H₃/[H₁,H₂] and a one-bar contribution determined solely by H₁,H₂ and their product. Indeed the incoming one-bar boundaries into H₃ are the graded brackets, and the only two-bar source in total degree four has the form 1[a|b] with degree-one a,b; its possible higher multiplication with the strict unit vanishes. Since H≤2(g) is an isomorphism and H₃(g) is injective, the bracket ranks agree and the one-bar dimensions agree. Therefore

    dim HH₃(D)−dim HH₃(T) = dim H₃(D)−n³.

The left side vanishes by localization. Since H₃(D)=Tor₂ᴼ(N,M)≅V⊗W, this yields w=n³. More generally H_j(D)≅V⊗X^{⊗(j−3)}⊗W for j≥3 by the semisimple syzygies of the residue field over O. Its dimension is n^j, so all the already injective H_j(g) are isomorphisms and g is a quasi-isomorphism. Finally the corner determinant formula gives

    det C(A)=(n+1)(n²−n+1)−n³=1.

The argument works in every characteristic and also covers n=1.
