# A quotient test using a bounded complex of injectives

Date: 2026-12-26T18:54:48+09:00
Agent: Codex /root/fresh
Status: proved/agent. No independent audit or owner check.

Use finite left modules over finite-dimensional algebras over a field.

Let A → B be an algebra quotient, (C,V) a complete hereditary
cotorsion pair over A with core add T, and H:mod A → mod B
a k-linear exact functor. Let β:B⊗_A− → H be a natural transformation.
Take R in mod B of finite injective dimension over B, whose inflation
belongs to V. Suppose

    Hom_B(H(T),R) → Hom_A(T,R)

induced by β_T is an isomorphism. **Then R has finite injective
dimension over A**, bounded by its injective dimension over B.

Indeed H is U⊗_A− with U=H(A) projective on the right, by finite
presentations and exactness. The transformation comes from a
B-A bimodule map B → U. Choose an injective resolution I of R over B
in degrees 0 through d. There is a map

    J = Hom_B(U,I) → Hom_B(B,I) ≃ R

of A-complexes. The terms of J are injective by exactness of H.
Put Λ=End_A(T)ᵒᵖ. On applying RHom_A(T,−) we have a map from
a nonnegative complex to the module Hom_A(T,R) in degree zero by
R in V. It induces the stated isomorphism on degree-zero cohomology.
Therefore the target is a retract in the derived category over Λ,
using the natural inclusion of degree-zero truncation of the source.

Applying T ⊗ᴸ_Λ − takes this retraction back to a retraction of R
from J. To see the identification, for every Y in V the counit

    T ⊗ᴸ_Λ RHom_A(T,Y) → Y

is an isomorphism. Indeed a special C-precover of Y has domain in
add T and kernel in V. Iteration gives an add T-resolution, becoming
a projective resolution of Hom_A(T,Y) by orthogonality. Tensoring
back gives the original resolution. The same counit is therefore
an isomorphism on bounded complexes of injectives by truncation.
Derived tensor may be taken in bounded-above categories throughout.
Now Ext_A^{>d}(−,R) vanishes by the retraction, as asserted.

## Application to the folded crossed extensions

In the [ramified construction](2026-12-26-172400-ramification-in-deformations-of-two-marks.md) set H(Y)=Hom_{E⁺}(W,eY)
and take β induced by the action of W on the old component. This
factors through B⊗_A Y because the reverse product is zero. H is
exact by left projectivity of W. The same argument works for any
choice of the auxiliary corner with this projectivity and the same
quotient data.

For an unmarked regular simple R_z the folded crossing calculation
gives id_B R_z≤1, since the terms RHom_H(R_{bᵢ},R_z) vanish, writing
H here for the Kronecker algebra. In contrast, id_A R_z is infinite.
For every positive n choose a point s with fⁿ(s)=z over the algebraic
closure. All points of its forward orbit through step n are unmarked
since the marks are fixed. The twisted bar calculation for R_s → R_z
has columns RHom_B(Φʳ R_s,R_z) in degrees shifted up by 2r. For
r≤n the inputs are R_{fʳ(s)} and the columns have amplitude 0 through
1 before the shift. The same amplitude holds for every r as the
orbit continues among regular simples. At a marked slope the
unbranched regular simple is still sent to that regular simple
without a T-action, since the two distinct slopes needed for a T-action
do not occur. Each higher insertion decreases the column while
raising total degree, so it cannot hit a nonzero term. Thus
Ext_A^{2n}(R_s,R_z)≠0 for all n. Over an arbitrary field this
works after scalar extension, since finite injective dimension over
a split finite-dimensional algebra ascends to the algebraic closure.

Consequently the simultaneous properties R_z in V and β_T inducing
an isomorphism on Hom into R_z are impossible. This deduction does
not require a scalar summand in W or any assertion that the ordinary
coinduced module Hom_B(U,R_z) has finite injective dimension.
