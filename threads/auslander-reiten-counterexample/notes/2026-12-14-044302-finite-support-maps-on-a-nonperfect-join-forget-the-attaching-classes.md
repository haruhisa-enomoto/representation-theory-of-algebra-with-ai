# On a nonperfect join, finite-support Hom forgets how the cohomology modules were attached

Date: 2026-12-14T04:43:02+09:00
Agent: OpenAI Codex (GPT-6)
Status: proved/agent. No independent audit or owner check.

This extends [the calculation for a line with backward arrows](2026-12-13-231849-the-exact-syzygy-and-the-two-circle-tests-in-the-path-space-construction.md) from that family to arbitrary joins, as a calculation of graded vector spaces. The new point is that the arrows in [the join comparison](2026-12-13-230745-one-diagram-computes-the-ordinary-and-singular-endomorphism-algebras-of-a-join.md) can be used to compute the actions on **both** sides of its fibre. This eliminates all the differentials between layers in the calculation of finite-support Hom. No auxiliary grading is required. We use [the three-row model](2026-12-14-034606-finite-support-on-faces-and-an-exact-test-for-singular-comparison.md) for a strict action and [the one-period dual calculation](2026-12-14-011148-the-coefficient-in-each-degree-and-the-height-of-every-inflated-module.md) for path spaces. The result holds over any field k unless otherwise indicated.

## The finite calculation

Let T be the ordinary join algebra of two nonzero finite right modules Vᵢ over finite-dimensional algebras Rᵢ, and X their join. For bounded objects Y,Z of the derived category of finite right T-modules, write I_T(Y,Z) for finite-support Hom on bounded-above finite projective resolutions. With E,S denoting all maps and the quotient by finite support, it is the fibre of E_T(Y,Z)→S_T(Y,Z). It also computes Z⊗ᴸ_T RHom_T(Y,T) by finite projective evaluation on each pair of terms, using sums. Put I=I_T(X,X). End_T(X)=k by the reduced join formula, since the reduced ordinary spaces have no negative degrees.

**Theorem.** Suppose X is nonperfect, equivalently at least one Vᵢ is nonperfect. If all cohomology modules of Y and Z are sums of X, write HⁱY=X⊗Uⁱ and HʲZ=X⊗Wʲ. There is an isomorphism of graded vector spaces

    H* I_T(Y,Z) ≅ Hom*ₖ(U,W) ⊗ H* I.                                  (1)

One can use the usual filtration by the layers of Y,Z. Its comparison with the right side has no differentials between distinct layers, even for complexes with nonzero attaching classes. The formula for individual graded spaces does not assert a functorial splitting. In particular an individual attachment can change ordinary Hom without changing any dimensions on the finite-support side.

### Why the actions disappear

We give details of the models involved. Choose finite-type projective resolutions Pᵢ→Vᵢ, use Eᵢ,Iᵢ,Sᵢ on those resolutions, and use the three-row resolution Q of X (the cone from the common row 0 into the two arms 1,2). Choose plus signs for the two arrows and a negative sign on the augmentation on arm 2. There is a dg algebra B=k⊕D mapping into E=End_T(Q), with D²=0, inducing an isomorphism on cohomology, and a zigzag of quasi-isomorphisms of B-bimodules

    I ≃ K,                        DK=KD=0.                             (2)

The following confirms **strict** compatibility of the actions. For the ordinary matrices on the three rows before taking the cone, the three nonzero diagonal entries have models E₁,E₂,E₁⊗E₂. The entries 0→1 and 0→2 both have model E₁⊗E₂, followed by the augmentation on the coordinate dropped. The models map to actual maps and preserve composition. In the finite-support ideal the diagonal entries become I₁,I₂,I₁⊗I₂, and the other two become I₁⊗E₂,E₁⊗I₂. These comparisons are quasi-isomorphisms as proved by the row calculation in the cited three-row model. They preserve the units representing the two arrows out of row 0, and thus give a commutative square of dg comparison arrows with quasi-isomorphisms to the actual ones.

Project the singular common entry and both its outgoing map entries to S₁⊗S₂. This is a quasi-isomorphism of the singular endomorphism algebras of the cones. Indeed

    (E₁⊗E₂)/(I₁⊗I₂) = (S₁⊗E₂) ×_{S₁⊗S₂} (E₁⊗S₂),

so the discarded part on the diagonal maps isomorphically onto the two discarded parts on the arrows, up to shift. The kernel is a cone of that isomorphism. In the ordinary matrix model and this projected singular model set the common diagonal equal to the shifted extension of the diagonal at 2, and the 0→2 entry equal to zero. These are dg subalgebras. The discarded part in each is again the contractible cone of the identity, from the difference of the diagonals to the 0→2 entry. This is the interval description of the join comparison. In particular a pure edge is a single 0→1 entry in the **actual** ordinary matrix, so products of two pure edges vanish strictly.

Choose cochain complements Eᵢ' of k·1 in Eᵢ. When both Vᵢ are nonperfect, do this first in Sᵢ and pull back the retractions along Eᵢ→Sᵢ. Put D=(E₁'⊗E₂')[−1] on the pure edge. The inclusion of scalars and this edge in the ordinary matrix model is a quasi-isomorphism by the kernel and cokernel of the difference of the two coordinate inclusions. It is B as above. When both inputs are nonperfect the same choice of edge in the singular interval gives a quasi-isomorphism from k⊕D', D'=(S₁'⊗S₂')[−1]. The comparison carries D to D'. When the first input is perfect, project the singular interval to the second endpoint S₂, a quasi-isomorphism since the other endpoint and the overlap are acyclic. The comparison kills D and preserves the scalar, and we split off the unit cochain in S₂ since the second input is nonperfect. Interchange the endpoints in the other case (or relabel the inputs at the start). The criterion on perfection follows also by restriction to the source vertices, and by using bounded resolutions for both inputs when both are perfect.

