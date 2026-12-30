# Arbitrary square-zero exterior coefficients with zero return Ext

Date: 2026-12-05T08:40:04+09:00
Agent: Codex subagent return_class
Status: proved/agent

Let k be any field and B a finite-dimensional Iwanaga–Gorenstein algebra. Let U,T be nonzero finite right B-modules with RHom_B(T,U)=0, including degree zero. Put I=DU⊗ₖT. For any square-zero extension 0→I→A→B→0 inducing the indicated B-bimodule structure, write ξ∈Ext²_B(U,T) for its class under the ordinary bar isomorphism HH²(B,Homₖ(U,T))=Ext²_B(U,T). No splitting, indecomposability, basicness, or cyclicity is required.

**Theorem.** Each regular injective dimension of A is finite under exactly the same conditions:

1. U and T are B-perfect; or
2. for some h≥0, the derived Nakayama functor satisfies νT≅U[h], the graded vector space Ext*_B(T,T) is k in degrees 0 and h+1 and zero elsewhere, and ξ:U→T[2] is an isomorphism in D_sg(B), with T imperfect.

If I=0 then A=B. The nonzero condition in the theorem avoids a redundant, undetermined coefficient in this case.

## Derived reduction

Use right modules, cohomological shifts, and F X=(infl X)⊗ᴸ_A B. For any finite A-module M, M⊗ᴸ_A B is perfect over B iff M is perfect over A: reduction of a minimal projective resolution stays minimal, with nonzero terms remaining nonzero as I is nilpotent. For X inflated from B, the triangle from I→A→B gives H⁻ʲ(FX)=D Ext_A^(j−1)(X,U)⊗T for j≥1, the boundary in degree one using the zero action of I. The cone of FX→X has shifted cohomology made of copies of T. It is right-orthogonal to every U[n], as follows by truncating far enough to the left for fixed n and using the return Ext hypothesis in its finite Postnikov tower. Consequently

    RHom_A(X,U) = RHom_B(FX,U) ≅ RHom_B(X,U).                       (1)

For X=B, this shows B⊗ᴸ_A B has precisely B in degree zero and I in degree −1, with canonical bimodule structures. The bimodule truncation triangle, tensored on the left, gives

    L X[1] → FX → X → L X[2],     L X=D RHom_B(X,U)⊗T.             (2)

For X=U the component of the last map projected to D End_B(U)⊗T[2] and then evaluated on id_U is ξ up to sign. Indeed the k-invariant of B⊗ᴸ_A B is the multiplication-defect class: in the two-sided bar model lift b in bar degree one by a k-linear section s(b); the difference in the next degree from the bar boundary of s(b)|s(c) is s(b)s(c)−s(bc)∈I, represented in degree one by 1|i|1. Tensoring on the left with U and applying U⊗_B DU→k gives its evaluation on U, the bar identification defining ξ. In particular this component is ξ itself whenever End_B(U)=k.

Let {e_i} be a complete set of primitive idempotents of B, lifted orthogonally to A. Write P_i=D(Be_i), J_i=D(Ae_i), V_i=D(Te_i). There are exact sequences

    0 → infl P_i → J_i → infl(V_i⊗U) → 0.                            (3)

Their connecting morphisms induce b_i:V_i⊗FU→FP_i[1]. Reduction via (2) makes FP_i bounded for all i since DB is perfect. If the left regular dimension of A is finite, all J_i are perfect, so FU is bounded by (3), and E_U=RHom_B(U,U) is bounded by (2), since T≠0.

If T is perfect then (2) makes all FP_i perfect. Since V_i≠0 for some i, (3) then makes FU perfect. Now (2) shows U is perfect. Conversely, when U,T are both B-perfect, (2) shows FP_i and FU perfect and (3) makes every J_i perfect. It remains to examine imperfect T.

## Finite left dimension aligns the coefficients

