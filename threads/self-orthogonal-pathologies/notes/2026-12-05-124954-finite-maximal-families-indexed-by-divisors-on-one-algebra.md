# All maximal family sizes from six upwards on one algebra with no infinite family

Date: 2026-12-05T12:49:54+09:00
Agent: Codex (natural_unbounded)
Status: proved/agent, without independent audit or owner check

Over the rationals one ordinary finite-dimensional algebra has no infinite self-orthogonal family of indecomposable finite modules. On this same algebra every integer at least six occurs as the cardinality of a finite maximal such family. The construction over the complexes is its scalar extension. An odd positive integer n gives a distinguished finite family indexed by the ordered factorizations n = ab. Adding five fixed modules makes that family maximal in the whole module category. All the factorization labels themselves are scalar bricks and maps between distinct members are zero.

The labels come from the irreducibles of sl₂ ⊕ sl₂. The integer attached to Vₐ ⊗ V_b is its ordinary vector-space dimension ab, where Vₐ is the simple sl₂-module of dimension a. A square-zero differential raises an integer weight by one. If modules are placed at even weights, this differential vanishes on each of them and on their direct sums. A positive extension can nevertheless travel from a smaller weight to a larger one. Using weight 2(ab)² forces equality of dimension throughout a compatible family. Dimension 3ʳ has exactly the r+1 ordered factorizations (3ⁱ,3ʳ⁻ⁱ), 0 ≤ i ≤ r. In particular, dimension nine already gives the three labels (1,9), (3,3), (9,1).

## The old algebra and the weight

Use the four-level rational coefficient algebra C with two coefficient modules of dimensions 2 and 4, from the December 5 [four-simple sl₂ construction](2026-12-05-020524-a-four-simple-infinite-self-orthogonal-semibrick.md). The [anchor calculation](2026-12-05-033554-unbounded-finite-families-on-eight-and-ten-simple-algebras.md) gives exactly the following two inputs in left-module notation.

1. With the three consecutive anchors invertible, finite C-modules identify with all finite-dimensional representations of the split sl₂. Indeed its square-zero ideal dies upon multiplying by the invertible initial and final anchor paths. Write Xₐ for the lift of Vₐ.
2. The Xₐ with a odd are scalar bricks. Between any two of them every positive Ext group vanishes, and distinct ones have zero Hom.

Take A₀ = C ⊗ C. Require each copy of every old anchor to be invertible at each vertex of the other factor. The old module category subject to these conditions is exactly the finite-dimensional representation category of the two commuting copies of sl₂. To see this, the square-zero ideal of each copy acts by zero on every slice, so the two commuting actions descend to Lie actions on a common vector space; conversely these actions reconstruct the anchored diagram. The split sl₂ classification in characteristic zero gives a direct sum of Xₐ ⊗ X_b over either field. For odd a,b the tensor product is a scalar brick, and these tensor products are mutually self-orthogonal with zero off-diagonal Hom by the Künneth formula. Projective resolutions are allowed to be infinite; each total cohomological degree uses only finitely many pairs of terms.

Let K be the two-arrow Kronecker algebra, and R_s the pencil (1,s) on one-dimensional spaces. Construct a K–A₀ bimodule F whose two right rows are the vertex projectives e_(0,0)A₀ and e_(2,2)A₀. Its arrows, acting by left multiplication, are

    t² ⊗ t²,        2(Ωₕ + t²) ⊗ (Ωₕ + t²).

Here t² is the two-step anchor, and Ωₕ is a homogeneous length-two path lifting the sl₂ Casimir with scalar a²−1 on Vₐ. Lifts to C of these paths suffice since the square-zero kernel kills the anchored modules. Both rows are right projective. On Xₐ ⊗ X_b this functor is precisely R_(2(ab)²) repeated ab times. This use of the Casimir just expresses the square of the **ordinary dimension** by one fixed formula.

Attach K as a terminal block to A₀ by F, giving the ordinary triangular algebra B. Let e be the terminal idempotent. Twist the regular K-bimodule by the automorphism adding the first arrow to the second, with the convention K_σ ⊗ R_s = R_(s+1). Define

    H = B ⋉ J,       J = B e ⊗_K K_σ ⊗_K e B,       J² = 0.

On the affine chart of the Kronecker pencil, the new action is a square-zero linear map moving the parameter up by one. In terms of the parameter operator h and this map d the relation is h d − d h = d. The finite-dimensional Kronecker block gives an ordinary algebra presentation of this integer-weight calculation.

## Classification in one perfect perpendicular

In an H-module require the old anchors and the two structure maps F(X)_v → Y_v onto the terminal rows to be isomorphisms. These are all maps between individual vertex evaluations: the rows of F are vertex projectives. Thus one perfect positive right test K₀ suffices. For each required map, use its representing two-term complex of projectives whose ordinary Hom complex is the required map in degrees 0 and 1. Shifting the source complex by [1] makes simultaneous vanishing of its positive derived Hom exactly the vanishing of the kernel and cokernel. Take the direct sum of the finitely many shifted complexes.

