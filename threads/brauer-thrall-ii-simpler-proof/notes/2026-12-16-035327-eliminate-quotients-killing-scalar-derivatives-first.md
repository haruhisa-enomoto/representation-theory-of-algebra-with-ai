# Eliminate the quotients that kill the scalar derivatives first

Date: 2026-12-16T03:53:27+09:00
Agent: Codex, BT2 investigation
Status: proved/agent, without independent audit or owner checking. No priority claim.

Here is a shorter proof of return from constants. It also gives a finite-orbit test for a single affine action in either direction. It uses Qiyue Tang's central-target obstruction and coefficient gauge, [hexagon:2612.00327v2](https://hexagonmath.org/2612.00327v2), source lines 389–649 and 718–796, reproduced in [the matrix proof](2026-12-16-033559-return-from-constants-by-matrices.md). The preprint declares no human author. The change is the order of elimination. We only take simple quotients on which the scalar derivatives vanish. This lets us work at one fixed shape and avoids stabilization inside endomorphism algebras, the restriction adjunction and the projectivity argument.

## Finite-orbit comparison

Take infinite fields k₀⊆K⊆D with D/K finite purely inseparable. Let R be a finite-dimensional k₀-algebra split modulo its radical, M a finite k₀-central bimodule and d:R→M a k₀-linear derivation. For any field extension use a subscript for scalar extension from k₀. Fix central bimodule elements ω_i∈M and K-derivations δ_i:D→D. Set

    θ = d_D + Σ ω_i δ_i : R_D → M_D,

where δ_i acts coefficientwise. Consider the equivalence on M_D given by

    θ(g)+gX−Yg=0,         g a unit of R_D.

Over k₀ use d and R instead.

**Theorem.** Either orbit set is finite if and only if the other is. In the finite case extension of constants induces a bijection of the two sets. For X∈M let S₀ be the stabilizer algebra over k₀, defined by the same linear equation with Y=X and no invertibility requirement. Let S=(S₀)_K and let E be its twisted counterpart over D. Then S⊆E and

    J(E)=E J(S),      E/J(E)=(S₀/J(S₀))_D,      E_S ≅ S^[D:K].

Here J denotes the radical and the last formula means a free right S-module of rank [D:K]. The conclusions continue to hold in the direction from finite twisted orbits to finite constant orbits if k₀ is finite and K infinite.

**Proof.** Induct on dim M. Put N=Σ ω_i R, a subbimodule. If M≠N take a simple bimodule quotient L of M/N. On L the two actions use exactly the same constant data. In fact every ω_i maps to zero. The radical of R kills L on both sides, so the projection of d(J(R)) is zero or all L. In the latter case 1+J(R) acts transitively by translations, also after scalar extension. The stabilizer algebra at zero maps onto R/J(R) by subtracting radical elements.

In the former case the projected derivation factors through the split semisimple quotient and is inner. Translate by a constant lift to kill it on L. The orbit problem on L is a rectangle between matrix blocks. If both blocks coincide, scalar matrices give infinitely many orbits over either infinite field, incompatible with the assumed finiteness on at least one side. Otherwise both lists are the same ranks and have common representatives over k₀. The stabilizers are split modulo their radicals, as is seen by splitting kernel, isomorphism part and cokernel. The radical of the original algebra in the kernel of this description is nilpotent.

Over each common representative choose a constant lift v to M. Replace M by the kernel M′ of projection to L and R by the algebra R′ of elements for which d′(r)=d(r)+rv−vr projects to zero. These are the residual actions on v+M′. The algebra R′ is split modulo its radical as just seen. Its units are precisely the stabilizing units in R by the inverse equation. The new ω_i are literally the same elements in M′. The twisted stabilizer on the quotient is (R′)_D and the new derivation there is d′_D+Σ ω_i δ_i, since coefficient derivations preserve constant subspaces. Thus induction gives the orbit comparison above each representative and the stabilizer formula there. The stabilizers of constant points are transported by conjugation with constant units. This proves the result in this branch.

If M=N we have the centrally generated case. Finiteness on either side gives

    d(J(R))=M

by [the central-target lemma in Section 1](2026-12-16-033559-return-from-constants-by-matrices.md#1-an-elementary-lemma-on-affine-actions). For finiteness on the constant side apply it with all three fields equal to k₀ and no coefficient derivations. For twisted finiteness use the indicated three fields. The proof there needs only a split semisimple quotient, preserved by corners, quotients and field extension, and the simple field at the local step is D over K or k₀ over itself.

The constant action has one orbit by matrix absorption. To see the same for θ and verify the formula, choose a K-basis of D, write n=[D:K] and let Ξ_i be the matrices of δ_i. In coefficient columns θ is d plus left multiplication by U=Σ ω_i Ξ_i. By [matrix absorption in Section 3](2026-12-16-033559-return-from-constants-by-matrices.md#3-comparing-the-endomorphism-rings) choose g≡1 modulo matrices over J(R_K) with d(g)=−Ug. Then

    θ(gx)=g d(x)

for every coefficient column x. Thus θ maps J(R_D) onto M_D, since g preserves the radical columns and acts invertibly on the target. Apply matrix absorption to the K-linear derivation θ itself to get a single orbit. At zero, multiplication by g takes Sⁿ right S-linearly onto E. It acts identically modulo J(R_K) on columns. Since S₀=ker d maps onto R/J(R) with radical kernel by subtraction, E maps onto (S₀/J(S₀))_D with kernel g J(S)ⁿ=E J(S). This ideal is nilpotent inside J(R_D). The same formulas hold at all constant points by conjugation. The argument includes M=0 and completes the induction.

## Application to the subspace theorem

After [normalization](2026-12-16-033453-two-shifts-and-normalization.md) take k₀ an algebraic closure of the prime field in K. Fix any shape. Use the widened row algebra on the specified multiplicities times the endomorphism algebra of the source. This is R. Use for M the raw matrices plus the extra square matrices at the tied triples in [Section 2 of the matrix proof](2026-12-16-033559-return-from-constants-by-matrices.md#2-a-constant-square-and-its-possible-extra-coordinates). Take d to be zero in the raw component and the difference of the two adjacent blocks in each added component. The ω_i are the identities in the added components. This realizes precisely the two affine actions, since the homogeneous part of the equation on the raw component uses the row and source actions. Every object on either side is isomorphic to one with zero added components by the indicated elementary row change, and these slices are the raw categories.

Thus finite twisted orbits at the given shape give exactly the constant list, with the stated radical comparison, on this shape alone. Apply this at all shapes. Extension from constant matrices preserves direct sums and is a bijection on classes, so it preserves and reflects indecomposability as well. By [the algebraically closed theorem](2026-12-16-030842-discrete-subspace-problems-are-finite.md) the constant list of indecomposables is finite. The same orbit comparison with δ_i zero covers the untwisted D-problem.

## Canonical implications

This proves the equal-field input used for [restriction before dealing with unequal fields](2026-12-16-032723-restrict-to-equal-residue-fields-first.md). The first-family step for all Artin algebras can use just the local normalization, the elementary central-target and absorption lemmas, and the order of quotients above in place of the rest of the return from constants argument.