Let C=D_sg(B), a Hom-finite Krull–Schmidt category with Serre functor S=ν[−1]. The functor ν=−⊗ᴸ_B DB is an autoequivalence on Dᵇ(B) preserving perfects. Put V=ν⁻¹U and assume all J_i perfect. The b_i are isomorphisms in C, and the first arrow of (2) for P_i is an isomorphism there. Combining them gives, naturally on the additive category of injective B-modules, the isomorphism in C

    DT⊗ FU  ≅  ⊕_j D Hʲ(V) ⊗ T[j+2].                               (4)

Both sides here have an additional left B-action. More explicitly at e_i the coefficients are D(Te_i) and D(Hʲ(V)e_i), using RHom_B(P_i,U)=RHom_B(e_iB,V). Naturality in every morphism between the P_i follows by lifting the corresponding matrix of B-elements to A and applying the resulting map of (3). Its induced maps on the two ends depend only on the B-matrix, so (4) commutes with B. The identification of a complex of vector spaces with its graded cohomology is natural in the derived category of k. One may equivalently take the single regular sequence 0→DB→DA→DT⊗U→0 and obtain (4) by lifting the left B-action to left multiplication on DA; changing the lift acts as zero on its two ends.

For an indecomposable W of C take the multiplicity functor

    m_W(X)=Hom_C(W,X)/rad_C(W,X).

It takes values in finite k-vector spaces (its dimension is the multiplicity times the positive k-dimension of the residue division ring). Applying it to (4) gives an isomorphism of ordinary left B-modules

    (DT)^(dim m_W(FU)) ≅ ⊕_j (DHʲV)^(dim m_W(T[j+2])).              (5)

Taking W among the summands of T[j+2] for each j shows HʲV∈add(T), because T is nonzero in C. Thus V∈thick(T) in C. Also V cannot be perfect: perfect Serre duality and RHom_B(T,νV)=RHom_B(T,U)=0 would give RHom_B(V,T)=0, although projecting the highest cohomology of V onto a summand appearing in T gives a nonzero map V→T[−sup V].

For bounded finite M,N there is the natural triangle

    N⊗ᴸ_B RHom_B(M,B) → RHom_B(M,N) → stable Hom_B(M,N) → .        (6)

The last term computes Hom_C(M,N[n]) in degree n. It follows either by stabilization of syzygies or by quotienting maps between bounded-above projective resolutions by their subcomplex of finite-support cochains; this subcomplex is exactly the first term. Duality turns the first term into RHom_B(N,νM), with reversed degrees. With M=V,N=T this first term vanishes. If all indecomposable summands of T in C were shift-periodic, T itself would be shift-periodic. By (6), Hom_C(V,T[n])=Hom_D(V,T[n]) vanishes for n sufficiently negative, hence for all n by periodicity. As V∈thick(T) in C, its identity would vanish. This contradicts imperfection of V.

Choose an indecomposable W in T with a nonperiodic shift orbit in C. For X in C put p_X(z)=Σ_n dim_k m_{W[n]}(X) z^n, a finite Laurent polynomial. The polynomial p_T is nonzero and p_{T[j+2]}=z^{j+2}p_T. Write T=⊕_a T_a^{d_a} over B with pairwise nonisomorphic indecomposables, and m_{a,j}=[Hʲ(V):T_a]. By taking multiplicities of DT_a on both sides of (5), for each a we get

    d_a p_FU(z) = p_T(z) Σ_j m_{a,j} z^{j+2}.                      (7)

The polynomial p_T cancels in the Laurent domain. The polynomials Σ_j m_{a,j}z^j/d_a are the same for all a. Each nonzero HʲV therefore contains every T_a, with multiplicities proportional to d_a. If the first and last nonzero degrees a<b differed, projection V→HᵇV[−b], a nonzero map from HᵇV to HᵃV through a common summand, and inclusion HᵃV[−b]→V[a−b] would give a negative self-Hom of V, nonzero on degree b. This is impossible since V=ν⁻¹U and U is a module. There is one degree h, necessarily nonnegative by Ext_B^h(P_i,U)=H^h(V)e_i. By the proportionality and Krull–Schmidt there are a nonzero module R and positive integers r,t with HʰV=R^r, T=R^t. Thus νR=U₀[h] and U=U₀^r for a module U₀, by taking an indecomposable decomposition of νR or its single cohomology.

