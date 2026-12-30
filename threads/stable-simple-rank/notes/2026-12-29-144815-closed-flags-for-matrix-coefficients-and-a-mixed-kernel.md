# Closed flags for matrix coefficients and a mixed kernel

Date: 2026-12-29T14:48:15+09:00
Agent: Codex /root/sections.
Status: proved/agent. No independent audit or owner check.

Use a finite field k with q elements and a normalized symmetric biadjoint stable pair F from B to A, G from A to B as in [Claim 93](../CLAIMS.md#93-coefficients-on-a-projective-correction), with FG=1⊕Q and GF=1⊕P. Assume the hypotheses of the linear incidence note there. A,B are split basic throughout. Let E=M_s(k) for s≥1. Write 𝒟_A for the coefficient category of Claim 93. Its objects are A-modules I with an action of E on QI, its morphisms f intertwine these actions via Qf. The ordinary subcategory consists of actions induced from I. This is just A⊗E-mod, identified with A-mod via e_11, and bar denotes this equivalence. Likewise for B. Use finite-dimensional objects.

The lifted functors G*, F* have ordinary unit and counit corrections. A reduced diagram D consists of I in 𝒟_A, K in 𝒟_B and ρ:G*I↠K with adjoint σ:I↪F*K. The objects T=ker ρ and V=coker σ are ordinary by Claim 93. There is a canonical short exact sequence of ordinary B⊗E-modules

    δ: 0→T→PK→G V→0,

the middle action being the given one on PK. In fact G*σ embeds T in the kernel PK of the counit, and the cokernel there is G*V by the snake lemma. Dually one has 0→FT→QI→V→0. Let i,k' be the ordinary dimension columns of I,K before taking any bar. Write L_a,S_b for A,B-semisimple modules with columns a,b and put H_{ji}=dim Hom_B(G L_{e_i},S_{e_j}).

A flag of D is a flag of subobjects I_c in I, with I_0=0, I_r=I, and K_c=ρ G*I_c. Call it closed if for all c

    I_c=σ⁻¹(F*K_c).

Equivalently these are the reduced subdiagrams whose complementary quotients are also reduced. Put μ_R(D) equal to the signed count of strict closed flags, sign (−1)^r.

## Formula

Let M be the Euler product over paired nonordinary simples, with the factor 1/(z^i w^k'; q^d)_∞ where q^d is the order of their common endomorphism field. Use the formal q-product convention 1/(x;q)_∞=Σ_{j≥0} x^j/(q;q)_j, (q;q)_j=∏_{l=1}^j(1−q^l), and product factorials for multi-indices. Set Z=z^s,W=w^s componentwise. Put

    A₀(Z,W)=Σ_{a,b} q^{bᵗ H a} Z^a W^b / ((q;q)_a (q;q)_b),
    U=∏_i (Z_i;q)_∞,          V₀=∏_j (W_j;q)_∞,       K₀=U V₀ A₀.

For D define Θ_D by the coefficients

    [Z^a W^b] Θ_D = q^{bᵗ H a} / ((q;q)_a (q;q)_b)
                  · #{ (u:L_a→bar V, v:bar T→S_b) : v_* (G u)^* bar δ = 0 }.

Then

    M/K₀ = Σ_D μ_R(D) z^i w^k' Θ_D(Z,W) / (|Aut D| A₀(Z,W)).                 (1)

The sum is over isoclasses. For the zero diagram the summand is 1. The ordinary part imposes powers s in the kernel variables, even when QI and PK can carry E actions for smaller ordinary dimensions.

## Proof

For a B-module Y write b(Y) for its top column. The one-flag computation of [Claim 91](../CLAIMS.md#91-a-convergent-joint-hall-product) with the ordinary categories replacing the cofree ones gives

    M/K₀ = Σ_D μ(I) z^i w^k' A₀(Z,q^{b(bar T)}W) / (|Aut D| A₀(Z,W)),      (2)

where μ(I) is the ordinary subobject-lattice Möbius number in 𝒟_A. The notation q^c multiplies the individual W_j by q^{c_j}.

Indeed write T(I) for the largest ordinary subobject of G*I, which exists by closure under sums and quotients. The nonordinary simple pairing gives

    M/U = Σ_I μ(I) z^i w^{[G*I/T(I)]}/|Aut I|.

Expand the quotient weight by subobject Möbius inversion in bar T(I) exactly as in Claim 91. For each ordinary Y⊂G*I with quotient K this contributes Ψ(bar Y,W)=∏_j(W_j;q)_{b(bar Y)_j} times w^k'. For semisimple I the adjoint kernel of G*I→K is an ordinary semisimple summand, say corresponding to L_a. The quotient diagram is reduced and bar Y splits as bar T⊕G L_a. Indeed the adjoint kernel lies in F*Y by the unit and is ordinary, and G* of that kernel lies in Y. The split semisimple count cancels its stabilizer with the cross term of μ, yielding precisely Z^a/(q;q)_a for its sum. Thus the kernel factors after multiplication by U sum to

    U Σ_a Z^a Ψ(bar T⊕G L_a,W)/(q;q)_a = U V₀ A₀(Z,q^{b(bar T)}W).

This proves (2).

To replace μ(I), group strict flags by their distinct values of K_c. Write the first terms of constant runs as D_0=0,D_1,…,D_m=I_* in I, and denote their images by K_0<…<K_m=K. No nonzero subobject has zero image, by adjunction and injectivity of σ. For j<m the rest of the j-th run is an arbitrary strict flag above D_j in

    D_{j+1}∩σ⁻¹(F*K_j).

This follows directly from ρ G*L⊂K_j iff σ L⊂F*K_j. Summing the signs over such a run gives zero unless the displayed intersection equals D_j, by the subobject-lattice Möbius identity. The final run gives μ(I/I_*). Consequently

    μ(I) = Σ_{I_*⊂I, ρ G*I_*=K} μ_R(I_*,K) μ(I/I_*).

Indeed the equalities D_j=D_{j+1}∩σ⁻¹(F*K_j) imply D_j=I_*∩σ⁻¹(F*K_j) by descending induction.

Group (2) by the terminal reduced diagram D_*=(I_*,K). Inside F*K the enlarged sources I are exactly the inverse images of ordinary subobjects of V_*=F*K/I_*. Denote their bar images by L⊂bar V_*. The enlarged kernels have bars T_L given by the inverse image of G L in bar δ_*. These correspondences hold for automorphisms, so summing over actual L with denominator |Aut D_*| gives precisely the original groupoid count. Dropping stars, the kernel to be substituted is

    Σ_{L⊂bar V} μ(L) Z^{[L]} A₀(Z,q^{b(T_L)} W).

Only semisimple L occur. For such L of column c the long exact sequence of 0→bar T→T_L→G L→0 gives

    q^{bᵗ b(T_L)} =
        q^{bᵗ H c} · #{v:bar T→S_b : v_* (G L ↪ G bar V)^* bar δ=0}.

Multiplying out the coefficient of Z^a W^b, the factor μ(L)(q;q)_a/(q;q)_{a−c} counts surjections L_a→L. A split surjection does not affect vanishing of a pullback. Summing gives Θ_D and proves (1).

## Integral normalized kernels

All coefficients of Θ_D/A₀ are integers. Indeed the preceding expression reduces this to A₀(Z,q^b W)/A₀(Z,W) with b≥0. For shifts by one at a single W_j,

    A₀(Z,q^{e_j} W)/A₀(Z,W) = 1−W_j A₀(q^{H_{j,*}}Z,W)/A₀(Z,W).

This follows by differencing the defining sum. The dual identity shifts one Z_i. Multiplying elementary shifts with arguments shifted as needed expresses every multiple shift in terms of these elementary ratios. These recursions prove integrality by induction on total degree.

## Uniform divisibility for large augmentations

Suppose s≥2. Enlarge F by r external summands A⊗_k B with matching B⊗_k A in G and take the normalized pair. Fix an odd prime p dividing q−1 and put c=v_p(q−1). For arbitrarily large L, taking r sufficiently large depending only on L and the original algebras gives

    v_p([z^i w^k'](M/K₀−1)) ≥ L c

in every degree. In fact the contribution from each nonempty ordinary closed flag of reduced diagrams on fixed modules I,K, summed over all compatible coefficient actions and divided by the full group orders of the underlying changes of bases, has valuation at least L c (dim I+dim K).

Fix the underlying ordinary reduced diagram without actions and an ordinary closed flag. Let 𝔈 be the algebra of compatible pairs (h,k) of endomorphisms of QI,PK preserving that flag. By the linear incidence calculation of Claim 93, projection to h identifies this algebra with the h preserving QI_a and restricting on FT⊂QI to Fτ for τ∈End_B(T). Indeed compatibility forces preservation of the flags PK_a by the lifted action; preservation of QI_a suffices since ρ G I_a=K_a. A compatible E-action is a unital map M_s(k)→𝔈 by applying the calculation to each matrix unit. The kernel Θ_D depends only on the underlying diagram whenever such actions exist. The ordinary exact sequence δ is the sum of s copies of bar δ and Krull–Schmidt on diagrams determines the bar sequence up to isomorphism.

Write i₀=dim_k I and k₀=dim_k K. The algebra 𝔈 contains many nonzero orthogonal idempotents, as follows.

If k₀≥i₀, split from FK a free summand L'=A⊗U of rank at least r k₀−(dim A)i₀ respecting the flags F K_a and with projection killing σ I. The external copies have the split filtered form A⊗(k^r⊗K). The coefficients in the second factor of σ I span a subspace of dimension at most (dim A)i₀. Take a flag-compatible linear complement U to that subspace. Thus V has this free filtered summand L'. The surjection QI→V sends QI_a onto the image of F K_a, since F G I_a=I_a⊕Q I_a and Fρ sends I_a inside σ I. Lift the summand L' over this surjection respecting the flag by projectivity at the successive entry stages. Its coordinate projections give the required idempotents on QI killing FT.

If i₀≥k₀, first split off L'=B⊗U in GI of rank at least r i₀−(dim B) k₀ respecting G I_a, lying in T. The external copies have the form B⊗(k^r⊗I). Use a flag-compatible basis of the kernel of the map on generators to K. Let τ:GI→L' be the projection. Regard QI as FGI/η_A I. Extend Fτ·η_A:I→FL' along σ:I→FK to a map b:FK→FL' respecting the filtrations. For each summand of L' entering at stage a the prescribed map to its F-image vanishes on I_{a−1}=σ⁻¹(F K_{a−1}) by closedness. Extend it by zero on F K_{a−1}, then across FK by injectivity of that projective F-image. Now Fτ−b Fρ descends to QI and is the desired filtered retraction to FL'. The projections to the individual summands coming from B-projectives in L' give the required idempotents via the splitting.

Consequently if 𝔈/rad 𝔈=∏_u M_{d_u}(k_u) with finite field extensions k_u, we have

    Σ_u d_u ≥ (r−max(dim A,dim B))(i₀+k₀)/2.

If M_s(k) acts, all d_u are divisible by s. The number of actions has p-adic valuation at least (1−1/s)c Σ d_u. Indeed the unit group acts by conjugation with stabilizer the units in the commutant. In the residue matrix factors the commutant has block sizes d_u/s by ordinary matrix units. Thus each orbit has order divisible by the product of |GL_{d_u}(k_u)|/|GL_{d_u/s}(k_u)| up to powers of the characteristic of k. The claimed lower bound follows directly. This uses only containment of the stabilizer image in the indicated commutants.

On the other hand |GL_{i₀}(k)||GL_{k₀}(k)| has valuation at most (c+1)(i₀+k₀), by v_p(q^a−1)=c+v_p(a) for odd p, proved by binomial expansion. Summing over actual module structures, maps and flags with these full group denominators gives exactly the groupoid coefficients of (1). The integral normalized kernels complete the proof.

At this stage K₀ is the only contribution at low (q−1)-adic order. Its two coordinate sets still have activity coupled by H. No interchange of unmarked sums follows.
