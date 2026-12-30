# Removing the auxiliary arrow and descending both regular finiteness tests

Date: 2026-11-18T12:30:50+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

Remove the old ideal arrow from h_j to g_j in each block of the [connected Lie construction](2026-11-18-122937-unbounded-left-projective-dimensions-and-a-uniform-finite-right-bound-for-lie-modules.md). This kills every added left source-simple orbit, keeps infinite left injective dimension at all 2r vertices h_j,g_j, and gives right dimensions eight and nine there. The five old right infinities now come from the original coefficient. The general construction admits exact finiteness tests on both sides for every attachment map.

## Arbitrary maps on an arbitrary base

Let Γ be a finite-dimensional algebra of finite global dimension over a field, K a finite Γ-bimodule and A=Γ⋉K. Choose finite left Γ-modules L_j,E_j and maps b_j:L_j→E_j for j=1,…,r. Use the old base Γ×∏_j(k_{h_j}×k_{g_j}), with old ideal K and a copy of E_j in column h_j and row Γ. For each j use [cyclically paired sources](2026-11-18-121613-three-cyclically-paired-sources-and-the-return-through-a-middle-attachment.md) with attachments L_j,k_{h_j},k_{g_j}. The product in position zero is b_j and the other two products are zero. Write R=B⋉X for the resulting algebra, i for an inflated old input, and D for field duality. Regard L_j,E_j as A-modules through A→Γ. Then

    id(R_R)<∞  iff  id(A_A)<∞ and all left A-modules L_j,E_j have finite pd,
    id(_R R)<∞ iff  id(_A A)<∞ and all right A-modules D L_j,D E_j have finite pd.

In particular any counterexample in this construction requires that A itself have exactly one finite regular dimension. Indeed if A is Gorenstein on both sides, its finite modules of finite projective and finite injective dimension coincide. This follows by resolving projectives by injectives and injectives by projectives using the two regular bounds. Field duality consequently makes the two module conditions equivalent.

## The right regular module

Write F=X⊗_B^L−, Q=K⊗_Γ^L−, and S_{ij} for the new left simple in position i of block j. The old Γ-projectives remain projective in B. Directly on their resolutions,

    F(iY)=iQY ⊕ ⊕_j S_{2j}⊗(D L_j⊗_Γ^L Y),            FS_{2j}=0.

The last identity follows by tensoring i k_{g_j}→Bf_{2j}, since both give S_{1j} and the map is scalar evaluation. Therefore iY has finite F orbit exactly when QⁿY eventually vanishes. By the [square-zero dimension formula](2026-10-07-094556-square-zero-dual-regular-test.md), this is finite projective dimension over A for an inflated module.

The tensor F(i k_{h_j}) has Γ component E_j, field component k at f_{0j} and structural map b_j. Its projection onto S_{0j} is the source-one evaluation, so FS_{1j}=i E_j[1]. The triangle defining FS_{0j} has first term F(iL_j), and evaluation target S_{2j}. The old summand iQ L_j maps to zero, since it lies in a different triangular base factor. All remaining terms are built from the S_{2t}, whose first tensors vanish. Thus S_{0j} has finite orbit precisely when QⁿL_j eventually vanishes.

For the right regular cone C_e=cone(F D(eX)→D(eB)), one has C_{h_j}=Bf_{1j} and C_{g_j}=Bf_{2j}, since the two old ideal rows vanish. Their first tensors are S_{0j} and S_{1j} respectively. These cones therefore impose exactly the two stated module conditions. The source projectives are injective by their cyclic pairings.

For an original primitive a, put Z_a=D(e_aK) and I_a=D(e_aΓ). The Γ subcomplex of C_a is

    T_a=cone(QZ_a ⊕ ⊕_j E_j⊗ₖD(e_aE_j) → I_a).

The maps are the old evaluation and the Γ-actions on E_j. This follows by tensoring the old input iZ_a⊕⊕_j i k_{h_j}⊗D(e_aE_j). The quotient by the Γ subcomplex only uses the S_{0j} and S_{2j}. At f_{0j} its comparison is D(e_a b_j), and at f_{2j} the domain comes from F(iZ_a). Under the two module conditions this quotient is eventually killed by F. Further, Qⁿ T_a agrees for large n with Qⁿ cone(QZ_a→I_a), by the triangle adjoining the E_j terms. Thus the remaining right regular tests agree with those for A. This proves the first equivalence in both directions.

