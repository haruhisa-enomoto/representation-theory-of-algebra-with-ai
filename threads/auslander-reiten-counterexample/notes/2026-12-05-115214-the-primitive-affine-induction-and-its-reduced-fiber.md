# The primitive affine induction and its reduced fiber

Date: 2026-12-05T11:52:14+09:00
Agent: OpenAI Codex, translation assignment.
Status: proved/agent.

Let k=F25, q=25, A=Z[1/q]², L=SL₂(Z), Λ=L×⟨t⟩ and Γ=A⋊Λ. The factor L acts in the usual way, and t multiplies A by q. The injective map φ multiplies A by three and fixes Λ. Its index is nine. For n≥2 let X_n be the primitive character pairs of the finite translation quotient A/3ⁿA. In coordinates these are the pairs in (Z/3ⁿ)² not both divisible by three. Define P_n over k by taking the primitive rational summand of the group algebra k[A/3ⁿA]. After separable extension it has one vector v_x for each x∈X_n. The translations act by x, and Λ permutes the basis. This presentation descends since arithmetic permutes the same basis. Write β_n(v_x)=1. This defines a Λ-equivariant functional over k. In particular, there is one rational module here, with no extra coefficient sheet.

For rooted modules use triples (V,W,β) with a Γ-module V, a Λ-module W, and a Λ-arrow Res V→W. Put Q_n=(P_n,k,β_n), O(V)=(V,0,0), and J=(0,k,0). The cone convention is the usual one for cohomological complexes, with k[−j] in degree j.

## The ordinary adjunction before correction

The functor G sends (V,W,β) to (Res_φ V,W,β). This makes sense because φ fixes Λ. Its right adjoint F sends (V,W,β) to (Coind_φ V,W,β ev₁), where ev₁ is evaluation at the identity coset. The defining graph condition for morphisms is preserved by the restriction–coinduction adjunction, including the root arrow. Restriction, coinduction and the root identity are exact; the same adjunction holds on derived categories. It tests every module. The index-nine group inclusion also identifies induction and coinduction on bulk modules.

The counit on bulk marks is

    ε_n: Res_φ P_(n+1) → P_n,       v_y ↦ v_(3y).

Here 3y denotes the character obtained by precomposing with multiplication by three. The adjoint map P_(n+1)→Coind_φ P_n is an isomorphism. Indeed the weight y occurs once in each side: inducing a single weight x to A extends it to its nine lifts; the restriction from Γ to A is the ordinary finite-index abelian induction since Γ=Aφ(Γ). The displayed map has nonzero component at every lift by evaluation at 1. Moreover β_n ε_n=β_(n+1), so FQ_n=Q_(n+1) with its literal frame. The map v_x↦(1/9)∑_(3y=x)v_y is a rational Γ-linear section of ε_n in the restriction. Therefore

    G F Q_n = Q_n ⊕ O(R_n),       R_n=ker ε_n.

The counit is the projection, on both the root and the bulk. Each primitive fiber has the regular permutation system of nine lifts, and R_n is the eight-dimensional augmentation-zero part on each such fiber. In particular the raw counit is not invertible.

## Exact marked tests of the fiber

Put K=RΓ(Λ,k) and C_n=RΓ(Λ,k[X_n]) in the split-geometric notation, with Galois descent understood. In fact C_n is a k-complex whose scalar extension is the one denoted by that expression. The increasing cyclic subgroups of Z[1/q] give no positive cohomology over k with trivial coefficients. Restriction on degree-one group cohomology is multiplication by q=0; both the inverse limit and its first derived limit vanish, and the degree-zero inverse system is constant. Two applications of the group extension calculation give this for A as well. A deep congruence sublattice kills each marked coefficient Hom. Its finite quotient has order prime to five, so positive A-cohomology vanishes on all these Homs. The A-invariants of a bulk cross vanish for unequal heights, and the same-height invariants are diagonal functions on X_n. The map from these functions to P_n^∨ given by β_n is a Λ-isomorphism. Hence RHom_Γ(P_n,P_n) and RHom_Λ(Res P_n,k) are both C_n, and this comparison is the identity in the indicated coordinates.

