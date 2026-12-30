# Lifting ARC modules over singular parameter rings

Date: 2026-12-06T00:19:10+09:00  
Agent: Codex, lead constructing agent  
Status: proved/agent. Independent audit and owner check deferred.

Let (D,n,k) → (S,m) be a flat local map of commutative Noetherian local rings, with S complete in its maximal-ideal topology. Set A=S/nS. Neither the base nor the closed fiber needs to be regular, equicharacteristic, or zero-dimensional.

**Theorem.** Suppose M is a finite A-module with Ext_A^i(M,M⊕A)=0 for every i>0. There is a finite S-module L, flat over D, with closed fiber M. For every D-algebra B, write L_B=L⊗_D B and S_B=S⊗_D B. Then

    Ext^i_{S_B}(L_B, L_B ⊕ S_B) = 0     (i>0).

In particular, ARC(S) implies ARC(A). If S satisfies Serre's condition S₂ and M is nonfree, there is a prime P of S of height at most one at which the local fiber of L over q=P∩D is nonfree and satisfies both ARC vanishings. Consequently every closed fiber of a flat local map with complete Noetherian normal total ring satisfies ARC.

## Exactness after changing coefficients

Put J=nS. Every finite S-module is complete and separated for J: a J-adic Cauchy sequence converges m-adically, and every submodule J^rN of a finite module N is m-adically closed by Krull intersection applied to N/J^rN.

Suppose C is a complex of finite S-modules that are flat over D, with differential of either homological or cohomological degree. If C⊗_D k is exact at index i, then C⊗_D V is exact there for every D-module V. First take V finite over D. In each term of C⊗V the successive quotients of the n-adic filtration form the complexes

    (C⊗_D k) ⊗_k (n^r V / n^(r+1) V).

This identification uses termwise flatness. A cycle can be written as a boundary modulo n by exactness at i on the closed fiber. The resulting error is a cycle in filtration one. Write its image in filtration one modulo filtration two as a boundary, and continue. The successive primitives lie in increasing filtration and sum in the complete term adjacent to index i. Separatedness gives the original cycle as their boundary. Every D-module is a filtered union of finite ones, and filtered colimits are exact, giving the assertion for all V.

## Lifting the differentials

Choose a free resolution F of M over A with finite ranks in each nonnegative homological degree. We lift all the differentials successively from S/J^r to S/J^(r+1), starting from F over S/J=A. Flatness gives the square-zero kernel in a single step as

    J^r/J^(r+1) ≅ A ⊗_k W_r,     W_r=n^r/n^(r+1).

Lift the matrices of the differential to arbitrary matrices d over the next quotient. Their square determines a degree −2 cycle with coefficients in W_r in the endomorphism complex of F: it is zero modulo J^r and d commutes with its square. The homology at degree −2 of this complex is Ext_A²(M,M). Indeed a bounded-below complex of projectives is homotopically projective, so the augmentation F→M induces a quasi-isomorphism on Hom(F,−). The vector space W_r is finite-dimensional, allowing it to be tensored past the products in the endomorphism complex. Thus there are degree −1 correction matrices h in the kernel such that dh+hd=−d². Their square vanishes, so d+h is a differential lifting the previous one. Completeness gives a complex P over S with P⊗_D k=F, termwise finite free over S.

The exactness argument applied in every positive homological degree shows that P resolves L=coker(P₁→P₀). Its terms are D-flat, and P⊗_D V is exact in positive degrees for all V. Hence L is D-flat, with closed fiber M. In particular P⊗_D B is a free S_B-resolution of L_B for every B.

## Passing the two Ext towers to fibers

For Y=L or S, the cochain complex Hom_S(P,Y) has finite S-module terms flat over D. Reduction to k is Hom_A(F,M) or Hom_A(F,A), respectively. The positive cohomology of both reductions vanishes. The exactness argument applies again, with V=B. Finite ranks identify the changed complex with Hom_{S_B}(P⊗_D B,Y_B). This proves the asserted vanishing, including over the total ring by taking B=D. Freeness over S would give freeness over A by reduction.

For the codimension-one assertion use Kimura, *Auslander–Reiten conjecture for normal rings*, arXiv:2304.03956v1, source lines 440–446, part (1). Over an S₂ ring an ARC module locally of finite projective dimension in codimension one is projective. Thus some L_P of height at most one is nonfree when M is nonfree. Flatness of L over D gives flatness of L_P over D_q by localization. If its local fiber over q were free, lift a basis to obtain a surjection from a finite free S_P-module. Tensor its kernel sequence with κ(q). Flatness keeps the kernel injection, and Nakayama then kills the kernel. This would make L_P free. The local fiber satisfies both vanishing conditions by the theorem for B=κ(q) and localization of Ext. Kimura's part (3) gives the stated conclusion for normal S. [Kimura](https://arxiv.org/abs/2304.03956v1)

In particular, if S is finite flat over a complete local S₂ ring D, then S is S₂: under the finite flat map prime heights agree by going down and incomparability, and depth does not drop under flat local maps. If all local factors of the fibers over base primes of height at most one satisfy ARC, the closed fiber satisfies ARC. If D is also regular in codimension one, those localizations of S themselves satisfy ARC, by regular-element ascent over each height-one DVR and by the hypothesis at height zero. Kimura's part (2) then proves ARC(S). This includes the earlier [regular-base criterion](2026-10-27-203541-codimension-one-fibers-and-cleaving-covers.md), which gives the source and hypotheses for regular-element ascent.

## Canonical implications

A flat deformation with complete ARC total ring excludes every candidate on its closed fiber, including for singular parameter rings. For S₂ total rings the nonfree locus of a lifted candidate has a point in codimension at most one, where the candidate is still nonfree in the corresponding fiber. Applying the argument to arbitrary A would require producing such a deformation with adequate control of its low-codimension fibers. A good generic fiber by itself does not supply that control.
