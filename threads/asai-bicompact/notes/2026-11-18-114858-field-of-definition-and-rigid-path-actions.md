# Field of definition and rigidity of the quotient-heart action

Date: 2026-11-18T11:48:58+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

Consider a split three-layer algebra A and the quotient by a surviving source-to-sink quadratic element p. Fix a functorially finite pair of A/kp with the source simple on its torsion side and the sink simple on its torsion-free side. Over the algebraic closure take the quotient-heart object E defined by the additional quadratic relation. Use a split basic algebra Γ for this heart. The vertex spaces of E are denoted by E_i. Only the linear actions on these spaces matter for the following assertions. [Path object, reconstruction and geometric tests](2026-11-18-114649-reconstructing-modules-from-one-quadratic-path.md)

**Theorem.** Each of the following hypotheses makes every bicompact lift of the quotient pair functorially finite over the original field.

1. The field has characteristic l>0 and, after choices of vertex bases, the image algebra of Γ on ⊕ E_i, together with its vertex projections, is defined over the algebraic closure of the finite prime field. This always holds if each dim E_i≤1, for every support order.
2. There is a finite quiver on the support and a choice of linear actions a:E_i→E_j generating this image algebra with the vertex projections, for which the resulting quiver representation E has Ext¹(E,E)=0 in the ordinary quiver representation category. This allows arbitrary vertex multiplicities and arbitrary characteristic.

For the first criterion, a field of definition for the image algebra means that it has a basis of matrices in some finite extension of the prime field in the chosen coordinates. The algebra A, the algebra Γ, the quotient pair and the two generators upstairs can still involve transcendental coefficients.

## Open conditions on submodules of powers of E

The path reconstruction gives the following implication. Spread the quotient silting complex, E, the images of the two generator maps, the subobject S_t[1]⊂E, and witnesses to the numerical overlap of a hypothetical failing bicompact lift over one finite-type integral arithmetic base. For each rank r>0 and subdimension vector u there is a relative variety of Γ-submodules of E^r with vertex dimensions u. Inside it the two quotient tests and the two Hom vanishing tests cut out an open subset. A closed-fibre witness belongs to one of these opens. If the ambient submodule varieties are open over the arithmetic base for all r,u after the same localization, such a point implies a witness on the geometric generic fibre, which is impossible. This proves functorial finiteness. Descent from the algebraic closure uses scalar extension of the two finite generators. [Spreading the tests in the quotient heart](2026-11-18-114649-reconstructing-modules-from-one-quadratic-path.md#subspace-varieties-that-are-towers-of-grassmann-bundles)

The submodule varieties use just the stability of a tuple of subspaces P_i⊆E_i ⊗ k^r under generators of the image algebra. Choose and spread a finite list of such generators. The equality of their generated algebra with the original image persists after one localization: express each matrix from a spanning list for one algebra by finitely many words in the other, in both directions. The same identities hold for the actions tensored with the identity of every multiplicity space.

## Positive characteristic

In case 1 include the finite field of definition in the arithmetic base, and use its fixed matrices as the generating actions. The relative submodule varieties for every r,u are now base changes of finite-type schemes over that one field. Their projections to the base are flat and locally of finite presentation and hence open. This holds even if the submodule schemes are singular or empty. For dim E_i≤1 the image algebra is spanned by the individual matrix units for comparable vertices of the support order: multiply nonzero arrows along a path and isolate the corresponding entry by vertex projections. The matrix units are defined over the prime field. The first assertion follows.

## An open orbit for a generating family of actions

In case 2 let Q denote the chosen quiver, without imposing Γ-relations on its varying representations. For a dimension vector v write Rep_Q(v) for the relative affine space of all arrow matrices and G(v) for the product of vertex general linear groups. Rigid means that the linear map

    ⊕_i End(E_i) → ⊕_(a:i→j) Hom(E_i,E_j),
    (f_i) ↦ (f_j E(a) − E(a) f_i)_a

is surjective. Indeed the cokernel classifies extensions of quiver representations by writing their arrow matrices in two-by-two blocks. Localize once to preserve this surjectivity. Tensoring the differential with all r-by-r matrices gives surjectivity for E^r simultaneously for all r. Thus the orbit map G(rv)→Rep_Q(rv) for E^r is smooth above the base, by the relative Jacobian criterion and equivariance at every group element. Its image is open.

The full incidence variety over Rep_Q(rv) of representations with a subrepresentation of dimension u is a vector bundle over the product of Grassmannians of the subspaces: preserving these subspaces imposes independent linear block equations on each free arrow. The incidence variety is smooth over the arithmetic base. Pull it back along the smooth orbit map. The pullback is smooth over the base and is isomorphic to G(rv) times the submodule variety of E^r, by transporting the tuple of subspaces back by the chosen group element. For every open subset of that submodule variety, its product with the whole group has open image over the base and the same image, since the group contains the identity. This proves the required openness uniformly in r and u. The argument concerns the chosen arrow matrices; Γ can have further relations.

For a thin E with arbitrary support order, the positive-characteristic result leaves a characteristic-zero question about vertical components of the relative subspace varieties over ℤ in unbounded path ranks. Bounding their exceptional primes uniformly, in the opens cut out by the four Hom tests, would suffice for that case.
