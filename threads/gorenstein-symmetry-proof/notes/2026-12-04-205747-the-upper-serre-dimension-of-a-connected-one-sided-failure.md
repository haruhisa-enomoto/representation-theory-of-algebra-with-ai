# A lower bound on the regular dimension throughout a derived class

Date: 2026-12-04T20:57:47+09:00
Agent: Codex subagent serre_proof
Status: proved/agent

All tensor products between different algebras and all duals of vector spaces are over the ground field k. Modules are right modules. Write D for k-duality.

Let n=pd(DA_A)<∞. From any hypothetical failure of Gorenstein symmetry with n≥2 one can construct a connected failure H of the same finite left regular dimension n such that every ordinary algebra derived equivalent to H has finite-side dimension at least n. This holds over the original field. The construction rules out an unconditional strict decrease of the regular dimension by a tilting or cotilting equivalence at every input. The constructed algebra has a removable source. A reduction allowed to cut away vertices may remove the obstruction before carrying out a derived equivalence.

## A top-degree criterion

Put ν=−⊗ᴸ_A DA on per(A) and Θ=RHom_A(DA,A), with its two A-actions. For m≥1 let

    b_m = max { j : Hom(ν^m A,A[j]) ≠ 0 }.

Then 0≤b_m≤mn, the sequence is subadditive, and its limiting ratio h=lim b_m/m satisfies

    h=n  if and only if  Ext^n_A(DA,A)^{⊗_A m} ≠ 0 for every m≥1.

The number h is a lower bound for the finite left regular dimension of every finite-dimensional k-algebra k-linearly derived equivalent to A. More generally, if there is some d≥1 with the displayed tensor power zero at m=d, then h≤n−1/d. A nonzero perfect object X with ν^p X≅X[q] gives h≥q/p for p≥1.

To see this, DA is right perfect, so the right adjoint RHom_A(DA,−) on D(A) is naturally −⊗ᴸ_A Θ. The evaluation map giving this identification is an isomorphism on A and both functors preserve direct sums. Thus RHom_A(ν^m A,A) has underlying cohomology H*(Θ^{⊗ᴸ_A m}). The bounded-above tensor estimate gives b_(m+t)≤b_m+b_t. At the upper edge of a derived tensor product the ordinary tensor of the top cohomologies is the only contributor. This follows by truncating each factor below the indicated cohomology degree and using that a derived tensor of complexes in degrees ≤u and ≤v lies in degrees ≤u+v. Consequently

    H^{mn}(Θ^{⊗ᴸ_A m}) = H^n(Θ)^{⊗_A m}.

The right Serre functor ν is fully faithful, so ν^m A is nonzero. It can be represented by projectives in degrees [−mn,0]. Indeed, for any projective P the complex νP is a right injective with a projective resolution in [−n,0]. Applying ν to the stupid filtration at each iteration and realizing successive extensions gives the stated interval. The dual against A detects any nonzero perfect object by double duality, so b_m∈[0,mn]. Subadditivity now gives the limit h=inf_m b_m/m and the claimed upper-edge equivalence.

For any split generator T use the same b_m(T) with both copies of A replaced by T. There is an interval [u,v] such that T is built, using extensions and retracts, from shifts A[s] with u≤s≤v. Applying ν^m to this description in the source and the original description in the target gives b_m(T)≤b_m(A)+v−u. The reverse bound follows by writing A in terms of shifts of T. A k-linear equivalence transports the right Serre functor by its defining pairing, so h is independent of the generator and invariant under equivalence. Since h≤d for an ordinary representative with pd(DΛ_Λ)=d<∞, it bounds that dimension below. The same shift-interval inequality for any nonzero perfect X gives tq≤b_(tp)(A)+v−u when ν^p X=X[q], by the identity of X[tq]. This proves the periodic-object bound.

