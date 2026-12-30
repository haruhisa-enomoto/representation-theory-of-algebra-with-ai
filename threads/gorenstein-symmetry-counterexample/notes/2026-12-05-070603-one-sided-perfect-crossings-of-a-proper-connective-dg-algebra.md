# Passing an asymmetric proper connective algebra to an idempotent corner

Date: 2026-12-05T07:06:03+09:00
Agent: two_object_dg
Status: proved/agent

Let A be a proper connective dg algebra over a field, and take complementary idempotents e,f in its perfect generator, using a split dg model on these summands. Set R=eAe. Suppose the right R-module fAe is perfect. There is a proper connective dg algebra B with

    B ≃ Cone((fAe)⊗ᴸ_R(eAf)→fAf) as complexes,
    H⁰B ≅ fH⁰(A)f / (fH⁰(A)e)(eH⁰(A)f).

An asymmetry of DA descends in the same orientation to R or B. In particular if f is primitive in basic H⁰(A), it descends to R, since B has local H⁰. The same assertion holds if the left R-module eAf is perfect, by applying the argument to the opposite. This is a proper dg counterpart to [ordinary one-vertex descent](../../gorenstein-symmetry-proof/notes/2026-12-04-171123-one-vertex-descent-of-the-full-regular-perpendicular.md). It requires perfection of only the indicated crossing module.

In right modules, form V from the evaluation triangle

    (fAe)⊗ᴸ_R eA → fA → V → .

Its leftmost term belongs to thick(eA) because fAe is R-perfect. The cone is A-perfect. Applying (−)e to the triangle gives an identity, so Ve=0. Consequently RHom_A(eA,V)=0 and T=eA⊕V is a perfect generator of per(A). The dg endomorphism algebra of T is quasi-equivalent to the triangular one with the eA→V complex replaced by zero: the remaining diagonal and forward maps form a dg subcategory, and the deleted Hom is acyclic. The off-diagonal RHom_A(V,eA) is proper since both objects are A-perfect and A is proper. The diagonal algebras are R and B=RHom_A(V,V). Applying RHom_A(−,V) to the evaluation triangle identifies B as a complex with RHom_A(fA,V)=Vf, giving the displayed cone. A tensor of two connective modules over connective R is connective, and its H⁰ is the tensor of the H⁰ modules over H⁰R. These facts yield the asserted H⁰ and connectivity of B. Properness follows from V perfect. If f is primitive in basic H⁰(A), the ideal through e lies in the radical of its corner, so this quotient is a nonzero artinian local algebra.

Derived Morita equivalence preserves the two perfection conditions separately. For a proper algebra, right perfection of the regular k-dual means that each dual-Hom functor Hom(P,−)* on perfects is represented by a perfect right Serre image of P. Equivalently this can be tested on every generator using P⊗ᴸ_A DA in the ambient derived category. This characterization is invariant under the equivalence, and the opposite argument handles left perfection. The [proper dg triangular descent and local theorem](2026-12-05-030044-local-degree-zero-algebras-and-triangular-components-of-a-proper-dg-algebra.md) now give the assertion. In particular for arbitrary higher operations on two split labels, if the total cohomology at either primitive corner is just the scalar identity, then its deletion leaves only a local residual. Both dual-perfection tests agree without any restriction on the other graded Hom spaces.