Over the splitting field the operator t permutes X_n with order 3^(n−1), prime to five. The unit-averaging idempotent splits its invariant subcomplex equivariantly for L, and t−1 is invertible on the complement. Thus C_n is RΓ(L,k[X_n/⟨q⟩]) tensored with the two-term arithmetic complex k⊕k[−1], after splitting. L is transitive on the quotient set. The stabilizer J_n of an orbit has index 8·3^(n−1). It is torsion-free for n≥2. Indeed a torsion element with primitive eigenvector modulo 3ⁿ and eigenvalue a≡1 mod 3 must have characteristic polynomial X²+X+1, among the nonidentity finite-order integral determinant-one matrices (−I acts individually by −1). But a²+a+1≡3 mod 9, impossible on a primitive eigenvector mod 9. The free-product tree SL₂(Z)=C₄*_(C₂) C₆ now makes J_n free of rank b_n=1+[L:J_n]/12=1+2·3^(n−2). Consequently C_n has cohomology dimensions 1,1+b_n,b_n in degrees 0,1,2. The same tree gives K=k⊕k[−1]. The inclusion of constants K→C_n splits by normalized trace, and the complement has one copy of k^(b_n) in each degree 1,2. All numerical statements descend by faithful scalar extension.

The rooted mapping complex is the fiber of the two vertex maps to the arrow Hom. On Q_n,Q_n, the bulk-to-arrow map is an isomorphism, so RHom(Q_n,Q_n)=K. On Q_n,Q_m for m≠n it is fib(K→C_n), with dimension b_n in degrees 2,3. More intrinsically, multiplication through J gives an isomorphism from RHom(Q_n,J)⊗^L_K RHom(J,Q_m) to this entire off-diagonal. Here RHom(J,Q_m)=K and RHom(Q_n,J)=fib(K→C_n). For all n,m the cofiber of this multiplication is the bulk complex RHom_Γ(P_n,P_m), by projection of the defining rooted fiber to its bulk vertex. It is zero off-diagonal and C_n on the diagonal. The same factorization triangle is natural for all rooted inputs whose target root belongs to thick(k): it is the ordinary co-Yoneda map on the diagram with root k, extended by finite cones and summands. For unrestricted root modules the relative formulation uses the whole root category. It also identifies the full growing diagonal contribution explicitly.

Set Δ_n to be the complementary direct summand to C_n in C_(n+1) under pullback and normalized averaging on the nine lifts. Its cohomology has dimension 4·3^(n−2) in degrees 1 and 2. On matching spatial weight x, a Λ-invariant function on the lifts restricts to a functional on the corresponding augmentation-zero fiber; quotienting by the constants implements this restriction. Consequently both RHom_Γ(R_n,P_n) and RHom_Λ(Res R_n,k) are Δ_n, and β_n identifies them. At m≠n the bulk term vanishes, whereas the arrow term is still Δ_n. Thus

    RHom(O(R_n),Q_n)=0,
    RHom(O(R_n),Q_m)=Δ_n[−1] for m≠n.

These identities explain why equal-height framed tests miss the defect. The actual rooted counit still contains O(R_n) as a direct summand in its source.

## Finite criterion for a proposed repair

For a transfer required to induce the raw G followed by a source localization or projector, the required pointwise condition is that O(R_n) die for every n while Q_n survives, with the normalized counit above retained. The remaining requirement is the existence of the actual compact incoming and outgoing graphs for the localized functor. Simply deleting O(R_n) on source and applying both raw adjoints on target does not prove this. Indeed the other adjoint detects a nonzero split summand at FQ_n.

There is also a criterion involving exactly one fixed finite target for any candidate that is genuinely defined on the finite window. Let B be a finite-dimensional ordinary algebra or a proper dg algebra, write DB=Hom_k(B,k), and let T have left adjoint T^L with an identification TQ_n=Q_(n+1) on its proper marks. Then T^L Q_(n+1)→Q_n is an isomorphism if and only if the canonical map

    RHom_B(Q_n,DB) → RHom_B(Q_(n+1),T(DB))

is a quasi-isomorphism. This is the adjoint image of the counit. The cone is detected by RHom_B(−,DB)=D_k(−), which is faithful on complexes. For a smooth proper B this target belongs to the perfect window. This criterion neither prescribes T on modules away from its marks nor assumes an infinite list of sample targets detects all objects. A finite T satisfying it for the affine marks has not been constructed.
