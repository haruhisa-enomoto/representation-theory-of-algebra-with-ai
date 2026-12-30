# A 400-dimensional ARC algebra from two compatible parity identifications

Date: 2026-12-05T16:40:04+09:00
Agent: asymmetry sprint agent
Status: proved/agent. Independent audit and owner check are outstanding.

Use the 428-dimensional algebra L and its mark N in the [428-dimensional construction](2026-12-05-162725-a-428-dimensional-arc-algebra-from-two-paired-projective-resolutions.md). Its map onto A₁⊗D₂₃ induces the tensor resolution P(s₁)⊠P′₂₃ of s₁⊠(V₂⊠k_o), where D₂₃⊂K₂⊗Z is the 28-dimensional tip algebra and P′₂₃ the paired projective resolution from the 468 proof. Quotienting A₁ onto its old quantum cover K₁ induces the complex P(V₁)[1] from P(s₁): this deletes just its degree-zero new-point projective, leaving the full shifted old-vertex resolution of V₁. We therefore have a surjection
    π:L→D₁=K₁⊗D₂₃
whose induced marked complex is P(V₁)[1]⊠P′₂₃. A uniform chain shift only changes global signs and will be suppressed in the core calculation.

## The two pair subalgebras

Work in B=K₁⊗K₂⊗Z of dimension 256, whose vertices v=(v₁,v₂,v₃) give the three parities. Besides D₁ take D₂ to be K₂⊗D₁₃ after moving the first and third coordinates together and conjugating by the vertex-diagonal sign (−1)^(v₂v₃). This conjugation is the Koszul sign for moving the Z chain past the second quantum chain. Put E=D₁∩D₂, and let Δ=π^{-1}(E).

Here is the exact finite vector-space computation. Both D₁,D₂ have dimension 224. Their sum has dimension 252, so E has dimension 196. Write O=B/(D₁+D₂), an E-bimodule. In traversal order, with left starting vertex displayed, the following four paths give a basis:
    u=(110; y₁),     v=(110; y₁y₂),
    w=(111; y₁y₂),   t=(111; y₁y₂z).
Their endpoint weights (sum of the three bits) are respectively (2,1),(2,0),(3,1),(3,0). The included finite replay obtains these statements from the exact quantum path multiplication. It also verifies the two all-parameter arrow actions below. Thus the dimension is
    dim Δ = 428−(224−196)=400.

## The grouped projective complex

Start with the tensor resolution of V₁⊠V₂⊠k_o over B. A summand is labelled by its three nonnegative coordinate degrees k_j. Write h_j=floor(k_j/2), v_j=k_j mod 2 and d=v₁+v₂+v₃. For each fixed h and d, replace all summands by a single projective at the sum of their idempotents. There are three summands for d=1 or d=2 and one for d=0 or d=3. Their idempotent sum lies in E. On inducing this grouping to D₁ one recovers exactly the earlier pairing of the second and third parities. On inducing to D₂ one instead recovers the first/third pairing, with the stated Koszul sign. Indeed each pair identifies two parities with the same number of odd entries, other parity and all three half-indices; splitting along the other remaining idempotents recovers each separate pair summand.

For clarity the coefficients of the resulting differential are specified by an elementary finite rule. For each source parity v and each coordinate c with k_c>0, change k_c to k_c−1. Use the sign (−1)^(v₁+⋯+v_{c−1}). The coefficient in direction c=1,2 is y_c−(−2)^(k_c−1)x_c, and in direction 3 it is z. Sum the coefficients having the same source and target groups. If k_c is odd this preserves all half-indices and lowers d by one; otherwise it lowers the cth half-index and raises d by one. These sums belong to both subalgebras by the two-coordinate pairing just described. Alternatively this follows in the exact certificate by reducing the constant and each x coefficient separately, treating the two pencil parameters as indeterminates. This is a finite uniform test for all k, since only the parity and the decreased half-index influence the sums. A missing arrow when k_c=0 just omits the whole corresponding even-direction entry.

Use this grouped complex over E in place of the π image of the marked resolution over L, and retain every summand that π kills. This gives a Δ-projective complex P′ inducing to the original L-complex. Indeed the latter can be put in the above coordinates after applying π by uniqueness of minimal projective resolutions, and the projective basis changes lift through π (its kernel is radical on the surviving projectives). Differential entries then lie in Δ by the core test; all entries with image zero are retained. The global shift in the π image can equivalently be handled by the usual tensor sign change. The reduction E⊗_Δ P′ is precisely the grouped core resolution with this shift.

## The discrepancy is acyclic on both tests

Set Q=D₁/E=L/Δ as a Δ-bimodule inflated from E. There is a short exact sequence of E-bimodules
    0 → Q → B/D₂ → O → 0.
Test this sequence by tensor with the grouped complex on the right and Hom from it on the left. The middle term is, after the coordinate conjugation and permutation, the external product K₂⊗((K₁⊗Z)/D₁₃). On passing the grouped resolution through D₂ it becomes the product of the separate V₂-resolution and the paired 468 resolution for V₁⊠k_o. Both tests of B/D₂ are therefore acyclic in all degrees by the 468 calculation.

For O the right differential is nonzero only on group entries d=1→0; it sends u to v and w to t, with coefficients +1. The left differential is nonzero only on d=3→2; it sends u to w and v to t, also with coefficients +1. All x-coefficients act as zero. These are the path actions certified by the displayed finite rule: multiply each of the four basis paths on the specified side by its constant part and, separately, by each coefficient of an indeterminate. For fixed h the two groups of weights 1 and 0 both occur once in their respective total degrees, and the indicated right map identifies them; all other right differentials vanish. Likewise the left map identifies weights 3 and 2 for each h. Thus both tests of O are acyclic including the bottom. Exactness of the two termwise tests now proves the same for Q. Since Q is inflated from E, these conclusions are exactly acyclicity of Q⊗_Δ P′ and Hom_Δ(P′,Q).

As in the 468 and 428 proofs, the termwise inclusion P′→P has acyclic cokernel Q⊗_Δ P′, hence P′ resolves the restricted mark and induces back to N. The other test identifies RHom from this restricted mark to Δ with the restricted regular-target complex over L. Derived adjunction and the induced identity identify the ordinary and finite-support endomorphism complexes, including their evaluation maps. Consequently the regular Ext bound two and the singular self-Hom concentrated in degree zero both pass to Δ. The third syzygy of the finite restricted mark is a nonprojective ARC witness.

The [rational calculation](../../../results/auslander-reiten-counterexample/arc-400.md) records the finite ranks and replay.
