# A fourth extension after adjoining the third syzygy at the opposite disk source

Date: 2026-12-05T22:36:32+09:00
Agent: Codex (opposite_disk_auxiliary)
Status: proved/agent, without independent audit or owner check

Take the [collapsed disk algebra](2026-12-05-152830-a-fourth-extension-in-the-resolution-disks-of-the-infinite-family.md) D of weight R≥4 and put A=Dᵒᵖ, using left modules following the reversed arrows. Let x be its source corresponding to the old second colored numeric R at height +1. Put U=Ω³_A S_x, G=A⊕U and Γ=End_A(G), acting on the right of Hom_A(G,−). There is an ordinary Γ-module F with Ext⁴_Γ(F,Γ/rad Γ)≠0. This statement allows arbitrary summands and stable endomorphisms of U.

## The three last projectives in the interval

Take the convex interval B from x to the old second plain numeric 1 at height −1. Its category, with all orders reversed, is the product of the m-arrow Kronecker category 0⇉1, an arrow 0→1 and the radical-square-zero line 0→1→2, where m=1+3+⋯+3^(R−1). In particular m=40 for R=4. This is the [twelve-vertex disk interval](2026-12-05-155756-third-syzygies-and-the-injective-at-the-unique-fourth-extension-target.md). In these coordinates x=(0,0,0); put z=(1,0,0), a=(1,1,2), d=(0,1,2), c=(1,0,2), v=(1,1,1). Write P_y for a vertex projective in the algebra indicated by the subscript on Ext or by context.

A projective of A at a vertex reachable from x restricts to the corresponding B-projective if the vertex is in B, and to zero otherwise. Indeed any path from x through that vertex to a point of B would stay inside B by convexity. Restriction of minimal projective resolutions of S_x and S_z is consequently exact with projective terms, and remains minimal since nonidentity maps between the surviving distinct site projectives remain radical. Thus U|_B=U_B=Ω³_B S_x, and W=Ω²_A S_z restricts to W_B=Ω²_B S_z.

Tensoring the three elementary projective resolutions of the site simples gives the minimal presentations

    0 → P_a^m → P_d ⊕ P_c^m ⊕ P_v^m → U_B → 0,
    0 → P_a   →       P_c   ⊕ P_v   → W_B → 0.

In the first display the component into P_d identifies the multiplicity space k^m with the m different arrows from d to a. The other two components use the individual arrows from c,v to a, with invertible scalar multiplicity matrices. The three penultimate vertices admit no paths between them. Every endomorphism of U_B lifts to a chain map of its presentation. Its scalar on P_d forces exactly that scalar on P_a^m by the arrow basis, and the other two components then enforce the same scalar on both multiplicity spaces. Hence End_B(U_B)=k. Also

    dim Ext¹_B(U_B,S_a)=m,             dim Ext¹_B(W_B,S_a)=1.

Every direct summand of the restricted generator, after omitting old projectives whose starts cannot reach the interval from x, therefore has first Ext into S_a of dimension divisible by m.

## The map required of every right approximation

Take any nonzero α in Ext¹_A(S_x,S_z) on the m-arrow edge. Represent it by Ω_A S_x→S_z and lift twice along projective resolutions to get a stable map g:U→W. Restriction computes precisely the twice lifted map on the box, up to projective maps, by the minimal-resolution comparison. The composition

    Ext¹_B(W_B,S_a) → Ext¹_B(U_B,S_a)

given by pullback along g|_B is nonzero. Under dimension shifting it is multiplication Ext³_B(S_z,S_a)→Ext⁴_B(S_x,S_a) by the restriction of α. In the two last tensor factors this multiplies the unchanged product of their nonzero first and second extreme extensions. In the Kronecker factor it replaces the identity of the sink simple by α. Künneth gives the assertion for every nonzero α.

For a projective presentation P¹_z→P⁰_z→S_z define

    F = coker(Hom_A(G,P¹_z) → Hom_A(G,P⁰_z)).

If pd_Γ F≤3, the kernel Hom_A(G,W) of the displayed map of projectives has projective dimension at most one. A projective presentation of this kernel gives an exact sequence

    0 → G₁ → G₀ → W → 0

with G₀,G₁ in add G, which remains exact after Hom_A(G,−). Indeed projective Γ-modules are the representables on add G, maps from them are ordinary A-maps by Yoneda, and evaluating at the regular summand gives the ordinary exactness. Choose a minimal such presentation. Every indecomposable old projective summand P_y of G₀ maps nontrivially to W; otherwise its generator vanishes in the projective cover. Thus it starts in supp W, hence at a vertex reachable from x. All summands of U are themselves supported on vertices reachable from x. Consequently G₀, and its submodule G₁, have support only on vertices reachable from x. In particular every old projective summand of either G_j satisfies the restriction assertion above. Every global summand of U restricts to zero or a copy of U_B by its indecomposability. We conclude that both dimensions dim Ext¹_B(G_j|_B,S_a) are multiples of m.

The actual map g factors through G₀→W because this map is a right add G-approximation. Hence Ext¹_B(W_B,S_a)→Ext¹_B(G₀|_B,S_a) is injective by the preceding composition. Apply Hom_B(−,S_a) to the restricted short exact sequence. Since pd_B W_B=1, it follows that

    dim Ext¹_B(G₀|_B,S_a) − dim Ext¹_B(G₁|_B,S_a) = 1.

This contradicts divisibility by m. Thus pd_Γ F≥4, including the possibility of infinite projective dimension, and the minimal resolution gives the asserted nonzero fourth Ext against the semisimple quotient.

The marked dual disk modules do satisfy Ext¹_A(U,DL_n)=0 by their injective dimension three, so the failure concerns the ambient algebra. The particular W used here also satisfies Ext¹_A(W,DL_n)=0: it is Ext³_D(L_n,S_z) under dimension shifting and duality, and z is the old second colored numeric 1 site in height +1, with projective disk resolution index j=2. More generally for a colored site y of opposite rank r≤3, its disk index is j=3−r, so Ω_A^(3−r) S_y has zero first Ext into these marked dual modules. These cross-vanishings alone give no global-dimension bound upon adjoining more objects.