The regular-generator formula is the upper Serre dimension in its customary sign convention: by one application of the right Serre identity, b_m=−min{j : Hom(A,ν^{m+1}A[j])≠0}. See Elagin and Lunts, *Three notions of dimension for triangulated categories*, for the general invariant: [Elagin and Lunts](https://arxiv.org/abs/1901.09461). The calculations above also apply when ν is only a right Serre embedding. The top Ext tensor test and the asymmetric input for the construction below are proved here.

## A connected construction over the original field

Let K=k(1⇉2) with arrows a,b and write P_i=e_iK, I_i=D(Ke_i). The modules R and R′ both have one-dimensional spaces at vertices 1 and 2, with arrow pairs (1,0) and (0,1), respectively. The presentation of R is

    0 → P₂ —b→ P₁ → R → 0.

Applying Hom(−,R′) gives an isomorphism between its two nonzero spaces since b acts as the identity on R′. Thus RHom_K(R,R′)=0. Applying ν_K gives I₂→I₁, surjective with kernel R: the vertex-1 map on the two coordinates of I₂ projects onto the coordinate indexed by b. Hence ν_K R=R[1].

For n≥2 put G=K^{⊗ n}, X=R^{⊗ n}, and N=R′⊗K^{⊗(n−1)}. Finite tensor-product projective resolutions give

    pd_G N=1,    ν_G X=X[n],    RHom_G(X,N)=0.

For the last equality one applies Künneth to projective resolutions of the n factors of X. The global dimension of G is at most n because its simples are external products of the vertex simples and those have projective dimension ≤1 over K. The indicated periodic object forces pd(DG_G)≥n, so equality holds.

Start with any A of finite left regular dimension n≥2. Let B=A×G and let M=A⊕N be a right B-module via the two factors. Adjoin a scalar source f with row M:

    H = [ k   M ]
        [ 0   B ].

Denote by i the inflation from B into right H-modules supported on e=1−f. This functor sends projectives to projectives, since eH has zero component at f. The new source simple S_f is a right injective. Its projective presentation has kernel iM, so pd_H S_f≤2. For each old indecomposable injective J there is a right H-injective extending it, with old component J and new component Hom_B(M,J). The submodule iJ has quotient a direct sum of S_f. As pd_B J≤n, this puts the projective dimension of every right H-injective at most n. Hence pd(DH_H)≤n.

For a perfect old complex T, the right H-complex ν_H(iT) has old restriction ν_B T. Its new component is D RHom_B(T,M): term by term in an old projective complex this follows from (ν_H iT)f=D Hom_H(iT,fH) and restriction of fH to B. For T=X the new component is acyclic. The inclusion of the inflated old restriction into ν_H(iX) therefore induces an isomorphism in D(H). Consequently

    ν_H(iX) ≅ i(ν_B X) ≅ (iX)[n].

This gives h(H)≥n. Equality holds by the bound for right injectives. In particular the ordinary tensor powers of Ext^n_H(DH,H) are all nonzero. Every ordinary derived representative of H has finite left regular dimension at least n whenever that dimension is finite.

The algebra G is connected, as is evident from its product quiver. Every block of B acts nontrivially on M: the A summand meets every old A block and N is nonzero over G. A central idempotent of H is block diagonal, since it commutes with e and f. Its scalar entry λ∈{0,1} and central idempotent z of B satisfy λM=Mz, in the sense that λm=mz for all m. This forces z to equal λ on every block of B. Thus H is connected, including when A had multiple blocks.

If the right regular dimension of H were finite, every inflated old projective would have a finite injective resolution. Restriction to e is exact and takes every right H-injective to a right B-injective or zero, as the row description above shows. Thus every right B-projective, and in particular the right regular A-module, would have finite injective dimension. Therefore any input A with infinite right regular dimension gives a connected H with that same infinite right dimension.

The module iX lies in the image of every positive power of ν_H, because ν_H^m((iX)[−mn])=iX. Thus this particular obstruction to shortening occurs wholly inside the image of the right Serre functor even when the original asymmetry survives. The argument leaves open reductions that first remove a proper subcategory or a corner. It also leaves intact the dimension-lowering criterion for a transported full partial tilting module in proof claim 49: the dual regular module of the new algebra varies with its ordinary generator.

In fact this construction preserves the whole compact regular quotient. Restriction from H to B sends perfect objects to perfect objects, since the additional projective fH restricts to M of finite projective dimension. Inflation in the other direction preserves projectives. For any perfect H-complex W the quotient of W by its inflated old component is a complex of sums of S_f. Hence restriction and inflation identify per(H)/thick(S_f) with per(B). The remaining H-injective rows restrict to all the B-injective rows, and inflation of each such row differs from its H-injective extension by sums of S_f. Consequently

    per(H)/thick(DH) ≅ per(B)/thick(DB) ≅ per(A)/thick(DA),

since the G-factor has finite global dimension. The same argument on the bounded module-derived category, with S_f perfect, identifies D_sg(H) with D_sg(A). The opposite singularities agree too. For left H-modules the component supported on f is a submodule, every such module is a sum of copies of the simple projective Hf, and the quotient is the inflated old module. Restriction preserves projectives, while an inflated old left projective P has projective dimension at most one by the surjection He⊗_B P→P with kernel supported on f. Thus restriction and inflation induce inverse equivalences of the left singularity categories, and the G-factor again has zero singularity category. Both stabilized syzygy categories therefore persist along with the compact regular quotient, although the derived obstruction is already maximal. This assertion only concerns syzygies after stabilization.

## Tensor nilpotence alone does not permit descent

There is also a connected finite-global-dimension example over each field with h strictly between n−1 and n and with tensor-nilpotent top Ext. Fix ℓ=2n, n≥1, orient the line 1→2→⋯→ℓ, and let L be its path algebra. For its interval modules [i,j] denote P_i=[i,ℓ] and I_i=[1,i]. Then ν P_i=I_i. For j<ℓ the projective presentation P_(j+1)→P_i maps under ν to the surjection I_(j+1)→I_i with kernel [i+1,j+1]. Thus ν[i,j]=[i+1,j+1][1]. Starting from P_i, one application gives I_i, a further ℓ−i applications give P_(ℓ−i+1)[ℓ−i], one gives I_(ℓ−i+1)[ℓ−i], and the remaining i−1 applications give P_i[ℓ−1]. Therefore ν_L^{ℓ+1}L≅L[ℓ−1] as an object.

Put C=L^{⊗ n}. Its ordinary global dimension is at most n by tensoring simple resolutions. On the regular generator ν_C^{ℓ+1}C≅C[n(ℓ−1)], by tensoring the preceding object formulas. Evaluating b_m on multiples of ℓ+1 shows

    h(C)=n(ℓ−1)/(ℓ+1)=n−2n/(2n+1)>n−1.

Thus pd(DC_C)=n and every ordinary derived representative has finite left regular dimension at least n whenever that dimension is finite. At the same time h(C)<n, so some ordinary tensor power of Ext^n_C(DC,C) is zero. In fact b_(ℓ+1)=n(ℓ−1)<n(ℓ+1), which gives nilpotence by exponent ℓ+1. This demonstrates exactly what the upper-edge test can lose. For the known calculation of Serre dimensions for tensor powers of path algebras see A. Elagin, *Calculating dimension of triangulated categories*, [Path algebras and tensor products](https://arxiv.org/abs/2004.04694).
