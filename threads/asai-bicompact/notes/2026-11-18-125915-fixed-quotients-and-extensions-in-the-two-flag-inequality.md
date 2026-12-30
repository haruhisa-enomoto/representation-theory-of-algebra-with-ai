# Fixed quotients and extensions in the two-flag inequality

Date: 2026-11-18T12:59:15+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

Let M=(M_s,X,m), N=(N_s,Z,n) be orthogonal finite tests on a one-point extension of R by E. Write U=M_s*, D_Y=Hom_R(E,Y) and Z₀=Hom_R(E,Z)/n♯(N_s), with u=dim U>0, z=dim Z₀>0. The [two fixed flags](2026-11-18-124924-two-fixed-weighted-flags-detect-absence-of-all-finite-witnesses.md) characterize absence of a finite common orthogonal by ranks r_Y(P), k_Y(J) on fixed subspaces P⊆U, J⊆Z₀. These ranks can both be written in terms of ordinary Hom to and from a bounded list of old modules. The following explicit formulas also describe the strict inequality when the coefficient is the wild regular hereditary brick of the full Asai test.

## The incoming quotient and the outgoing pullback

For P of dimension s let X_P be the quotient of X by the image under m of E tensored with the annihilator of P in M_s, and put X₀=coker m. Then

    r_Y(P)=s dim Hom(E,Y) − dim Hom(X_P,Y) + dim Hom(X₀,Y).

Indeed, the operator on the s-dimensional subspace is the image of Hom(E⊗P*,Y) modulo restrictions along m. A map in its kernel is precisely one extending across the induced map E⊗P*→X_P. Its extensions differ by Hom(X₀,Y). This proves the formula even when m is not surjective. On a flag the maps X_{P_(s+1)}→X_{P_s} are ordinary quotient maps, and X_{P_u}=X.

Choose a minimal projective presentation P₁→P₀→E→0 and write ν for the Nakayama functor on projectives. Set D_E=ker(νP₁→νP₀). Dualizing the ordinary projective Hom presentation gives

    Hom(Y,νP₁) → Hom(Y,νP₀) → Dₖ Hom(E,Y) → 0.

For a subspace J⊆Z₀ of dimension j, choose a basis of the annihilator of its preimage in Hom(E,Z), of size t=z−j. Lift these t linear functionals along the displayed sequence at Z to a map β:Z→(νP₀)ᵗ. Put

    Z_J = Z ×_((νP₀)ᵗ) (νP₁)ᵗ.

The outgoing rank satisfies

    k_Y(J)=dim Hom(Y,Z_J) − t dim Hom(Y,D_E).

In fact a map γ:Y→Z is in the defining subspace for k_Y(J) exactly when all t functionals vanish after composition with Hom(E,Y). By naturality of the displayed cokernel, this means βγ lifts through (νP₁)ᵗ. Equivalently γ factors through Z_J→Z. The kernel of this projection is D_Eᵗ, giving the formula. This is the ordinary right-determined morphism for the indicated closure condition on maps from E, with a direct bound dim Z_J≤dim Z+t dim νP₁. Independence from the chosen lifts follows from the factorization description. Over a flag take a single basis of the annihilator of n♯(N_s) adapted to all the nested annihilators, and use successive truncations of its lifts.

## The single regular hereditary coefficient

Now assume R=H is hereditary and E=L is a nonprojective regular indecomposable on a wild component. Its projective presentation is a resolution, so D_E=τL and dim Hom(Y,τL)=dim Ext¹(L,Y). Moreover Hom(L,H)=0 by hereditary separation from preprojectives. Applying the dual of Hom(−,H) to the presentation shows νP₁→νP₀ is surjective. Thus the Z_{J_j} form a chain Z_{J₀}→…→Z_{J_z}=Z of epimorphisms, each with kernel τL. In particular Z_{J_j} is an ordinary extension of Z by (τL)^{z−j}. The corresponding extension directions are the annihilator of the lift of J_j to Hom(L,Z), under hereditary duality.

For these data no finite common orthogonal exists exactly when the flags and bounded-degree weights of the fixed-flag theorem can be chosen such that, for every nonzero eligible finite old module Y and all sufficiently small positive t depending on Y,

    Σ_s λ_s(t) dim Hom(X_{P_s},Y) + Σ_j μ_j(t) dim Hom(Y,Z_{J_j})
       > dim Hom(L,Y) + (Σ_j (z−j) μ_j(t)) dim Ext¹(L,Y).

Eligibility says Hom(X₀,Y)=0 and every map Y→Z_{J₀} has image in its kernel (τL)ᶻ over Z. The normalization conditions are Σ s λ_s=1=Σ j μ_j, and the polynomial degrees are at most u+z−2. Substitution of the two ordinary Hom formulas into the flag inequality proves both implications. The fixed modules on its left all have dimensions bounded by the two tests and the projective presentation of L, independently of Y. This reduces the comparison in the full one-point test to the Hom and Ext from one brick against explicit finite chains of quotients and extensions.

## A separating function on ordinary one-point modules

For arbitrary R retain the two rank formulas and suppose no finite common orthogonal exists. Order germs of real Laurent polynomials by their sign at small positive t. For the fixed flags above set

    I(Y)=Σ_s λ_s r_Y(P_s) − dim Hom(X₀,Y)/t,
    O(Y)=Σ_j μ_j k_Y(J_j) + k_Y(0)/t.

All nonzero finite old modules have I(Y)<O(Y). For eligible Y this is the fixed-flag theorem. Otherwise the positive coefficient of t⁻¹ in O−I gives the strict inequality. Both functions are additive on direct sums and involve only bounded ordinary Hom tests as proved above.

For a finite module W=(V,Y,f) define d(W)=dim V−(I(Y)+O(Y))/2. It is strictly positive on nonzero W satisfying Hom(W,N)=0 and strictly negative on nonzero W satisfying Hom(M,W)=0. Indeed outgoing vanishing gives k_Y(0)=0 and Σ_j μ_j k_Y(J_j)≤dim V by restricting the outgoing block operator to the subspace for each J_j. Incoming vanishing gives Hom(X₀,Y)=0 and Σ_s λ_s r_Y(P_s)≥dim V by testing the incoming block operator on P_s in each source copy. When Y≠0 the strict separation of I,O proves both assertions. For Y=0 a nonzero pure-source W is outgoing-orthogonal and receives a nonzero map from M, and d(W)=dim V. In the bicompact case these two Hom orthogonals are precisely the torsion and torsion-free halves. The construction yields strict separation by a function additive on direct sums of ordinary modules. Additivity on ordinary short exact sequences would give a separator on the usual Grothendieck group and remains a separate condition.
