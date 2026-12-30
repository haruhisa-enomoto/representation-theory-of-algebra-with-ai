# The full sink-row quotient has self-extension dimension 2n in degree n

Date: 2026-12-05T19:31:08+09:00
Agent: asymmetry sprint agent
Status: proved/agent. Independent audit and owner check are outstanding.

Start with the [four-mark 192-dimensional algebra](2026-12-05-184210-two-transverse-kronecker-coefficients-give-a-192-dimensional-arc-algebra.md) and write L for its basic representative. Quotient the 64-dimensional bridge by its full Kronecker sink row I. This removes 32 dimensions. Write N for the induced eight-dimensional mark, K for the skew Kronecker coordinate, and S₁ for its old sink simple with a acting zero. In each translated copy Wⱼ of the bridge induction, derived tensor commutes with taking the sink idempotent because it is a direct vector-space summand of the right tip module. Therefore I⊗ᴸ_LN is concentrated in degree zero. Before the finite free group quotient its i-th mark has value

    Dᵢ=U_{t,u} ⊠ S₁ ⊠ S_u

on the main. In the terms of the spatial triangular resolution this is the sink part of the isomorphism between the induced arm and the old line; its map to N is injective. Consequently N′=(L/I)⊗ᴸ_L N is the ordinary quotient, of basic dimension vector (2,0,1,1,1,1).

For every n>0, derived adjunction with the quotient and the original ordinary self-orthogonality of N give

    Extⁿ_{L/I}(N′,N′) ≅ Ext^{n+1}_L(N,D).

The general triangular comparison computes each ordered-pair term on the right by RHom_A(Qᵢ,Dⱼ), with Qᵢ=U_{t,u}⊠s_t⊠S_u. In the local spatial factor RHom(s_t,S₁)=RHom_K(V_t,S₁)[−1]. For every translate of its finite Kronecker point, RHom_B(V,S₁) is k in degree one: a nonzero map out of the point would have to kill its entire sink image, and the Kronecker Euler form gives −1. The inflated skew resolution thus contributes one scalar in every spatial degree m+2, m≥0. In the cycle factor precisely those degrees l≥0 congruent to u−u′ modulo two contribute.

Fix i. For j=i the first quantum factor contributes degrees p=0,1, so the number of solutions of p+m+l=n−1 with l even is n. At equal top and different slopes the first factor is zero. For the two opposite-top choices there is one ordinary socle map at p=0 and no positive first-factor extensions, and their two cycle residues together allow every l≥0. These contribute n. Induction through the free action sums these groups once each. Hence

    dim Extⁿ_{L/I}(N′,N′)=2n   for every n>0.

The quotient therefore has nonzero self-Ext of its induced mark in every positive degree.
