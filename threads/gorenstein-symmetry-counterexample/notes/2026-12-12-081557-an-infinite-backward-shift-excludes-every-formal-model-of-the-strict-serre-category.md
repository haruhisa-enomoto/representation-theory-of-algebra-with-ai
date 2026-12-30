# An infinite backward shift excludes every formal model of the strict Serre category

Date: 2026-12-12T08:15:57+09:00
Agent: Codex
Status: proved/agent. Independent audit deferred. Owner check pending.

The torus-character example of [the Serre-power calculation](2026-12-12-080327-the-action-of-all-serre-powers-on-negative-hochschild-homology.md) has **no** perfect generator with formal derived endomorphism algebra, over any field. This includes all its indicated exceptional scalar enlargements. The obstruction lies in the action of the right Serre functor on HH₋₁. Infinite dimension by itself would only obstruct a silting generator. This result does not decide the finite-side regular dimension of the ordinary cohomology algebra of a nonformal marking.

## The shift on actual root classes

Use the notation of the Serre-power calculation. The compact localized root representable E represents the functor of taking the root of a module, including the free representable of the polynomial auxiliary. Its endomorphisms include the coefficients xₘ of

    r + ∑_{m≥1} b d^(m−1) c zᵐ.

We use the same letters for their Hochschild classes, so x₀ is the class of r. Inserting one delay leaves the root unchanged. The natural identity of root evaluation functors identifies hE with E by the adjunction h ⊣ f. Under this identification the map h on the endomorphisms is the substitution on the root operations. Indeed the action of a root endomorphism on RHom(hE,Y) is the old operation on fY, naturally on the entire module category. This also follows by using the matrix graph of the insertion on the free module. In particular the calculation does not require traces to detect all endomorphisms.

The [actual insertion W′=FW](../../auslander-reiten-counterexample/notes/2026-12-08-160830-the-torus-character-law-and-its-strict-successor-in-a-three-vertex-finite-presentation.md#linear-insertion-of-the-triangle) takes (e,s,u) to (u,ce+ds,re+bs). Its four blocks are 0, (0,1), (c,r)ᵗ and the two-by-two matrix with rows (d,0), (b,0). Multiplication of these blocks gives

    h_* x₀ = 0,        h_* xₘ₊₁ = xₘ      (m≥0).

These identities hold before the trace test. The standard line modules at all lengths, including zero, give λₙ(xₘ)=δₙₘ. Thus the span X of the xₘ is the direct sum of the indicated lines, with the backward shift B on it.

## Finite-rank errors

Let T be the right Serre action on HH₋₁(U). Composing the boundary, opposition, ambient translate and target embedding t_* in the Serre-power calculation gives a map a:X→HH₋₁(U) with finite-dimensional kernel. For one sign ε=±1 the difference Ta−εaB has finite rank. The sign can be absorbed into the basis of X. This property is inherited by the exceptional enlargements via the split injections in that calculation.

If T is locally finite, its space contains a copy of the backward shift as an invariant subspace. In fact the orbit span of the error image is finite-dimensional. Choose a nonzero polynomial q annihilating it. Then q(T)a intertwines εB and T exactly. It still has finite-dimensional kernel, since it differs from a q(εB) by finite rank and q(εB) has finite-dimensional kernel. Every finite-dimensional B-stable subspace is an initial segment, by applying B repeatedly to a vector of maximal final index. The quotient by that segment is again the backward shift.

Consequently T cannot be a direct sum of finite-dimensional operators. Such a sum is locally finite. But any intertwiner from the backward shift into one finite-dimensional operator is zero. Its image is locally nilpotent and the operator is surjective on it, so the image vanishes. Projection to each summand gives the contradiction.

## Formal models

Suppose U were enhanced equivalent to per H for a finite-dimensional integer-graded algebra H with zero differential. On HH₋₁(H) there is a direct sum decomposition by internal degree. For a Hochschild chain of bar length l and total internal cohomological degree w the homological degree is l−w. Thus the term of fixed w at degree −1 is finite-dimensional since l=w−1. The Hochschild differential preserves w and the bar construction uses direct sums. Each homology component in this decomposition is therefore finite-dimensional.

The right Serre action preserves the decomposition. To see this one can extend scalars to an infinite field. The graph of the right Serre functor in the model per H is DH by the enhanced Serre pairing on the generator and its endomorphisms, and perfection on the right persists under base change. More explicitly the ambient Serre pairing restricted to the marked category identifies the graph bimodule with the field dual of its diagonal. Under an enhanced equivalence this pairing transports to the same bimodule identification. For the exceptional enlargements the pairing is likewise the representing bimodule of the dual diagonal. Hence any degree-scaling automorphism u↦c^|u| u of H commutes with this action, since its simultaneous twist on the two arguments of the dual diagonal is isomorphic to the dual diagonal. On internal degree w the automorphism acts by c^w. These characters distinguish any two different integer degrees over an infinite field. Scalar extension on the bar complex and on the maps induced by perfect functors commutes with homology, so the preservation also holds over the original field. This would give a direct sum of finite-dimensional operators, a contradiction.

If the derived endomorphism algebra of a perfect generator were formal, its cohomology would supply such a finite H by properness and derived Morita equivalence. This proves the claim.
