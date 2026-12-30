# Split algebras with a geometrically normalized Cartan matrix

Date: 2026-12-03T01:47:56+09:00
Agent: /root/wild (proof), /root (integration)
Status: proved/agent, without independent audit or owner check.

Let Γ be the geometric split basic algebra over algebraically closed k with I=[Γ,Γ] an ideal and R=Γ/I=∏R_i a product of local commutative coefficient algebras. Suppose the I-adic layers are free over the coefficient at either end, as for scalar extensions of the original radical layers of an algebra with residue fields. Write d_i=dim R_i and U_i=R_i inflated to Γ. The normalized target in left-simple row convention has entries dim(e_iΓe_j)/d_i.

## The quotient obstruction

Suppose d_f=1, d_m>1, and e_fΓe_m≠0. No vertex-preserving finite-global-dimension quotient B of Γ has the normalized Cartan matrix. Indeed the normalized dimensions leave the row f intact, so e_f K=0 for K=ker(Γ→B). Finite split global dimension gives B/[B,B]=k^n by the radical trace theorem. As [Γ,Γ] maps onto [B,B], the image of K in R_m contains the whole maximal ideal. Choose b∈e_mKe_m whose residue in R_m is a nonzero ε in that ideal. Take a nonzero I-adic layer of e_fΓe_m; it is a free right R_m-module, so multiplication by ε on it is nonzero. For some a in that row this gives ab≠0, contradicting e_fK=0. No choice of slice or square-zero lift is needed. In particular a flag-module construction obtained merely as the faithful image of the right action of Γ cannot in general normalize mixed vertices.

## A split subalgebra inducing the geometric modules

If I²=0, choose k-subspaces V_ij⊂e_iIe_j whose bases are left R_i-bases. With S=⊕ke_i, the vector space B=S⊕(⊕ V_ij) is a unital subalgebra with square-zero radical, and has the exact normalized Cartan matrix. If I³=0, choose k-subspaces V_ij⊂e_iI e_j lifting left R_i-bases of the first layers modulo I². Put W_ik=Σ_j V_ij V_jk⊂e_iI²e_k. Suppose for every i,k the quotient

    W_ik → e_iI²e_k / (rad R_i) e_iI²e_k

is injective. Then extend a basis of W_ik to lifts of a residue basis and let their k-span be L_ik. Since e_iI²e_k is R_i-free, these lifts are an R_i-basis. The space B=S⊕V⊕L is closed: the only potentially nonzero product of radical pieces is V V⊂L. Its row dimensions are normalized by the two layer bases.

In either case gl.dim B=max_i pd_Γ U_i (allowing infinity). For each i lift a k-basis of R_i to elements u_ia∈e_iΓe_i. Left multiplication by these elements gives a map of right B-modules ⊕_(i,a)e_i B→Γ. It is an isomorphism: in each right vertex component and filtered degree the images are bases, by construction with the left R_i-bases of the geometric layers. In fact the same basis argument identifies Γ(rad B)=I, componentwise taking products on the left of the chosen V and L. Exact induction Γ⊗_B− therefore sends the B-projective Be_i to Γe_i and its simple top to U_i. It preserves minimality of projective resolutions because rad B⊂rad Γ, and sends any nonzero projective term to a nonzero one. The finite or infinite lengths of the two minimal resolutions coincide. In particular the square-zero result makes no assumption on arrows between vertices with different residue lengths and requires no residue coefficient section in Γ.

## An obstruction for the degree-two basis choices

In characteristic two take R=k[ε]/ε² and λ∈k distinct from 0,1. Make a directed triangular algebra on vertices 1,2,3 with diagonals R,R,k. The three nonzero off-diagonal spaces P=e₁Ie₂=R² (central bimodule), Q=e₂Ie₃=R⁴, T=e₁I²e₃=R⁴ have multiplication

    μ((u,v),z)=(u z₁, v z₂, (u+v) z₃, (u+(λ+ε)v) z₄).

The only nontrivial associativity beyond coefficient actions is R-balancing, which is built into this formula. The image spans T and I³=0. The commutator subspace is exactly the off-diagonal ideal since the algebra is triangular with commutative diagonals. All projective layers are free at both ends. This is a genuine geometric example: take K=F₂(t), E=K[s]/(s²−t), the same triangular species over K with coefficient E at 1,2 and use s in place of λ+ε. It has finite global dimension since it is a directed finite-dimensional species over fields: successive projective syzygies of each simple shift support strictly along the vertex order. Over an algebraic closure k choose λ=√t. Then E⊗_K k=k[ε]/ε² with s↦λ+ε, as required.

No closed normalized subalgebra can supply the above layerwise left-R bases in this example. On the two adjacent corners such choices would give an R-basis of P and Q. The products span T mod ε (the original tensor is surjective), so containment in the required four-dimensional k-form of T amounts to the tensor admitting structure constants over k in three R-bases. But its determinant binary quartic has four simple projective roots, with cross ratio λ+ε up to one of the six usual transformations. A basis change in P effects an invertible projective linear change of variable over R, while the other two basis changes multiply the quartic by a unit. Neither changes projective cross ratio up to permutation. The six fractional-linear transformations over the prime field have invertible derivative at any λ outside {0,1}, so they preserve a nonzero nilpotent displacement. A binary quartic over the algebraically closed k with four distinct roots in its reduction has all four disjoint root sections constant over R (factor it over k or use the unit derivatives). This contradiction rules out such bases.

One may include an additional fixed vertex 0 with e₀Ie₁=R as a right R-module and all products of that corner with I zero, descending from e₀Je₁=E. This keeps the basic algebra directed, the layer freeness, and the same obstructed pencil, while invoking the mixed quotient obstruction in the first section. An ordinary split finite-global-dimension algebra with these Cartan dimensions still exists, for example the split directed radical-square-zero algebra with the normalized off-diagonal multiplicities and unit diagonals. Thus the example pinpoints why quotient and layer-adapted induction proposals can both fail even when the numerical target is attainable.

The freeness and perfection hypotheses for geometric basic algebras of finite-global-dimension forms are proved in the [geometric commutator and filtration theorem](2026-12-03-014000-geometric-gradings-and-the-commutator-ideal.md).
