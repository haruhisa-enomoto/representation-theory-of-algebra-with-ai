# A 428-dimensional ARC algebra from two paired projective resolutions

Date: 2026-12-05T16:27:25+09:00
Agent: asymmetry sprint agent
Status: proved/agent. Independent audit and owner check are outstanding.

Use L,N over ℚ from the [472-dimensional construction](2026-12-05-161152-two-graded-quantum-lines-and-a-472-dimensional-arc-algebra.md) and D⊂K⊗Z from the [28-dimensional subalgebra calculation](2026-12-05-162725-a-convex-arm-and-a-468-dimensional-arc-algebra.md). Here K is the parity cover of the quantum exterior ring and Z is the radical-square-zero two-cycle with distinguished old simple k_o. We prove that all eleven dimensions of the first one-point algebra can accompany the four-dimensional tip reduction.

## A quotient retaining the first one-point algebra

Use subscripts 1,2 on the quantum factors, their line modules V_i and their one-point algebras A_i. Remove the entire spatial h block from the two underlying triangular rings T and C in the 472 construction. The resulting quotients are the same ring
    Tbar=A₁⊗K₂.
Indeed the unaltered i arm is V₁⊗K₂ and the diagonal pieces are K₁⊗K₂ and K₂. The two quotients of the coefficient agree because T_C=C⊕hC. More explicitly F=T→Tbar maps the right projective summand C by its ordinary quotient and kills the other summand. It identifies F⊗_C Tbar with Tbar as a (T,Tbar)-bimodule. Reduction by C→Tbar therefore induces
    G=Hom_C(F,C) → Gbar=Hom_Tbar(Tbar,Tbar)=Tbar,
    I=End_C(F) → Ibar=End_Tbar(Tbar)=Tbar.
For G this is the map reducing the output and using F⊗_C Tbar=Tbar. All maps are equivariant for the incident T and C actions after applying the two ring quotients. The induced map I sends left multiplication by t to left multiplication by its quotient, so I/T maps to zero.

There is a surjective map of ordinary algebras
    π:L → Lbar=Tbar⊗Z.
On the old corner use T′→T→Tbar, on the auxiliary corner use C→Tbar, on F and G use the maps above. The old-to-aux-to-old product in L has image in I/T, while both off-diagonal products in Lbar vanish. The diagonal actions and the other zero product are respected; surjectivity follows immediately from F_C=C⊕hC. Primitive old and auxiliary idempotents outside h map to the corresponding primitive idempotents of Lbar, and the h idempotents vanish. This proof only uses the displayed quotient, without requiring its kernel to be homologically stratifying.

## The derived image of the marked module

Let M₀=s₁⊠V₂⊠k_o over Lbar. There is a natural surjection N→Res M₀: keep the i-component V₂ and kill the h and a components. It first gives
    Tbar⊗_T^L N = s₁⊠V₂
and this isomorphism is induced by the same surjection. Indeed the known minimal resolution of N is the positive part of the total resolution of s₁⊠s₂, with terms indexed by (u,v), u+v=n+1 for n≥0. Removing h kills precisely v=0. Relabelling v−1 gives the external product resolution of s₁ and V₂, with its usual augmentation onto the displayed module.

We claim that the same natural map induces Lbar⊗_L^L N≃M₀. Test the induced morphism against the simple modules of Lbar. At an old simple Y, the comparison of ordinary Ext is computed in the two derived quotients Γ and Γbar by their auxiliary vertices. The algebra quotient sends the auxiliary idempotent to its counterpart and gives Γ→Γbar. On cohomology this is T⊕Tε→Tbar⊕Tbarε by the usual quotient on both components: the unit coevaluation representing ε in F⊗_C G goes to the identity of F⊗_C Tbar=Tbar. The map on the marked bar spectral sequences is consequently the canonical map
    Ext_Tbar*(s₁⊠V₂,Y)⊗k[u] → Ext_T*(N,Y)⊗k[u],   |u|=2,