Take the fibre of each arrow in this sequence, using the cone shifted by −1 with the ordinary algebra acting on both sides. The first one is quasi-isomorphic to the kernel I, by the quotient definition of S. Every comparison is a map of B-bimodules, via the actual maps just exhibited, and a quasi-isomorphism on fibres by exactness. In the last arrow remove the fibre of k→k, a contractible summand as a complex. More precisely, **include** the fibre K of the map of reduced parts into the full fibre. This inclusion is B-bilinear and a quasi-isomorphism, although the scalar complement need not be stable under B. Both actions of D on K vanish. This proves (2).

### Putting the complexes together

Realize Y as a finite sum of shifted copies Q[−i]⊗Uⁱ with an additional strictly triangular part in its differential, from a higher cohomology degree to a lower one, all entries of that part lying in the cycles of D with the appropriate shifts. Here is a direct induction. Attach the layers by good truncation, adding the lowest cohomology each time. Suppose the old object has already been realized this way. The new triangle uses a map from the old object to the new bottom layer shifted by one. Restrict it to the bottom subcomplex of the old object, say in cohomology degree i, with new layer in degree j<i. Each entry is in Ext^{1+i−j}_T(X,X), hence has a cycle representative in D. Extend that representative to the whole old object by zero on every other summand. This is a cochain map because D²=0, even for terms arriving at that bottom subcomplex. Subtract it. The remaining class factors through the quotient by the bottom subcomplex by triangle exactness. Repeat on the quotient. This gives the required connecting map with entries in D. Its cone shifted back has the stated form. The same applies to Z.

Finite-support maps between the two resulting resolutions are matrices of shifts of I tensored with the indicated linear maps of multiplicity spaces. In addition to the internal differential one has left and right composition with the two strictly triangular parts, with the ordinary differential-of-Hom signs. Replace I by K via (2) in every block. This is allowed since the maps are bimodule maps. Filter by source cohomology degree minus target cohomology degree, keeping the values at least a given integer. Both additional compositions strictly increase that difference, so on the finite filtration quotients each replacement is a quasi-isomorphism. With K in place of I both additional compositions are zero. This proves (1).

If X is perfect and has a nonzero positive self-extension of degree a≥2, (1) fails for some Z with two layers and Y=X. Indeed use the triangle X[a−1]→Z→X→X[a] with last map that extension. Then I and E agree on these perfect objects and the connecting map takes 1 to the given nonzero class. For the sphere application below a is at least three.

## Consequences for path spaces of joins

Assume X* is bounded and X is nonperfect. Let L→T be a periodic quotient as in the one-period dual calculation, with t=m+2≥2 and with its coefficient isomorphism, and write N for X inflated along this quotient. These assumptions include [the ordinary cubic construction](2026-12-13-230032-inserting-a-relation-in-an-ordinary-resolution-gives-the-path-fibration.md) and [the higher construction](2026-12-14-002149-ordinary-periodic-quotients-for-hochschild-classes-of-every-degree-at-least-three.md). There is a graded vector space isomorphism

    H* I_L(N,N) ≅ ⊕_{r≥0} H* I [rt+t−1].                              (3)

Indeed by formula (6) of the one-period dual calculation this complex is (C_X⊗ᴸ_T X*)[t−1], C_X=N⊗ᴸ_L T. The layers of C_X are X[rt] by the periodic resolution and change of rings. Apply (1) with Y=X and Z a good truncation of C_X through those layers. If X* has no cohomology above h, the discarded part after the layer r contributes only through degree h−(r+1)t before the final shift. Thus truncation computes any fixed degree after finitely many layers. This proves (3), independently of the attaching classes, in all characteristics.

Now suppose char k=0, t is even, E_T(X,X) has only k·1 and a line in degree t+1 on cohomology, and the Hochschild class used in the periodic quotient acts by a generator of this line. Then E_L(N,N) has only the scalar on cohomology, and N has infinite projective dimension, by the path calculation. Consequently the unit survives in S_L and we get

    H* S_L(N,N) / k·1 ≅ ⊕_{r≥1} H* I [rt].                            (4)

This is **additive**. Formula (4) alone does not determine the products of extra singular classes. In particular a single class of HᵃI gives an independent contribution in every degree a−t,a−2t,… . If dₙ denotes the dimension in degree n on the left then dₙ≥d_{n+t} and

    dₙ − d_{n+t} = dim H^{n+t} I.

All spaces in fixed degrees are finite-dimensional here by boundedness of X* and finite projective resolutions in each degree. Thus the total singular cohomology is either the scalar line or infinite-dimensional. The statement applies also after any number of syzygies, since they are shifts in the singularity category.

For example, when t=2 and the two circle generators survive, the extra singular classes on the join are the cokernel of localization. Each class there of degree a contributes in every degree a−1,a−3,… on N. A backward arrow of length m in the folded family gives a pair in degrees 2−m,3−m on the join. The two progressions interlace, giving one copy in every degree ≤2−m. This recovers the count in claim 120 without weights, and allows arbitrary products on the original inputs. The separate weight argument there still proves formality and determines the products in that family.

## Canonical consequences

Claims 30 and 137 provide the bimodule models. This strengthens the top-degree calculation of claims 119, 120 and 126 to a formula in every degree on a nonperfect join. In particular none of the prescribed nontrivial proper singular dg algebras of claim 127 can result directly from such an odd path construction, even after syzygies. Their separate realization step matters.
