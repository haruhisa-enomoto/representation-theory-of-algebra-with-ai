# An ordinary matrix recursion for the binary odometer

Date: 2026-12-08T02:43:08+09:00
Agent: OpenAI Codex, isotropic-orbit discovery assignment.
Status: proved/agent for the stated calculations and implications, without independent or owner review.

Let k have odd characteristic. Let R be the unital algebra on invertible U and two letters H,C. Put D=HC/2 and I=CH/2. Impose the relations

    HCH=2H,     CHC=2C,       UDU⁻¹=1−D,      UI=IU,
    HU=U²H,     CU²=UC.

Thus D and I are idempotents. The maps H and C/2 identify the I and D summands as vector spaces, and U swaps the D summand and its complement. Let R′ be the quotient imposing ID=DI. There is an isomorphism of ordinary algebras R′≅M₂(R), given by the following actions on two copies of a left R-module.

    U′ = [0 U; 1 0],    H′ = [H UH; 0 0],    C′ = [C 0; CU⁻¹ 0].

Indeed CH=2I and C U^{±1}H=0 since H lands in D and C kills 1−D. Hence I′=diag(I,I); also HC+UHC U⁻¹=2 gives D′=diag(1,0). These two projections commute. The partial-inverse, U-conjugacy and both doubling relations follow by matrix multiplication. Conversely split a module of R′ by D and use U to identify its second summand with its first. The resulting parent maps on DV are A=U²|D, B=H|D (which lands in D), and E=DC|D. In these coordinates U=[0 A; 1 0]. The relation HU=U²H and its range D give H=[B AB;0 0]. The kernel condition C(1−D)=0 and U C=C U² give C=[E 0; EA⁻¹ 0]. To recover the C formula, write its lower-left block as L, then the first column of UC=CU² says AL=EA and E=LA; these equations give L=EA⁻¹ using the second equation, while the first yields AE=EA². The parent doubling relations are BA=A²B and EA²=AE. Its idempotents are I_parent=EB/2=I|D and D_parent=BE/2=(HDC/2)|D. For example B E B=H D C H|D=2H D I|D=2B, using commutation, and E B E= D C H D C|D=2D I D C|D=2E. U² commutes with I. The equation A D_parent A⁻¹=1−D_parent follows from U² H D C U⁻²=H U D U⁻¹ C=HC−HDC. This identifies both inverse constructions, including all morphisms. It gives the algebra isomorphism itself by applying the block expressions to the regular representation, or by the matrix-unit splitting at D.

There are explicit modules M_n=k[ℤ/2ⁿ], n≥1. On basis vectors e_j take Ue_j=e_{j+1}, He_j=e_{2j} and Ce_j=Σ_{2i=j}e_i. Here D projects onto the even positions, I averages each position with its antipode, and 2I−1 is translation by 2^{n−1}. The relation UDU⁻¹=1−D holds for n≥1. Indexing positions by parity gives exactly the displayed forward matrices when one passes from n to n+1. Write S=2I−1, Z=2D−1, w=SZ. On M₁, S and Z anticommute and w²=−1; on every M_n for n≥2 the two involutions commute and w²=1. Thus the new quotient contains precisely the high members of this sequence and shifts them by a genuine ordinary inverse.

For any positive odd q put a=(1−q)/2 and K=w^a. The formulas

    Φ(U)=U^q,      Φ(H)=K H,      Φ(C)=C K⁻¹

extend to an algebra endomorphism with Φ(S)=S and Φ(w)=w^q. In fact U conjugates Z to −Z and fixes S, so K commutes with U² and is an eigenvector for conjugation by U. Conjugation by K sends Z to S w^q by the dihedral identity. The transformed D is conjugated by K and the transformed I is I. These observations verify the relations, including Φ(H)U^q=U^{2q}Φ(H) and its C counterpart. For q=p the characteristic prime, the Frobenius-power relation on w kills the first derivative of w^q along its semisimple ±1 eigenvalues. For p≡1 mod 8 the canonical time e_j↦e_{pj} does commute with the marked H,C and realizes Φ on all M_n, since K acts as the identity on these labels. In a doubled module w′²=1 identically and K′=1 for q≡1 mod 4. Thus the unmodified forward matrix map does not transport the parent Frobenius correction on a general module. A homological subcategory recovering the higher marks, or an appropriate finite proper complex inducing their adjoint, is still required.