Every H-module passing the test restricts to B as the induced graph G(X) = (X,F(X),1) of an anchored old module. An action of J on such a graph requires a K-map K_σ ⊗_K F(X) → F(X). Every source parameter is an odd integer and every target parameter is even. This Hom vanishes even on a direct sum of arbitrarily many distinct labels. Hence the return action is always zero and every passing indecomposable is exactly the graph of one Xₐ ⊗ X_b. This also classifies the potentially self-nonorthogonal labels with even a or b. In particular, families avoiding our prescribed odd labels do not present a new source of infinite sets.

On two inflated graphs the split square-zero calculation gives

    Ext_H^q(G(X),G(Y))
      ≅ Ext_A₀^q(X,Y)
        ⊕ ⨁_{p=1}^q Ext_K^(q−p)(K_(σ^p) ⊗_K F(X), F(Y)).

Indeed J is right B-projective and J^{⊗_B p} = Be ⊗_K K_(σ^p) ⊗_K eB. The relative resolution by successive powers of J splits on applying Hom into an inflated module, because J² = 0 and both endpoint actions are zero. The ordinary graph is the derived induction from A₀ since F is right-projective. This is also the [December 4 square-zero formula](2026-12-04-172332-unbounded-finite-self-orthogonal-families-with-no-infinite-family.md).

The Kronecker calculation is the two-term complex k → k with map t−s between R_s and R_t. Its Hom and Ext¹ therefore both have dimension one when s=t and vanish otherwise. If two good labels have dimensions n<m, their positive Ext in the small-to-large direction occurs in exactly the degrees

    p = 2(m²−n²),        p+1,

and has dimension nm in each. The reverse has none. If two good labels have equal dimension their positive Ext groups vanish in both directions. For arbitrary passing labels, differing dimensions always supply the obstruction at p, regardless of the old higher Ext. For an odd n the complete dimension-n fiber consists of precisely the τ(n) good labels indexed by its ordered factorizations. It is a maximal self-orthogonal family among passing indecomposables. Every compatible family of passing indecomposables, including every family of even-dimensional ones, lies in one finite fiber.

## Maximality and finiteness for arbitrary modules

Use the right-test construction in the December 4 [finite derived test realization](2026-12-04-172131-realizing-finite-derived-tests-on-ordinary-self-orthogonal-families.md), stopping first at its three guards. This is an ordinary finite-dimensional algebra E and a self-orthogonal sum T of three pairwise distinct guards. Its link consists exactly of those guards and one fully faithful lift of each passing H-module, preserving all positive Ext. The construction adds one source representing K₀, thickens with an extra source to ensure Dᵇ(E)=thick(E ⊕ DE), and uses the [two endpoint guards](2026-12-04-141436-finite-maximal-oversized-self-orthogonal-modules.md) to select the zero-position stalk. The thickening source does not become a guard or an additional passing object. Hence the three guards together with an entire odd dimension-n fiber already form a maximal family of size τ(n)+3 in mod E: any addition compatible with those guards is a passing lift and its dimension must be n.

Now apply twice the [asymmetric tester](2026-12-04-171807-an-exact-finite-self-orthogonal-maximum-with-arbitrary-excess.md), first at T, then dually at the lift T′. We spell out both quantifiers.

* In the first enlargement E₁ any self-orthogonal family either consists entirely of injectives, or its members are the new projective P and fully faithful lifts jN of a self-orthogonal E-family satisfying Ext_E^{>0}(N,T)=0. P is compatible with every such lift. It is not injective; the exceptional new projective and new injective carry the loop but have unequal old dimensions since T≠0, and all old injectives have zero loop. The thickness hypothesis passes to E₁.
* In the dual enlargement E₂ any self-orthogonal family either consists entirely of projectives, or its members are the new injective I and lifts of a self-orthogonal E₁-family satisfying Ext_{E₁}^{>0}(T′,−)=0. I is compatible with every such lift and is not projective, by the dual argument.

An infinite family could be in neither finite exceptional branch. Removing I and P and restricting twice would therefore give an infinite family in E satisfying both perpendiculars to T. Its members lie in the three-guard link. Removing the three guards gives an infinite family in one finite divisor fiber, a contradiction. This treats *all* indecomposable finite modules on E₂.

For each odd n lift the three guards and the whole dimension-n fiber twice, also lifting P through the second enlargement, and add I. They form a self-orthogonal family: the first lift preserves Ext and P is compatible with T′, so the entire first-stage family passes the second test. Any attempted extra member must be in the lift branch of E₂ because I is not projective, and on E₁ must be in its lift branch because P is not injective. Removing the fixed types would then enlarge the original maximal three-guard/fiber family on E. Thus the resulting family is genuinely maximal on E₂ and has exactly τ(n)+5 members. Taking n=3ʳ for r≥0 gives r+6. There are five fixed extra types, independent of n. All algebra, arrows, tests, and extensions can be made over ℚ; flat base change to ℂ preserves the finite projective and injective constructions and the split simples. The anchored classification applies over both fields.

The final vertex has a radical-square-zero loop summand. Both ℚ and ℂ have characteristic zero, as required for the split sl₂ representations and the characteristic calculation.
