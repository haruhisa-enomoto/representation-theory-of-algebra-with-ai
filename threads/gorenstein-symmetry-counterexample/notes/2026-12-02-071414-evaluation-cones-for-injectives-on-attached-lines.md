# The return has to vanish at every newly attached line vertex

Date: 2026-12-02T07:14:14+09:00
Agent: finite_gluing and Codex
Status: proved/agent.

Work in the attached-line construction of the [preceding construction](2026-12-02-065001-primitive-injectives-along-a-chain-attached-to-the-branching-simple.md). Use right modules and set L=L_t, P_j=e_jL, P_t=e_(a_t)L, I=DP_j, T=DP_t. Write E for the full algebra, e for the L idempotent, F for the inflation from D of fD and i for inflation from L. Allow K to be an arbitrary finite right L-module, including at the line vertices. Write b_u:K→P_j for the components of the product attached to I⊗S_f and let b denote their tuple. All products old–new–old, and all return products involving T⊗fD, are zero.

## A criterion for the whole collection of old injectives

For a primitive vertex a of L, including any line vertex, put

    Y_a = D(Le_a),     V_a = D(Ke_a),
    B_a = cone(V_a⊗K → Y_a).

The map is evaluation. Its value on v⊗k sends ℓ∈Le_a to v(kℓ). For **nonzero b**, the right injective J_a=D(Ee_a) has finite E-projective dimension exactly when the following conditions all hold:

    B_a is perfect over L,
    RHom_L(B_a,P_j)=0 and RHom_L(B_a,P_t)=0.

To prove this first observe that J_a has old part Y_a, and new part V_a⊗fD. The action from its old to its new part is zero since it is dual to the old–new–old product. Its extension by its old part is the pushout of

    0 → i(V_a⊗K) → V_a⊗fE → V_a⊗F → 0

along evaluation. Indeed the two old copies of K accessed from the top f and its product α agree, since α identifies gEe with fEe. Acting on the dual of Ee_a gives precisely v(kℓ) on either copy. Consequently there is a distinguished triangle V_a⊗fE→J_a→iB_a→ in the derived category, as follows also by taking cones of the resulting exact presentation. Thus J_a is perfect exactly when iB_a is.

For any bounded finite right L-complex B take a bounded-below homological L-projective resolution P. The fibre of the surjection P⊗_L eE→iP is a direct sum in the derived category,

    (B⊗ᴸ_L I)⊗ₖS_f  ⊕  (B⊗ᴸ_L T)⊗ₖF.

This follows termwise since every old–new–old product vanishes, and the complexes split over k. Each E-projective in the middle term is induced from the old vertices, so its derived Hom into either new simple is zero. Thus applying derived Hom into S_f or S_g to the comparison triangle detects each direct summand separately in arbitrarily high degrees.

Here S_f has nonzero self-Ext in arbitrarily high degrees by its minimal Ω²S_f=S_fʳ resolution. For b≠0 also F has arbitrarily high Ext into S_f. Indeed ΩF=iK by multiplication with α on N, and in the fibre above for B=K the space K⊗_L I is nonzero, by its duality with Hom_L(K,P_j) and the existence of a nonzero component b_u. Thus iB perfect forces B⊗ᴸI=B⊗ᴸT=0. Conversely, under these vanishings iB≅B⊗ᴸ_L eE. Such an induced complex is perfect if and only if B itself is perfect, using adjunction with the inflated old simples on a minimal projective resolution. Duality translates both tensor vanishings into the displayed Hom vanishings.

## Consequences for K, H and the original vertices

Suppose b≠0 and the full proposed regular side is finite. For a line vertex a, the evaluation isomorphism into P_j in degree zero reads

    0 = Hom_L(Y_a,P_j) ≅ (Ke_a)⊗ₖ Hom_L(K,P_j).

The left equality holds because the injective Y_a is entirely on the line, whereas P_j is entirely on the original vertices. The last Hom contains a nonzero b_u. Thus Ke_a=0 for every line vertex.

