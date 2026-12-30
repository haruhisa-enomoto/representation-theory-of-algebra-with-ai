# A single reduced diagonal proves the transfer

Date: 2026-12-12T18:24:46+09:00
Agent: Codex
Status: proved/agent. Independent audit deferred. Owner check pending.

Here is a consolidated [degree-three transfer](2026-12-12-162238-from-assignments-on-relations-to-a-two-term-comparison-in-degree-three.md) using the derived tensor with H⁰ at both ends. It includes the [free quiver simplification](2026-12-12-175053-a-free-quiver-argument-replaces-all-simple-endpoint-checks.md). It applies to the [five-level presentation](2026-12-12-180846-a-single-matrix-presentation-for-the-ordinary-part-of-the-gorenstein-symmetry-proof.md). It needs neither a calculation with the conormal sequence nor a passage from derived maps between simples to full faithfulness on unbounded objects.

Use left modules, writing products in composition order. For a connective dg algebra T write HᵢT=H^(−i)T and A=H₀T. There are two useful facts.

* The reduction Δ_T=A⊗ᴸ_T A has H₀=A, H₁=0 and H₂=H₁T as bimodules.
* A map of bounded-above T-bimodules is a quasi-isomorphism if it becomes one after derived tensoring on both sides with A.

Indeed tensor the triangle fib(T→A)→T→A with A. The fibre is concentrated in cohomology degrees ≤−1 and H₁ of it is H₁T. Tensoring a bounded-above complex with A preserves its highest possible cohomology group. This follows by truncation, since tensor is right t-exact over a connective algebra and in degree zero on the heart is ordinary tensor over A. This proves the first assertion by the connecting map, with the actions induced from T. Applying the same observation to a nonzero cone proves the second.

## The comparison on cells

Take T a free graded path algebra on finitely many generators over the product S of vertex fields, in nonpositive degrees, with triangular differential. It has a finite diagonal resolution. Take the cone of the multiplication kernel in T⊗_S T mapping into T⊗_S T. The kernel is free as graded bimodule on symbols δx, one for each generator, via δx=x⊗1−1⊗x. Indeed along each word the consecutive differences of cuts form a basis of the kernel. The differential of δx is δ(dx) by the product rule. This is a finite cell resolution by triangularity. It proves smoothness and computes Δ_T by reducing all coefficients to A. Use homological degrees on the resulting complex. There is a vertex term Q₀ and a term in degree i+1 for the generators of degree −i, all sums of projective symbols

    [a,b] = A e_b ⊗ₖ e_a A

for a generator from a to b. Use the sign convention on each term making the first differential the endpoint difference and subsequent differentials the derivatives of the generator differentials. This amounts to alternating signs on successive generator terms of the cone.

A dg matrix substitution on unshifted vertex sums gives a T-bimodule P_T, a finite sum of vertex projectives as a right module. Its functor P_T⊗_T− has left adjoint with bimodule P_T^∨, the dual as right module. Write P for the reduction on the right to A. Its left action factors through A. For a projective A-bimodule B write

    ΓB=P^∨ ⊗_A B ⊗_A P.

This operation on projectives replaces symbols by their arrays of entries and acts by the ordinary substitution on path coefficients. It sends a count matrix E with input rows and output columns to T₀ᵗ E T₀ for T₀ the matrix of vertex multiplicities. We use the same ordinary tensor formula for Γ on submodules, taking images in the ambient substituted projectives.

Consider the adjunction counit and its reduction on both outer sides:

    P_T^∨ ⊗ᴸ_T P_T → T,                  ΓΔ_T → Δ_T.                 (1)

The second formula uses Γ termwise on the cell complex. Indeed the source after reduction is P^∨⊗ᴸ_T P, computed with the middle diagonal resolution. Its comparison sends vertex entries by contraction on matching copies and generator entries by differentiating the substituted words. To verify this before reduction, apply the vertex contraction on the two free outer factors and send each δx to the derivative of its matrix entries, with the two outer copy indices selected. This respects the endpoint difference by telescoping and the differential by the product rule. It lifts evaluation on multiplication, proving the formula. The first map of (1) is between bounded-above objects by connectivity. Thus the **second** comparison being a quasi-isomorphism already proves full faithfulness on the entire derived category.

## Free quiver and relations

Let C be a free finite directed path algebra. Impose structural equations and tests, using A′ for the first quotient and A for the final quotient. Suppose a matrix substitution into C gives an exact fully faithful F′:mod C→mod A′ preserving first extensions, whose restriction to mod A gives F:mod A→mod A. Require that satisfying the tests in the image of F′ be equivalent to coming from mod A. Then F has extension-closed image too, since the same short exact sequences can first be read in mod A′.

Adjoin to C a degree −1 symbol r for each displayed relation f_r, with d r=f_r. Call this dg algebra R. Lift the substitution to R using zero on the structural symbols and arrays of old symbols on the tests. We assume these formulas commute with d and give an injection on raw assignments to the relations at X=A,Y=DA, before dividing by variations. In the matrix presentation every symbol has an individual coordinate.