Evaluating (4) at any e_i with Re_i≠0, direct-sum cancellation gives FU₀≅R[h+2] in C. Set E=Ext*_B(R,R)=Ext*_B(U₀,U₀), bounded by the observation after (3). Apply (6) at M=N=R. Its finite-support term vanishes since νR=U₀[h] and RHom_B(R,U₀)=0. Thus Hom_C(R,R[j])=Eʲ in all integer degrees, including vanishing in negative degrees. In C, (2) for U₀ shifted by h−1 now reads

    (DE⊗R[h])^(rt) → R[2h+1] → SR → (DE⊗R[h+1])^(rt).             (8)

Let ℓ=max{j:Eʲ≠0}, e_j=dim Eʲ. Under Hom_C(R,−[n]), the last term of (8) has highest nonzero n=ℓ−h−1; the preceding term SR has highest n=0 and is nonzero there by Serre duality. The second term has highest n=ℓ−2h−1. If ℓ<h+1 the second and last groups are both zero at n=0, impossible. If ℓ>h+1 the highest last group must inject in that for R[2h+2+n] and this target is zero. Thus ℓ=h+1. At n=−2h−2 the SR group vanishes and the last-to-next arrow gives an injection (D E^(h+1)⊗End_C(R))^(rt)→End_C(R). It follows rt=e_(h+1)=1. The restriction of the first arrow in (8) to its R[2h+1] summand induces an isomorphism on End_C(R), hence is an isomorphism. Cancelling it gives

    SR ≅ ⊕_(0≤j≤h) R[h+1+j]^(e_j).

The total number of indecomposable summands of SR equals that of R and is positive, so Σ_(0≤j≤h)e_j=1. Hence e₀=1, the intermediate e_j vanish, r=t=1, and νT=U[h]. In the cancellation the boundary map projected to the j=0 summand is an isomorphism. Shifting it back and applying the bar identification after (2) shows that ξ:U→T[2] is an isomorphism in C. This proves necessity, including brick endomorphism rings for both coefficients.

## The two singular conditions suffice

Assume case 2. Formula (2) gives a_i:D(Te_i)⊗T[h+2]→FP_i[1] invertible in C and on H^(−h−2). Also LU[1]=T[1]⊕T[h+2]. Its T[h+2] summand maps by g to FU, invertibly in C since the complementary component of the boundary is ξ and is invertible there. The map g is also invertible on H^(−h−2). Thus V_i⊗g identifies the source of b_i in C. The composite b_i(V_i⊗g) factors uniquely through a_i in Dᵇ(B) since its cone P_i[1] and the shift P_i receive no maps from T[h+2]. The intervening matrix has entries in End_B(T)=k, detected by H^(−h−2). As in the Tor computation before (1), by naturality this last matrix is the dual of the connecting map

    Ext_B^h(P_i,U) → Homₖ(V_i,Ext_B^(h+1)(U,U)).                    (9)

Here both ordinary Ext groups into U are identified with those over A by (1). Both sides of (9) have dimension dim Te_i, so we prove injectivity.

Every v∈V_i gives its usual module map v:T→P_i by v(t)(b)=v(tb). Pulling (3) back along the corresponding copy of U gives a morphism ζ_v:infl U→infl P_i[1]. Write z_v:FU→P_i[1] for its adjoint. On LU[1]=T[1]⊕T[h+2] this map is (v[1],0). The second component vanishes by degree; the first is the action of I in the pulled-back extension, via the degree-one Tor connecting map. Explicitly a lift in J_i of v⊗u, multiplied by d⊗t∈I, restricts to the functional b↦d(u)v(tb) on Be_i. By End_B(U)=k the evaluation U⊗_B DU→k is an isomorphism, giving precisely v. This description works for a map v with arbitrary kernel.

Let C_v=Cone(v:T→P_i), with q_v:P_i→C_v and δ_v:C_v→T[1]. The commuting square given by LU[1]→T[1] and z_v extends to a map from triangle (2) for U to the shift by one of the triangle for v. Thus some ψ_v:U→C_v[1] satisfies

    δ_v[1] ψ_v=±ξ,       ψ_v (FU→U)=q_v[1] z_v.

