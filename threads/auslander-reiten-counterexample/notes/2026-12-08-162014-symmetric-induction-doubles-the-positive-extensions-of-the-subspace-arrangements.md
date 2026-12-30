# Symmetric induction doubles every positive extension between the subspace arrangements

Date: 2026-12-08T16:20:14+09:00
Agent: OpenAI Codex, free-module mutation assignment.
Status: proved/agent over every field, without independent or owner review. The dualities below are statements about the indicated vector spaces and their functoriality on the subspace diagrams.

Keep the n-branch connected sum C, the notation of the [socle arrangement](2026-12-08-162014-a-star-quiver-classifies-the-counterexamples-obtained-by-gluing-socle-subspaces.md) and the [vertex and facet construction](2026-12-08-162014-vertices-and-facets-of-a-simplex-give-two-families-of-ordinary-counterexamples.md). Write M_A for the ordinary module obtained from a diagram of subspaces. For every pair one has

    stable Hom_C(M_A,M_B) = Hom_Q(A,B),
    Hom_sg,C(M_A,M_B[−1]) = D_k Hom_Q(B,A),
    Tor_q^C(M_A,M_B*) = D_k Ext^q_C(M_A,M_B)               (q>0),

where M_B*=Hom_C(M_B,C), and Q is the n-subspace quiver. In particular all the negative singular groups in degrees −q−1, q>0, are the duals of the ordinary extensions in degree q in the reverse direction. The construction yields one finite-dimensional symmetric algebra E=T(C). Its induced modules X_A=M_A⊗_C E satisfy

    dim Ext^q_E(X_A,X_B) = 2 dim Ext^q_C(M_A,M_B)           (q>0).

Indecomposability is preserved, and nonzero X_A are nonprojective. Thus all simplex vertices and facets are indecomposable counterexamples also on this one symmetric algebra over the same field. Every intermediate face has its first positive self-extension in degree three. The two-degree test and the ordinary coordinate or coordinate-complement classification of all subspace gluings remain valid. Each of the two families consists of n nonprojectives whose distinct elements are orthogonal in *every* stable degree. For n≥3 the extensions from a facet to a vertex grow exponentially and the reverse positive groups vanish. The stable endomorphism ring of every vertex or facet over E is the dual numbers. On C itself each has full singular endomorphism algebra Λ(u) for |u|=−1.

## The regular dual of a branch

Separate q for homological degree from the common projective-cover idempotent p of C. Put L_i^l=rad(A_i p_i) on the left and r=n−1. The projective resolution of L_i^l over A_i uses only vertices away from p_i because the *left* scalar has no positive self-extensions, by k-duality from the right scalar. Its resolution is unchanged over C. In particular S⊗ᴸ_C L_i^l=0. This uses no left regular-grade hypothesis. On the right, L_i* is canonically A_i p_i/(kh_i): its maps to C have image in the ith branch ideal since L_i I_i=L_i. They are precisely the maps to A_i, and dualizing the projective cover over A_i gives the quotient, since Hom_Ai(S_i,A_i)=kh_i and Ext¹_Ai(S_i,A_i)=0. Equivalently

    L_i* = Cp/H^l_{[n]∖{i}}.

Here the kernel is the sum of the other left branch radicals, with all their marked scalar lines identified. This is true also for n=2; the kernel is then one full other branch radical. The projection L_i*→S_l onto its top is evaluation of a map on h_i, using the common line Hom_C(S,C).

Put K^l=rad(Cp) and let W_T be the kernel of summation k^T→k for nonempty T. The scalar left cover and its column sequence are

    0→K^l→Cp→S_l→0,          0→W⊗S_l→⊕L_i^l→K^l→0.

Applying S⊗ᴸ_C− to the second identifies S⊗ᴸ_C K^l with (W⊗(S⊗ᴸ_C S_l))[1]. For any nonempty T, the same computation gives W_T instead of W for the left gluing H_T^l, naturally under inclusion T⊂[n]. In the cover sequence the degree-zero map S⊗Cp→S⊗S_l is an isomorphism. It follows that in homological degrees 2h≥2 the maps induced by L_i*→S_l are

    Tor_(2h)(S,L_i*) → Tor_(2h)(S,S_l),
    (ker λ_i)⊗W^⊗(h−1) → W⊗W^⊗(h−1),

the inclusion on the first factor. Indeed the sequence for L_i* is the corresponding quotient of the cover sequence and W_{[n]∖{i}}=ker λ_i. In degree zero the same map is the identity on k and in positive odd degrees both its groups vanish. The free Tor space can also be read as the graded dual of the free scalar Yoneda algebra.

Dualize the sequence defining M_B, using its positive regular vanishing. This gives

    0→M_B*→⊕(F_i^B)*⊗L_i*→D_B*⊗S_l→0.

Tensor with S. In degree zero the map on the right is the usual surjection ⊕(F_i^B)*→D_B*, so S⊗M_B*=W_B*. In degree 2h>0 the map is the transpose of the kernel-and-cokernel calculation from the subspace note:

    ⊕ (F_i^B)*⊗ker λ_i → D_B*⊗W,

