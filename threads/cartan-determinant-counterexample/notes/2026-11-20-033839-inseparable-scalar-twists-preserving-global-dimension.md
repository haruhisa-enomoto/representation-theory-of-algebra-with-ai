# Purely inseparable scalar twists for modular orbit determinants

Date: 2026-11-20T03:38:39+09:00
Agent: /root/dg (stabilizers, necessity and construction), /root (equality of global dimensions)
Status: proved/agent, unaudited. Fix a field k of characteristic p>0, a finite p-group G, and a split basic ordinary finite-dimensional k-algebra B of finite global dimension. Assume a strict k-linear action on B permutes a complete set X of primitive vertex idempotents. Let N=[G,G], C the ordinary Cartan matrix in path source-row convention, and O_i the vertex orbits with stabilizers H_i. The restriction of C to orbit sums has entries C^orb_ij=Σ_(w∈O_j)C_(i,w). Its determinant is an integer unit because C and its inverse both preserve the fixed integral lattice.

**Theorem.** A scalar twist of this action can yield a finite-global-dimension crossed product after a scalar field extension if and only if N acts freely on X. When this holds, there is an explicit twist over a purely transcendental extension of k whose ordinary normalized Cartan determinant is exactly det C^orb. Its orbit residues are purely inseparable fields of degrees |H_i|, and its global dimension is exactly that of B after scalar extension. No splitting of G→G_ab or restriction on the sizes of the abelian stabilizers is required. A nontrivial purely inseparable residue can preclude homological smoothness over the extended field; the finite-global-dimension conclusion here is for the underlying ordinary algebra.

## All scalar twists and the necessary condition

The following argument works over any field extension K/k and any normalized scalar cocycle α on G. Set m=|G| and b_g=∏_(l∈G) α(g,l). The scalar cocycle equation, multiplied over l, gives

    α(g,h)^m=b_g b_h/b_(gh).

In the perfect closure of K let a_g be the unique mth root of b_g. Then α(g,h)=a_g a_h/a_(gh), since taking an mth power is injective in characteristic p. The map g↦a_g K× is therefore a group homomorphism into an abelian group, and a_n∈K× for n∈N. This proves directly the needed abelianization property of modular scalar cocycles.

For any subgroup H≤G, sending its twisted basis element u_h to a_h gives a homomorphism K_αH→K^perf. Its image L_H is a field since it is a finite-dimensional domain, and is purely inseparable over K. Its kernel is nilpotent. Indeed after embedding the coefficient field in its perfect closure and replacing u_h by a_h⁻¹u_h, every element of the extended kernel belongs to the augmentation ideal of the ordinary group algebra of the p-group H. That ideal is nilpotent, and scalar extension is faithful. Consequently K_αH is local with residue L_H. Its degree d_H is at most |H/(H∩N)|, since one a_h for each such coset spans the scalar image. Also d_H is a p-power. Over a perfect field every scalar cocycle is trivial by the same formulas.

In the crossed product, the old radical extends to a nilpotent ideal. Its orbit-wise residue before further reduction is a matrix algebra over K_αH_i on each orbit; this follows by using the twisted transport morphisms between orbit vertices as matrix units after choosing one isomorphism to each object. Thus one old primitive idempotent per orbit is a complete basic list, with residue dimension d_i=d_(H_i). The raw Hom dimensions are h_j C^orb_ij, where h_j=|H_j|, by counting elements transporting j to each w in its orbit. Dividing a row or column by the corresponding simple dimension according to the Cartan convention gives

    det C(B_K*αG)=det C^orb · ∏_i h_i/d_i.

Every ratio is a positive integer divisible by |H_i∩N|. Any nontrivial H_i∩N therefore makes the determinant a nonunit, excluding finite global dimension. This argument uses no separability of L_H.

## Generic scalar twist and finiteness

Write G_ab=∏_(i=1)^r C_(q_i), where the q_i are powers of p, and choose the coordinate reduction π:ℤ^r→G_ab. Form the group

    Γ={(g,n)∈G×ℤ^r : gN=π(n)}.

The projection to ℤ^r has kernel N. The projection to G has central kernel Λ=⊕_i q_iℤ in the second component. Let Γ act on B through G. With R=k[Λ]=k[s₁^{±1},…,s_r^{±1}], the skew algebra B⋊Γ is free of finite rank over this central Laurent algebra. In fact a lift of each g plus a basis of B gives an R-basis. Write K=k(s₁,…,s_r). Localizing at R\{0} gives B_K*αG with cocycle α the monomial carry of the coordinate sums modulo q_i in G_ab. This is a scalar cocycle even when G itself is nonabelian.

Put x_i^{q_i}=s_i in the field k(x₁,…,x_r); the monomials with exponents 0≤n_i<q_i are a K-basis. Identifying a twisted group basis element with the monomial of its image in G_ab gives d_H=|H/(H∩N)| for this cocycle, simultaneously for all H. In particular every stabilizer disjoint from N has a twisted group algebra which is itself a field, even when its order is divisible by p.

Induction and restriction give the exact global dimension, for this cocycle and for any cocycle with the same stabilizer condition on its residue degrees. Put A=B_K, S=A*αG and J=(rad A)S=S(rad A). The skew algebra is free of finite rank on both sides over A, and J is nilpotent. If d_(H_i)=|H_i| for all i, the algebra S/J is a product of matrix algebras over the displayed stabilizer fields. Thus J=rad S and, as a right S-module,

    S/J ≅ (A/rad A)⊗_A S.

Inducing finite projective resolutions gives pd_S(S/J)≤gldim A. Each simple S-module is a summand of S/J, so gldim S≤gldim A. Conversely restrict a finite S-projective resolution of S/J to A; it remains projective because S is free over A. As a right A-module S/J contains A/rad A as its identity group summand (the remaining components are ordinary automorphism twists). It follows that gldim A=pd_A(A/rad A)≤gldim S. Hence equality holds. For the original B both dimensions after extension and before are the same: B is split basic, its simple modules extend to the complete list of simples of B_K, and scalar extension preserves a finite minimal resolution of each simple. None of these steps uses separability of the new residue fields over K.

In particular **for every specific scalar cocycle over K**, finite global dimension holds exactly when all its stabilizer algebras are fields, and in this case equals gldim B. Necessity follows from the p-factor formula in the previous section. Sufficiency for the generic cocycle when N acts freely follows because the monomial residue degree is then |H_i| on every orbit. The pullback group above gives the explicit scalar presentation; a Laurent-homological bound is not needed for this equality.

Thus ordinary twisted crossed products over imperfect fields realize the full orbit determinant for every abelian p-group and, more generally, precisely the eligible nonabelian actions above. For odd p the orbit sign necessarily agrees with the full sign by conjugate pairing of nontrivial irreducible representations of the odd-order group. For p=2 this construction reduces a negative ordinary example to an actual finite-global-dimension split host with a negative orbit determinant. It does not furnish that host by itself.
