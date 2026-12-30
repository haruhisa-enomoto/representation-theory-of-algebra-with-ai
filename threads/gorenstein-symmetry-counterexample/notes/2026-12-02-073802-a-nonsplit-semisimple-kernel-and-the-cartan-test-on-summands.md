# A nonsplit rational kernel passing the whole Cartan test

Date: 2026-12-02T07:38:02+09:00
Agent: finite_gluing
Status: proved/agent using the stated finite calculations.

Work with the two-sheet Frobenius cover F of the standard trivial extension of the fivefold rational 7708 algebra Λ. Let Z be the Schurian lift on Λ, W₀ and W₁ its inductions from the two layers, G=F⊕W₀⊕W₁ and L=End_F(G)ᵒᵖ. At j=W₀ let P=jL and T=D(Lj). For the attached construction B=(L,Lj;T²,k) with zero products and new vertex b, the old row of the outer return module K has the form X in the following case. Take a surjection X→T with kernel N satisfying Nj=0. Put Kb=k, with X⊗Lj=Xj→Tj=k induced by the given map, and let the b-to-old action be zero. For zero outer products the induced f-projective surjection onto the b-injective has kernel the inflation of N. The same conclusion applies to any admissible products for which that cover and kernel persist.

## Constructing X

Take C to be the 82×82 old Cartan, Cᵢₖ=dim Hom_F(G_i,G_k), so its rows are the right projectives. Write A for the 41×41 Cartan of the 39737-dimensional Schurian host given by the 7708 record in data/gorenstein-symmetry-counterexample/schurian-hosts.json. In sheet order, C has A on its diagonal and Aᵀ on both off-diagonals. Index from zero, listing L0,L1,L2,L3,U0,U1,U2,U3 on each sheet, residues 0 through 4 at each vertex, followed by one mark. The marks have indices 40 and 81.

Set n=C₂,*+C₆,*−C₇,* and let N be the direct sum of right L-simples with these multiplicities. Direct integer multiplication gives min n=0, sum n=1904, n₄₀=n₈₁=n₅₇=n₇₆=0 and n₄₇=2. The regular-label socle of P=Hom_F(W₀,G) is supported at 57,76. Indeed a socle element at a regular projective F-label Y is a map W₀→Y killed by postcomposition with all radical maps out of Y. Its image must lie in soc Y (use an embedding of Y/soc Y into a sum of F-projectives). Conversely all radical maps from Y into a summand of G kill this simple socle, since a map injective on it is a split monomorphism. Thus the regular-label socle is the conjugate-sheet top of W₀. The top of induction comes from the marked top of Z on the generating layer. Its upper part is U3_0 and its lower part is the top L3_1 of Q=N_old/V, in the notation of the original triangular witness. These give the stated indices. Hence Hom_L(N,P)=0.

There is a nonsplit extension over ℚ with this kernel. Specifically Ext¹_L(T,S₄₇) is one-dimensional. Here is the orientation and the computation. Write Iᵗ for the terms of a minimal F-injective resolution of W₀. All positive Ext from G to W₀ vanish by the two-sheet complete-Hom calculation. Applying D Hom_F(G,−) gives the minimal L-projective resolution of T; its terms are Hom_F(ν_F⁻¹Iᵗ,G). The minimality follows because all the maps between old injective terms belong to the radical, which is unchanged on the full subcategory of old projectives after passing to add G. Therefore the label multiplicities in its first term calculate Ext¹ against the corresponding simples.

To obtain I¹, resolve Z*=Hom_Λ(Z,Λ) minimally by right Λ-projectives. Since Z is totally reflexive, applying Hom_Λᵒᵖ(−,Λ) to this resolution gives a minimal projective coresolution of Z. Induce it to the generating F-layer. The result is still exact since the other layer of the induction is DΛ⊗_Λ−, exact on this coresolution by total acyclicity. Its terms are F-projective-injective, and its differential remains radical. In particular the top of ΩZ* at a Λ-label t gives precisely the multiplicity at its conjugate t′ in the degree-one L-projective term, the conjugation coming from ν_F⁻¹.