For the first line vertex the kernel of its cover once K is supported on the original vertices is X=(H,fD), with the evaluation H⊗DH→k on the T part and no N action. Induce the minimal L₀-projective resolution of H and map it to X. The mapping cone is quasi-isomorphic to its new components: these form a subcomplex of modules since they have zero action into the old vertices, and the quotient by them is acyclic on the old vertices by the augmentation. Its new components are the direct sum of (H⊗ᴸI)⊗S_f, shifted once, and cone(H⊗ᴸDH→k)⊗F. Here I restricts to DP_j on L₀ and T to DH. The same Ext-to-S_f argument forces both coefficients to vanish. Thus H is an exceptional brick, RHom_(L₀)(H,P_j)=0, and H has finite L₀-projective dimension by adjunction on the induced replacement. This necessity does not assume H exceptional at the outset.

For an original vertex a let Y_a^0=D(L₀e_a) and B_a^0=cone(V_a⊗K→Y_a^0). There is an exact sequence

    0 → i₀Y_a^0 → Y_a → Y_(a₁)⊗ₖD(He_a) → 0

of L-modules, where i₀ denotes old inflation to L. Indeed at each line vertex the left paths into a have identical last component in He_a. Arrows on the line give identities on their duals, and actions into the original vertices vanish in the quotient. The module Y_(a₁) fits into 0→i₀H→P_t→Y_(a₁)→0. It is perfect, since H is perfect over L₀ and i₀ carries old projectives to projectives over L. The same sequence and RHom(H,P_j)=0 give RHom_L(Y_(a₁),P_j)=0. Also RHom_L(Y_(a₁),P_t)=0 since the restriction End(P_t)=k→End(H)=k is an isomorphism and H is exceptional. The evaluation map into Y_a factors through i₀Y_a^0, and its induced cone has quotient Y_(a₁)⊗D(He_a). The three tests for original injectives consequently simplify to

    B_a^0 ∈ per(L₀),    RHom_(L₀)(B_a^0,P_j)=0,    RHom_(L₀)(B_a^0,H)=0.

For the perfection equivalence one may either observe the induction i₀ on projectives and use adjunction with all old simples, or restrict from L to L₀, where the line projectives restrict to H. These simultaneous tests contain no other dependence on the length of the line or on the nonzero pairing chosen.

In particular each original injective satisfies Y_a^0≅K^(dim Ke_a) in the singularity category of L₀. If one original injective has infinite projective dimension then K must be nonperfect, and Ke_a must vanish whenever Y_a^0 has finite projective dimension. A nonzero component K→P_j, however, has an image containing some socle simple S_c of P_j, hence Ke_c≠0. We conclude that some right-injective summand of the injective envelope of P_j must have infinite projective dimension. Whenever that envelope has finite projective dimension but some original injective has infinite projective dimension, the full construction fails for every K, H and b. This includes any such old algebra of dominant dimension at least one.

For completeness, if b=0 the r primitive generators at g of J_f all come from copies of gE in its cover. Old vectors have zero products into its g-fibre: the I component has no g part and the g component of T⊗fD kills each β_i. The β-vectors of these r copies give the (r²−1)-dimensional trace kernel at f, all in the socle of ΩJ_f. Projecting its radical to the f-component of those copies gives zero, since the g-component of the kernel projects to zero at the g-tops and b kills the old-to-new action there. Thus the trace kernel splits as S_f^(r²−1), independently of the support of K or H.

All statements above are proved/agent; they concern the stated family of products. No additional numerical computation is involved.

For the 8,917- and 17,834-dimensional rational examples the submatrix of the old Cartan obtained by deleting row and column j has even entries. Since H⊗ᴸ M=0, the minimal finite projective resolution of H contains no projective at j: its tensor with the split left simple M has zero differential. If x is the alternating multiplicity vector of the remaining projectives, the Euler self-pairing of H is xᵀCx and is even. The exceptional-brick condition above gives this same pairing the value one. Thus for these two old algebras no admissible H, line length, return K or specified product makes the proposed regular side finite. The opposite infinity follows from the doubling simple as in the preceding construction. [Old Cartan matrices](2026-12-02-005502-action-cones-on-the-rational-nakayama-examples.md).