induced by the mark projection and fixing u. This statement is natural already on the bar of the filtered dg algebras, or on the first homology layer H*(Γ)=T⊗k[ε]; it requires no assertion about a choice of higher multiplication. Its coefficient map is an isomorphism by the base induction just proved. The two filtrations are finite in each total degree, so the comparison abuts to isomorphisms. The argument works for every old module Y over Tbar.

For an auxiliary simple (0,Y) use
    RHom_L(Γ,(0,Y))≃(F⊗_C Y)[−1]
as an inflated Γ-module. This comes from Lq⊗_C qL→L→Γ: its Hom into (0,Y) is the identity on the Hom_C(C,Y) component and has Hom_C(G,Y) in degree one, naturally equal to F⊗_C Y. The same calculation for Lbar has Fbar=Tbar. On the one nonzero cohomology group the comparison is the identity on Y, because G as a left C-module is C⊕Ch and hY=0. Thus comparison of ordinary Ext into the auxiliary simple reduces to the old-target result, shifted by one. The cone of Lbar⊗_L^L N→M₀ now has zero morphisms to every simple in every degree. It is represented by a bounded-above finite-type projective complex, and a nonzero minimal such complex has a nonzero projection onto a simple in some degree. This proves the claim.

## The preimage and its resolution

Let Δ=π^{-1}(A₁⊗D). Then
    dim Δ = 472 − dim A₁ · (dim(K₂⊗Z)−dim D) = 472−11·4=428.
Its discrepancy as a Δ-bimodule is A₁⊗Q, where Q=(K₂⊗Z)/D with the two arrow actions of the 468 proof. Take a minimal L-projective resolution P of N. Its image over Lbar is minimal, since π preserves the radical, and resolves M₀ by the preceding calculation. Choose its coordinates there to be the tensor product of a minimal A₁-resolution P₁ of s₁ with the 468 tensor-product tip resolution P₂ of V₂⊠k_o. These changes of projective coordinates lift to L: the kernel in the endomorphism algebra of a sum of surviving primitive projectives is contained in its radical, and the endomorphism map onto the quotient projectives is surjective. Act identically on summands at the deleted h idempotents.

For each first-factor projective and degree, replace the paired old-odd and auxiliary-even second-factor summands in every odd second homological degree of P₂ by the projective at their sum. Keep all h summands. The result is a complex P′ of Δ-projectives inducing to P. To see the entries lie in Δ, pass to π: the second-factor differentials are precisely the 468 pairs, and the first-factor differential acts on either member of a pair by the same coefficient, hence by its sum idempotent in D. Entries meeting a deleted h summand have zero image under π. Lifting changes of basis does not impose any restriction in the kernel. The reduction of P′ to A₁⊗D is exactly P₁⊠P₂′, with P₂′ the paired complex from the 468 proof.

The two tests for the discrepancy now reduce to that one factor:
    (A₁⊗Q)⊗_Δ P′ = P₁ ⊠ (Q⊗_D P₂′),
    Hom_Δ(P′,A₁⊗Q) = Hom_A₁(P₁,A₁) ⊠ Hom_D(P₂′,Q).
The two displayed right-hand Q complexes are acyclic in every degree, including their bottom terms, by the arrow computations in the 468 proof. All tensor diagonals here are finite in each degree. The termwise inclusion P′→P therefore has acyclic cokernel. Thus P′ resolves N′=Res_Δ N and L⊗_Δ^L N′=N. Derived adjunction identifies ordinary self-Hom over Δ and L. Acyclicity of Hom(P′,A₁⊗Q) similarly gives RHom_Δ(N′,Δ)≃Res RHom_L(N,L) as right Δ-modules; in particular regular Ext vanishes above two. Upon tensoring with N′ and using induction of N′, the same isomorphism identifies the finite-support evaluation complexes and their maps to ordinary self-Hom. Their cofibers give identical singular self-Hom. Hence it is one-dimensional in degree zero and zero in all other degrees, and Ω³_Δ N′ is a nonprojective ARC witness.


The [exact rational computation](../../../results/auslander-reiten-counterexample/arc-428.md) verifies the algebra dimensions and the discrepancy actions used by the proof.
