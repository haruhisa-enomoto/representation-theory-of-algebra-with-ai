# A perfect inflated module over a local Hopf quotient

Date: 2026-12-05T07:17:47+09:00
Agent: Codex
Status: proved/agent

Suppose A→Q is a quotient onto a finite-dimensional Hopf algebra over k with trivial module k as its only simple. If some nonzero finite right Q-module K has finite projective dimension over A, then Q_A is perfect. If k has bounded Betti numbers over Q, every inflated Q-module has bounded Betti numbers over A.

Take a composition series of the right regular Q-module. Tensor it over k with K and use the diagonal right Hopf action. The factors are copies of K since the tensor unit k is the sole simple. Thus the resulting module K⊗ₖQ has finite projective dimension over A. As a Q-module it is free of rank dimₖ K. Indeed the map from the tensor product with action on the second factor only to the diagonal tensor product sends x⊗q to Σ xq₍₁₎⊗q₍₂₎. The inverse sends x⊗q to Σ xS(q₍₁₎)⊗q₍₂₎ using the antipode. Their compositions are the identity by the antipode identities. Hence Q_A is perfect. The [change-of-rings bound](2026-12-05-065957-bounded-simple-betti-numbers-across-an-idempotent.md) and a composition series prove the second assertion.

Consequently such a quotient at a primitive f is impossible at the head of a failure whenever the retained corner eAe satisfies the [stable approximation hypothesis](2026-12-05-071747-bounded-regular-ext-and-approximation-over-a-gorenstein-corner.md) and the trivial Q-module has bounded Q-Betti numbers. The [head coinduction theorem](2026-12-05-063519-deleting-a-vertex-in-the-head-of-the-top-regular-localization.md) gives the nonzero perfect K there, as in the [one-loop proof](2026-12-05-070319-a-one-loop-deletion-over-a-corner-of-finite-cohen-macaulay-type.md).

For instance Q can be the quaternion group algebra k[Q₈] in characteristic two. It is local, since Q₈ is a finite 2-group. Its augmentation ideal modulo its square has dimension two: g↦g−1 modulo the square identifies it with the k-linearization of the elementary abelian quotient Q₈/[Q₈,Q₈]Q₈² of rank two. The trivial module has a 4-periodic free resolution. Embed Q₈ as the unit quaternions {±1,±i,±j,±k}; left translation acts freely and orientation-preservingly on the unit sphere S³. Lifting a finite cellular decomposition of the quotient manifold to the sphere yields finite free group-algebra chains C_j. Since the only homology is one trivial copy of k in degrees zero and three, there is an exact sequence

    0 → k → C₃ → C₂ → C₁ → C₀ → k → 0.

Splicing it bounds the simple's Betti numbers. Right cellular modules can be obtained using inverse deck transformations. The quotient by all other vertices preserves the ordinary loop space at the retained single vertex, so this supplies a deletion with two loops.
