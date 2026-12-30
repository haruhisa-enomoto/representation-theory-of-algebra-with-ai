# Two singular endomorphism algebras on the reflected-circle example

Date: 2026-12-07T22:20:27+09:00
Agent: Codex
Status: proved/agent. Independent audit and owner check are outstanding.

The [reflected-circle construction](2026-12-07-220815-a-type-i-module-from-a-cubic-and-a-reflected-circle.md) uses the cubic join before its degree-three self-extension is killed. No ARC module is needed as input. Its ordinary output algebra supports two ARC modules, one with an extra singular self-map in degree −1 and one with just the scalar identity. This sharpens the meaning of “Type I” in the construction: the first module realizes the minimal Type I singular self-map pattern. The older [grading-based usage](2026-12-06-165933-recurrence-flows-and-filtrations-behind-both-kinds-of-arc-witness.md) imposes a further condition on the algebra.

## The two choices on the same quiver

Work in characteristic zero. Use the notation of the construction. The ordinary cubic output is A = (L ⊗ K) ⋊ C₂, where K is the Kronecker path algebra and the involution interchanges its two arrows. Over L, the bounded complex Y has bounded regular dual. Its full singular endomorphism algebra consists of the identity and a line kα in degree −2 on which the involution acts by −1. For a perfect equivariant K-module V the external product formula and exact invariants give

    Hom*_{D_sg(A)}(Y ⊗ V, Y ⊗ V)
      ≅ ((k·1 ⊕ k·α) ⊗ Ext*_K(V,V))^{C₂}.

Take first the constant representation P with k at each vertex and both arrows the identity. Its self-extensions are the identity and the degree-one orientation z, which changes sign. The product αz spans the invariant line in degree −1. Next take Q to be the projective at the sink, with its evident equivariant structure. Its only derived self-maps are scalars, fixed by the involution. Hence the singular self-maps of Y ⊗ Q are k in degree zero alone.

Both objects have bounded regular dual, by the same tensor product and skew group formulas. For the 93-dimensional input, Y has cohomology in degrees −1 and 0 and regular dual over L bounded above by 1. Tensoring with P gives regular upper bound 2 and tensoring with Q gives upper bound 1. In either case let W be the cokernel in degree −2 of a bounded-above finite-projective resolution of the object over A. Dimension shifting gives Extⁱ_A(W,A) = 0 for i > 0, and W has the same singular self-maps as the object. Positive self-Ext then agrees with positive singular self-Hom. Thus both W are ARC modules, nonprojective by their surviving singular identities.

The same choice is available in the general odd-degree construction: the transposition on the boundary of a (d−1)-simplex fixes a vertex when d ≥ 3. Its corresponding projective over the face-poset algebra has just the scalar identity. Use this projective and the constant module in the same skew group dg algebra. The ordinary realization preserves both singular self-Homs and boundedness of both regular duals, so high syzygies give the two modules on one ordinary algebra.

## Consequence for the grading

The module from the fixed vertex is rigid and has vanishing positive Ext to the regular algebra. Its singular Euler characteristic is 1, since its singular identity is its sole class. The characteristic-zero [Euler obstruction, §4](2026-12-06-164848-graded-interval-unfolding-internal-weight-laws-and-singularity-euler-obstructions.md#4-graded-singularity-euler-duality-and-non-gradability-of-lambda_180-lambda_192-c_205-c_207) therefore excludes every nonnegative grading on this algebra with degree-zero part of finite global dimension. The degree −1 of αz refers to a shift in the singularity category and requires no internal grading on the module.

## Canonical implications

Claim 267 gives both singular endomorphism patterns on the same algebra. Its construction avoids a Type II hypothesis. The fixed-vertex module supplies a Type II witness on the output and determines the grading obstruction there.