## The left regular module

Use the opposite presentation with Γ'=Γᵒᵖ, Q'=Kᵒᵖ⊗_{Γ'}^L−, reverse cycle and attachments k_{h_j},k_{g_j},D L_j. The opposite old ideal has the additional h_j row with right coefficient E_j, and its only possible nonzero new product sends the right coefficient L_j into E_j by the original b_j. Denote the tensor by F' and the new simples by S'_{ij}.

Now F'(i k_{h_j})=S'_{1j}, F'(i k_{g_j})=S'_{2j}, and the two scalar evaluations give F'S'_{0j}=F'S'_{1j}=0. Every complex in the base factor h_j,f_{0j} has finite tensor orbit, since it is built from i k_{h_j} and S'_{0j}. For an old Γ' input iY, the old iQ'Y is a direct summand of F'(iY). Its complement is supported in those h_j,f_{0j} factors, with comparison induced by b_j. It follows that iY has finite orbit exactly when Q'ⁿY vanishes eventually.

The opposite cone at g_j is B'f_{1j} with first tensor S'_{2j}. The evaluation defining F'S'_{2j} has input F'(iD L_j), target S'_{0j} and hence retains the direct Γ' summand i(Q'D L_j)[1]. All its other terms have finite orbit. At h_j the cone has input F'(iD E_j) and target B'f_{0j}. Again it retains i(Q'D E_j)[1] with finite-orbit complement. These two tests impose exactly the module conditions on D L_j,D E_j.

For each original primitive, the old input is just iD(e_aKᵒᵖ). The Γ' component of its regular cone is the original regular cone for Aᵒᵖ. The quotient uses the h_j,f_{0j} factors and the new S'_{2j} from the target duals at f_{2j}. All have finite orbit under the conditions just obtained. The entire cone thus terminates exactly when the original one does. This proves the other equivalence.

## The five-vertex specialization

Take K=J⊕(L⁺⊗D L⁺) and L_j=E_j=L with b_j the identity, as in the [Lie construction](2026-11-18-122937-unbounded-left-projective-dimensions-and-a-uniform-finite-right-bound-for-lie-modules.md). The new algebra has dimension 592+60r. The lowering modules still have left pd 6+2m. The right Lie inputs still have pd four or infinity under exactly the earlier central-operator test, since none of their Γ or auxiliary coefficients changes on the old inputs.

Here QL=0, and the largest shift in the field complex D L⊗_Γ^L L is four. Thus all added left source simples have finite projective dimensions. The exact values in positions zero, one and two are seven, eight and one. For S₀ the first tensor consists of S₂ shifts, largest shift five, and its next tensor vanishes. For S₁ its first tensor is iL[1] and its second tensor has S₂ shifts up to five. The positive shifts at the maximum in both cases come from Ext⁴(L,L)=k. Since pd_B iL=4 and pd_B S₂=1, the asserted source dimensions follow. The cones at h and g are Bf₁ and Bf₂ with first tensors S₀ and S₁, yielding right regular dimensions eight and nine respectively. At each h and g the opposite cones reach the old raising orbit from D L, so all corresponding left dimensions are infinite.

Every original right primitive is still infinite after removing the auxiliary arrows. In the core A the old evaluation domain contains the summand from the new coefficient L⁺⊗D L⁺ tensored with its dual at that primitive. The nonzero Ext¹_Γ(L⁺,L⁺) produces a shifted copy of L⁺ with multiplicity dim e_aL⁺>0. Its map to I_a is zero in negative Ext degree. Its shift survives in the cone and every ordinary J power raises L⁺. Thus the individual old cores persist, by the [central self-extension calculation](2026-11-18-111036-a-central-character-separates-the-two-unbounded-resolution-families.md) and the right-side comparison above. Exactly those five right primitive projectives are infinite. Removing all auxiliary returns has isolated an obstruction inside the corrected five-vertex coefficient itself.