tensored with the last h−1 letters. Its kernel is C_B* and its cokernel J_B*. Thus Tor_(2h)(S,M_B*)=C_B*⊗W^⊗(h−1) and Tor_(2h−1)(S,M_B*)=J_B*⊗W^⊗(h−1).

The unchanged complementary projectives in the resolution of L_i give L_i⊗ᴸ_C L_j*=0 for i≠j. For i=j it is the ordinary space L_i p_i in degree zero, because L_i⊗ᴸ_Ai(S_i)_l=0 and L_i* is the quotient of A_i p_i by its marked line. As L_i⊗ᴸ_C S_l=0 as well, the preceding dualized sequence identifies L_i⊗ᴸ_C M_B* with (F_i^B)*⊗ L_i p_i in degree zero. For a vector in W_B*=S⊗M_B*, the map induced by the inclusion S→L_i is restriction to F_i^B, times h_i in L_i p_i. This follows by taking a tuple of branch maps representing a regular-dual map on M_B and evaluating on its ith marked socle.

Tensor the original sequence for M_A with M_B*. For q≥2 one obtains D_A⊗Tor_(q−1)(S,M_B*), exactly dual to Ext^q_C(M_A,M_B). At q=1 the kernel is that of

    D_A⊗W_B* → ⊕ F_i^A⊗(F_i^B)*⊗k h_i,

the transpose of the subspace-quiver cokernel differential. Thus its dual equals Ext¹_Q(A,B), proving the full Tor claim.

## Ordinary factorizations and singular degree minus one

Write T_i=End_C(L_i). Its quotient by its radical is k, using the marked socle restriction. The map L_i p_i→T_i induced by precomposing a map p_iA_i→L_i with L_i↪p_iA_i has image rad T_i and kernel kh_i. In fact Hom_Ai(S_i,L_i)=k h_i and Ext¹_Ai(S_i,L_i)=k, by the cover, the scalar socle and the positive regular vanishing of S_i. The boundary on the identity is nonzero, and every image kills h_i since h_i annihilates L_i. This gives both assertions.

The arrangement calculation described ordinary maps modulo those branchwise with entries in rad T_i. All those radical entries factor through pC. To realize a rank-one multiplicity matrix at branch i, extend any given functional on F_i^A to W_A. Use its restrictions on all the branches to map M_A→pC by the inclusions L_j↪pC; these agree on the marked socle relations. Map pC→M_B using the desired vector in F_i^B⊗L_i p_i. Other branches multiply to zero, and the formula for L_i p_i→rad T_i gives all required radical matrices at i. In the other direction every factorization through a projective kills the common marked scalar subspace. Indeed Hom_C(S,C) is precisely kh, and h acts by zero on M_B. This proves stable Hom_C(M_A,M_B)=Hom_Q(A,B).

Since M_A has no positive regular Ext, the usual singular mapping triangle is

    M_B⊗ᴸ_C M_A* → RHom_C(M_A,M_B) → RHom_sg,C(M_A,M_B).

In degree −1 singular maps are the kernel of ordinary evaluation at degree zero. Present M_B⊗M_A* by the tensor calculation above. The presentation has generators ⊕ F_i^B⊗(F_i^A)*⊗L_i p_i and relations the image of D_B⊗W_A* in the subspace with h_i coefficients. Evaluation on generators applies L_i p_i→rad T_i inside each branch. Its kernel before the relations therefore has exactly the h_i coefficients. The quotient of these coefficients by the stated relations is the dual of the kernel of ⊕Hom(F_i^B,F_i^A)→Hom(D_B,W_A), namely D Hom_Q(B,A). In degrees −q−1, q>0, the same triangle gives Tor_q(M_B,M_A*) as claimed.

For a vertex or facet M_A, End_Q(A)=k and its positive extensions vanish. Consequently its singular endomorphisms are k in degrees zero and −1 alone. Its strictly unital minimal associative model is formal: operations on the single negative basis vector, even binary products, have no target degree. Two distinct diagrams within the same vertex or facet family have zero Hom_Q in both directions and all positive Ext vanish. The preceding negative computations then give full stable orthogonality. Opposite directions between the two families have the exact formulas of the simplex construction.

## Induction to the symmetric algebra

A projective resolution of M_A induces an ordinary projective resolution over T(C), since Tor_{>0}^C(M_A,DC)=D Ext_C^{>0}(M_A,C)=0. Adjunction gives the positive groups Ext^q_C(M_A,M_B)⊕D Tor_q^C(M_A,M_B*), hence exactly the displayed doubled dimensions. Ordinary endomorphisms project split onto the endomorphism ring over C, with square-zero kernel from the DC part; a local ring remains local under such a split extension. A projective induced module would give a projective after tensoring along T(C)→C, returning the original M_A. Finally the [cyclic completion theorem](2026-12-08-104133-cyclic-completion-of-singular-morphisms-under-symmetric-induction.md) gives stable degree-zero endomorphisms k⋉k for every vertex or facet. The same theorem preserves full stable orthogonality of distinct objects in each family.