On the lower diagonal R of Λ, the restriction of Z* is Hom_R(Q,R), since a morphism from Z to a lower projective factors through Q. Upper right projectives restrict to zero on this diagonal because every map from an upper left projective into a lower projective vanishes. Consequently the minimal right projective cover and its kernel restrict at the lower vertices to their ordinary lower-algebra counterparts. The quotient Q is the lower left projective at L3_1 modulo its simple socle. Since R is Frobenius, Q* is the radical of the right projective at L3_1. On the opposite of the native paper-left core, of dimension 950, exact rational QPA gives

    top Ω² S_(L3_1) = S_(L1_1) ⊕ S_(L2_1).

After sheet conjugation these are indices 47 and 52. Thus a nonzero class in Ext¹_L(T,S₄₇) exists over ℚ. Push it out along a split inclusion of S₄₇ into the specified N. The resulting extension remains nonsplit, as its further pushout along a splitting projection is the original extension. This construction requires a nonzero extension class on that one copy only.

## The Cartan test and the syzygy of the b-injective

Put q=C e_j, w=e_jᵀC and v=q+nᵀ. For s=dim Kb=1 the whole ordinary Cartan in order old,b,f,g has block rows

    (C,q,wᵀ,2q),  (2qᵀ,1,1,1),  (vᵀ,1,1,1),  (vᵀ,1,2,1).

This matrix and its transpose have equal integral images. Here is a proof which applies to every n in the integral row lattice with n_j=0. Both w and qᵀ are rows of C, and Cᵀ is obtained by exchanging sheets in its rows. Over every ℤ/m the first kernel equations for an element (x,a,b,c) give b=0 by subtracting the last two equations, then (qᵀ−n)x=0 by subtracting the middle equation from the preceding one. The old equation gives z=x+(a+2c)e_j in ker C. Thus (qᵀ−n)z=0 and (qᵀ−n)e_j=1, forcing a+2c=0. Now Cx=0, qᵀx=vᵀx=0, and the last equation gives a+c=0, hence a=c=0. For the transpose equations the f and g names keep the same order. Subtract the satellite b equation from the g equation to obtain qᵀx=0. Then a+b+c=0 and the f equation gives c=−wx. The old equation becomes Cᵀx+(q−nᵀ)a=0. Its j component forces a=0, so Cᵀx=0 and wx=0. Both kernels are precisely (ker C,0,0,0). The orthogonal-complement description over ℤ/m and the structure theorem over ℤ give equality of the integral row and column lattices.

On this host every nonzero semisimple kernel prevents a finite side in the construction with ΩI_b=infl N. This conclusion does not assume n lies in the old row lattice. First, if either side is finite the whole Cartan must have equal integral row and column images. Project to the 82 old coordinates. The projection of the column lattice is im C because q,wᵀ are columns of C. Since im C=im Cᵀ, equality implies vᵀ lies in row C. This necessary condition applies to arbitrary return modules K. Consequently the L-restriction of each right projective has dimension in that row lattice, so the same is true of the restricted dimension of each perfect right module.

For a direct check that no old unit vector is even in the rational row span, put

    x=(3,3,−13,19,−13, 7,7,−9,7,−9, −20,12,−4,−4,12, −8,−8,8,−8,8,
       −19,13,−3,−3,13, −7,9,−7,9,−7, −12,4,4,−12,20, −8,8,−8,8,−8,16).

Integer multiplication gives Ax=Aᵀx=0. Therefore C(x,0)ᵀ=C(0,x)ᵀ=0. Every coordinate of x is nonzero, so every old unit vector pairs nontrivially with one of these right null vectors. Every simple summand of infl N has that unit vector as its restricted dimension. Thus this module cannot be perfect on the putative finite right-projective-dimension side. Together with the known right regular infinite dimension from the branching simple, this excludes all semisimple kernels, including the example above.

In fact, no old summand supported at regular labels of composition length 1, 2 or 3 can occur in this perfect syzygy. Reduce C modulo two and calculate its binary row span (rank 34). For each multiset of at most three regular labels, require that its dimension vector belong to that binary span and pair to zero integrally with the two displayed null vectors. The native-label computation tests 80, 3240 and 88560 multisets in the three lengths respectively. None satisfies all three conditions.

## Reproduction

The [reproduction manifest](../../../results/gorenstein-symmetry-counterexample/semisimple-kernel.md) identifies the verifier, input hashes and local output.

The verifier reads the published local 41-row Cartan and the original bound-quiver presentation, computes the stated native lower syzygy over ℚ, and checks the integer and binary calculations. Its JSON records the complete 82-vector of kernel multiplicities and both null vectors.