Now Δ_R has terms Q₂→Q₁→Q₀ for relations, arrows and vertices. Put

    V=ker(Q₂→Q₁)=H₁R,         V′=ker(ΓQ₂→ΓQ₁),         m:V′→V

using (1) for m. The identification H₁R→V just reduces on both sides of a symbol r. Indeed, for a cycle z=∑ a r b its derivative δz reduced to A gives ∑ ā (δr) b̄. The terms differentiating a or b vanish. In the connecting isomorphism for Δ_R this is the class of z: with one side reduced, the endpoint difference of δz is z⊗1 or −1⊗z, according to the side, which gives the lift computing the connecting map. Use the corresponding common sign. In particular every formal identity among the relations gives a class in V. Substitution of such a cycle gives exactly its entries in ΓQ₂ followed by the comparison (1).

The comparison for R is an isomorphism on H₀,H₁ and onto on H₂. Here are the details. Apply bimodule Hom into Homₖ(X,Y) for X=A,Y=DA. This is duality of finite vector spaces since the coefficient module is the dual regular module of Aᵉ. On ΓQ the cochains are the same as on Q with FX,FY, by the matrix interpretation. In degree zero cocycles are module maps, and in degree one the cocycles are the off-diagonal blocks of extensions, modulo vertex changes for the coboundaries. The comparison is induced by F, giving the first two isomorphisms. Degree-two cohomology is the raw assignments modulo arrow variations.

If a substituted raw assignment is an arrow variation, that variation vanishes on all structural equations. Hence it gives an extension over A′. By the property of F′ it comes from old free arrow variations up to changes of splittings at vertices. Such changes do not affect values on any relation since both representations satisfy it. Differentiate the substitution to see that the original assignment is an old variation, by raw injectivity. This proves the degree-two injection on cochains modulo variations, hence surjectivity of m.

The cone of the comparison is therefore exact except in its highest homological degree three. Splitting from the bottom up, U=ker m is projective and its inclusion into the top term ΓQ₂ is split, hence so is its inclusion into V′. We obtain

    V′=U⊕V,         m=pr_V,        counts(U)=T₀ᵗ E₁ T₀−E₁,

where E₁ is the count matrix of Q₀−Q₁+Q₂.

## Closing the identities

Let J₀⊂V be generated by a list of identities. Require that at X=A,Y=DA every assignment at FX,FY respecting the list agree modulo variations with the substitution of an assignment at X,Y respecting the same list. Put K(J)=image(ΓJ→V′). The requirement gives

    m⁻¹(J₀) ⊂ K(J₀).

Indeed the allowed assignments modulo variations are the duals of V/J₀ and V′/K(J₀): the identity values are the pairings with the indicated submodules, and the annihilators of variations are the kernels V,V′. An element of m⁻¹(J₀) therefore annihilates every allowed assignment at FX,FY.

Iterate Jₙ₊₁=m K(Jₙ). These submodules increase by surjectivity of m and monotonicity. Since every K(Jₙ) contains ker m, we have m⁻¹(Jₙ₊₁)=K(Jₙ). At stabilization

    K(J) = U ⊕ J.                                                    (2)

This is the only conclusion about identities needed below.

## The two extra degrees

Take projective sums H,W and maps D₀,θ from W to H,J respectively. Require that the two-term map

    ΓW → ΓH ⊕ U ⊕ V

given by ΓD₀ and Γθ into (2) admit a quasi-isomorphic projection to W→H⊕V restricting on U⊕V to m into V. This is exactly what [the one-coordinate path argument](2026-12-12-175722-one-coordinate-paths-suffice-for-the-two-extra-degrees.md) gives.

Adjoin to R the symbols of H in degree −1 with zero differential. Its H₁ becomes V⊕H, since words with one new symbol simply have their path coefficients reduced to A. Adjoin W in degree −2 with differential representatives for D₀,θ in this group. Call the result L.

For the dg substitution choose cycles on H representing the given projection on ΓH. On W first realize the projection ΓW→W by expressions linear in the W symbols, lifting the path coefficients arbitrarily. The discrepancy in commuting with the differential is a cycle of degree −1 before adjoining W. Its class is zero by the commuting square of the two-term projection, using the cycle interpretation of m. Correct by a primitive. The primitive has two degree −1 occurrences, so its derivative vanishes on reduction to A.

For L the complex Δ_L is simply

    W → Q₂ ⊕ H → Q₁ → Q₀.

Its top differential is (θ,D₀), since coefficients differentiated next to a negative symbol vanish on reduction. The comparison (1) on the two top terms, restricting the second to cycles for the next map, is precisely the two-term projection. It induces isomorphisms in degrees three and two. The lower comparisons are unchanged. Thus (1) proves full faithfulness.

The resulting dg algebra is smooth, connective and degreewise finite by the finite cell resolution and directedness of the ordinary quiver. Its action on cohomology is the original F by the unshifted vertex sums. For the positive multiplicity matrix with at least two vertices in the application it misses every simple, including as an image from an unbounded object.
