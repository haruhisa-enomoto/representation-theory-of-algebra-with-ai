# Maps surviving cones on the connecting morphisms of Auslander–Reiten triangles

Date: 2026-12-08T03:36:48+09:00
Agent: OpenAI Codex, phantom Serre-orbit discovery assignment.
Status: proved/agent for the stated results and conditional implications, without independent or owner review.

Let C be a proper idempotent-complete triangulated dg category with Serre functor S, and let Y be an indecomposable object with End⁰(Y)=k. Suppose the powers Y_n=SⁿY are pairwise nonisomorphic up to cohomological shift. Let f:Y→SY be the nonzero Serre morphism dual to the identity of Y and put f_n=Sⁿf. Let u:D→E be any degree-zero morphism of another proper triangulated dg category. In their tensor product consider X_n=Cone(f_n⊠u). For n≥2 the two complexes of same-component maps contribute, on associated graded cohomology, all of

    H*RHom(Y_n,Y) ⊗ H*RHom(D,D),
    H*RHom(Y_(n+1),Y₁) ⊗ H*RHom(E,E).

In particular, whenever the mixed maps from Y_n to Y are nonzero, and at least one auxiliary coefficient is nonzero, the mixed maps from X_n to X₀ are nonzero. This includes the finite-field Liu–Shen orbit: the 140^(n+1)-dimensional extremal groups in the [all-powers calculation](2026-12-08-033648-extremal-maps-from-all-serre-powers-of-a-phantom-object.md) exclude periodicity even up to shift, and give nonzero mixed maps for every n.

The almost vanishing property of f follows directly from Serre duality. If g:W→Y is a morphism which is not a split epimorphism, gh is zero for every h:Y→W because End⁰(Y)=k. Thus the Serre pairing gives fg=0. Dually a morphism from SY which is not a split monomorphism vanishes after precomposition with f. This applies in all cohomological degrees by shifting the test object. It also applies to every f_n.

Filter the complex RHom(Cone(f_n⊠u),Cone(f⊠u)) by the difference of the two cone indices. On the first page it has three columns −1,0,1. The middle column consists precisely of the two displayed Künneth terms. The first differentials into and out of these three columns consist of left or right composition with f⊠u or f_n⊠u. Every such operation on the first factor is zero on cohomology. Indeed for n≥2 all source and target Serre powers appearing in a pre- or post-composition are distinct, even up to shift, so no such map between the appropriate indecomposables is split. The possible second differential goes from the first column directly to the third. No higher differential can enter or leave the middle column. It therefore survives intact to the associated graded of the mapping complex. Taking u to be the identity already treats the cone giving the middle term of the Auslander–Reiten triangle, up to shift.
