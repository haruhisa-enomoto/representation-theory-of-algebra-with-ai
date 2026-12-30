# Socle support rules out the first cubic cyclic cases

Date: 2026-12-03T03:23:20+09:00
Agent: /root/descent
Status: proved/agent, without independent audit or owner check.

Let A be the split geometric basic algebra with a primitive central-residue label e and transitive remaining labels f_i as in the [cubic two-cycle construction](2026-12-03-032320-a-real-three-vertex-form-with-negative-cartan-determinant.md). Let O=eAe=k[x]/x³, M_i=eAf_i, N_i=f_iAe, D_ij=f_iAeAf_j and H=A/AeA. Assume the geometric algebra has finite global dimension and H is the truncated two-cycle of length two. Its four Peirce dimensions are one. All M_i have the same O-module type and all N_i likewise by semilinear conjugacy.

For a nonsemisimple algebra of finite global dimension, the socle of the right regular module cannot contain every isomorphism class of simple right modules. Otherwise choose nonzero z_i∈A e_i with z_i J=0 for every vertex. In a finite minimal projective resolution of a nonprojective left simple, the last nonzero differential is a radical matrix and must be injective. On any summand Ae_i of its domain every entry acts by right multiplication by an element of e_iJ and kills z_i. This contradiction proves the assertion. The opposite argument gives the left version. In fact if the entire right socle support occurs, no nonprojective left module has finite projective dimension.

Nor can the right socle be supported only at e in the present family. In that event A acts faithfully on Ae: if aAe=0, then the right ideal aA has zero e-component; every nonzero right ideal contains a simple in the socle of the regular module, all of which have required e-component. This gives injections

    M_j → Hom_O(N_j,O),      m ↦ (n ↦ mn).

Using the Frobenius duality (−)*=Hom_O(−,O) for O, dualize these injections to surjections π_j:N_j→M_j* (multiplication pairing). Under the faithful action on Ae the image of every D_ij on N_j is the space of finite sums of n_i(m_j−). These are precisely the composites along π_j of maps M_j*→N_i factoring through finite free O-modules: all maps from M_j* to O are evaluations by an element m_j, by double duality, and all maps O→N_i are specified by an element n_i. Precomposition with π_j is injective as π_j is onto. Therefore

    dim D_ij = dim {maps M_j*→N_i factoring through a finite free O-module}.

This depends only on the two O-string types, so is constant in i,j. Adding the four ones from H shows the two f-rows of the geometric Cartan coincide (the e-column is also constant there). This violates finite-global-dimension unimodularity. By symmetry, the left socle likewise cannot be supported only on e.

Consequently both socles must be supported exactly on the f-label orbit. If x²M=0, the nonzero x² is annihilated by J on its right, a forbidden e-socle. Likewise Nx² cannot vanish by the left socle. Thus both M_i and N_i contain a full free length-three O-summand, in addition to lengths one and two from the crossing-string trace argument. Each crossing dimension is at least six. In the positive-geometric negative-ground case the dimensions satisfy uv=3d+2. Both must therefore be at least seven, one congruent to 1 and the other to 2 modulo three. The first unordered pair is (7,8), with B diagonal dimension d=18 and off-diagonal dimension 19, so dim D_ii=17 and dim D_ij=18. This excludes the entire old (4,5) law space, including all deformations preserving those dimensions. In particular no positive grading is needed for its exclusion.

The same socle/faithful-factorization argument works for any local Frobenius retained corner and a transitive conjugate orbit on complementary vertices whenever the Cartan of H has a zero action on some nonzero difference subspace of the orbit and the retained rows have constant dimensions there. Here only its concrete cyclic case is used.

## An undetected return ideal at (7,8)

Up to an opposite, take dim M_i=7, dim N_i=8. The positive length multiplicities (number of S₁,S₂,O strings) must be (2,1,1) for M and either (3,1,1) or (1,2,1) for N. The raw tensor dimensions are 25 and 23, respectively, since dim(N_i⊗_O M_j) is the dot product of the three tail counts of their lengths. Hence the multiplication kernel per diagonal and off-diagonal block has dimensions (8,7) in the first case and (6,5) in the second.

Write U_i for im(N_i→M_i*) using the pairing MN→O. Its dual U_i* is im(M_i→N_i*). Since MN⊆xO, x² annihilates U_i. Since MN=xO and the two label images are conjugate, some form at each label has an output of valuation one, so U_i has a string of length 2. Write its type a S₁⊕b S₂. It embeds in the submodule of M_i* consisting of forms with image in xO, of type 2 S₁⊕2 S₂. It follows that b≤2 and a+b≤4 by radical and socle dimensions. The types of U₊,U₋ agree.

The image of D_ij acting upon N_j has dimension equal to the space of maps U_j→N_i factoring through finite free O-modules: the quotient N_j→U_j is surjective, while the coefficients m_j range over U_j*. Likewise the rank on M_i is the dimension of maps U_i*→M_j factoring free. On the paired common quotient the two actions correspond under duality. Explicitly D_ij sends U_j→U_i by applying N_i→U_i to its output on N_i, and acts dually from U_i*→U_j* on the M side. This common image is exactly *all* maps U_j→U_i factoring free: the individual m_j and n_i range surjectively over U_j* and U_i. The simultaneous rank is therefore at most the sum of the two individual ranks minus the common image rank.

The dimension of the free-factor maps S_s→S_t over k[x]/x³ is max(0,s+t−3). With n₂ the length-two multiplicity of N, the two action ranks are a+(n₂+2)b and a+3b; the common rank is b². Hence simultaneous rank is at most

    2a+(n₂+5)b−b² ≤ 12   (n₂=1),   ≤ 14   (n₂=2).

It follows that the ideal W of elements of D acting trivially on both M and N has each diagonal block of dimension at least 5 (respectively 3), and each off-diagonal block at least 6 (respectively 4). It is square zero and its left/right f-actions factor through H, since it annihilates N and is annihilated by M. Thus W is an H-bimodule whose H-enveloping socle is a two-sided A-socle. The radical-square-zero two-cycle H is Frobenius and each indecomposable injective for H⊗H^op has dimension four (it is a tensor product of the two-dimensional injectives). Embedding W into its injective envelope shows that at least six, respectively four, independent two-sided socle elements lie in W. Their support is entirely on the f-orbit, as required by the preceding general theorem. This bound describes a necessary ideal; it does not yet exclude the (7,8) case.

Write d for the finite global dimension in this paragraph. Because the right socle contains both f-types, no last term in a nonzero finite minimal projective resolution of a nonprojective module can use their left projectives. The same observation on the opposite algebra controls final injective types. In particular Ext^d(S_i,S_j)≠0 requires i=j=e: by a minimal resolution of S_i its final projective corresponds to j, and dually a minimal injective resolution of S_j shows that its final injective corresponds to i. Therefore S_e is the unique simple of maximal projective and of maximal injective dimension d. At sizes (7,8) there is an exact sequence

    0 → S₊⊕S₋ → Ae x² → S_e → 0.

Indeed Ae x² is cyclic with simple top S_e, e-component kx² and f-components N_i x² of dimension one from the unique free string. Its radical is supported at the two f's. On their one-dimensional components the radical action is semilinearly transitive, so the radical of this radical module vanishes by nilpotence. Since Ae x² is a submodule of Ae, it has projective dimension at most d−1. The exact sequence forces both conjugate simples to have projective dimension d−1. On the opposite side the same argument with x²eA forces both injective dimensions d−1.