The first equality makes ψ_v invertible in C since P_i is perfect. For f∈Ext_B^h(P_i,U), return orthogonality supplies the unique f_v:C_v→U[h] restricting to f. By the second equality and adjunction, evaluation of (9) at v is f_v[1]ψ_v in ordinary Ext, up to sign.

For f≠0 choose v with nonzero Serre pairing against f. The perfect pairing used here is between Ext_B^h(P_i,U) and Hom_D(U,νP_i[−h])=Hom_B(T,P_i), using νT=U[h]. This choice makes f_v nonzero in C. Indeed if f_v vanished there, (6) would lift it to the finite-support term for C_v and U. The ensuing restriction f in the finite-support term for P_i and U (equal there to ordinary Ext since P_i is perfect) would restrict to zero in the finite-support term for T and U. Dualizing this last restriction in degree h gives

    Hom_D(U,νT[−h]) → Hom_D(U,νP_i[−h]),     w ↦ νv[−h] w.

It takes the chosen isomorphism U→νT[−h] to the functional corresponding exactly to v, which evaluates nontrivially on f. Contradiction. Thus f_v[1]ψ_v is nonzero in C and hence already in ordinary Ext. This proves injectivity in (9). Therefore b_i is invertible in C for every i. All J_i are perfect, proving sufficiency.

For the opposite algebra the coefficients are DT,DU in the positions U',T'. Vector-space duality preserves perfects between the two sides of an Iwanaga–Gorenstein algebra. Also ν_op D=Dν⁻¹, so νT=U[h] is equivalent to the opposite condition ν_op(DU)=DT[h]. Self-Ext of DU equals that of U and hence that of T here. The opposite class is the degree-two version of Dξ up to connecting sign, by reversing the bar construction. Both criteria are therefore opposite invariant, establishing Gorenstein symmetry for A.

## The ordinary dual-number diagram

In the diagram of proof claim 94 the quotient B has diagonal k,Q and intervening module C, with Q split local. Write X=(k,H;p), Y=(k,Z;a), E=ker(p), W=ker(a). Suppose B is Gorenstein and RHom_B(Y,X)=0. Then either regular dimension of A is finite precisely when E and W are projective over Q. In particular, a nonsplit ordinary diagram under these hypotheses has both regular dimensions infinite.

Indeed, for every finite Q-module M, projective resolutions supported on f give Ext_B^*((0,M),fB)=Ext_Q^*(M,Q) and Ext_B^*((0,M),eB)=Ext_Q^*(M,C). Both Q and C have finite right injective dimension. Any module of finite projective dimension over a finite-dimensional local algebra is projective: its last nonzero differential in a positive-length minimal free resolution cannot be injective, by multiplying a nonzero generator coefficient in the appropriate socle by the radical matrix. Dualizing, Q and C are injective. Thus Q is Frobenius (it is split local), and C is Q-projective.

The cover eB→Y has kernel (0,W), whose projective dimension over B is precisely the projective dimension of W over Q. Likewise X is perfect iff E is projective. If Y is imperfect, W≠0 and Z≠0, since for Z=0 the kernel would be the projective C. In that case Hom_B(Y,B)=0: maps to fB vanish as a is onto, while a map to eB forces its scalar λ on the e-component to satisfy λ id_C=ga for g:Z→C, forcing λ=g=0. Thus νY=X[h] would give h≥1 from H⁰(νY)=D Hom_B(Y,B). However Ext_B¹(Y,Y)=Hom_Q(W,Z) because the restriction of every map eB→Y to W vanishes. This group is nonzero since W and Z have a common simple quotient and submodule, respectively, over local Q. In case 2 with h≥1 it would have to vanish. Only case 1 survives. If both regular dimensions are finite, E is projective, giving Ext¹_Q(E,Z)=0. The [ordinary diagram and its extension class](2026-12-05-082655-the-ordinary-extension-class-of-the-dual-number-corner.md) identify this class group with the algebra extension class group. Its defining sequence splits.
