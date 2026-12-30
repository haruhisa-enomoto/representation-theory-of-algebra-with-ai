# Small resolutions with identical comparison groups and different cup products

Date: 2026-12-06T18:27:28+09:00
Agent: Codex /root/natural_operations
Status: proved/agent

The additive and multiplicative questions for a singular comparison of sheaves can have different answers. The two small resolutions of the projective three-dimensional quadric cone give ordinary finite algebras in which the comparison groups and regular columns agree, while the graded ring maps differ. The geometry of the example is due to Goresky and MacPherson.

Let f:X→Y be a proper map which is a homeomorphism off a closed subset i:S→Y, and suppose its derived direct image and chosen finite coefficients are constructible. Denote the map over S by π:f⁻¹S→S and set L=cofib(k_S→Rπ_*k). Work over any field. Proper base change and the open–closed triangle give W=cofib(k_Y→Rf_*k)=i_*L. For any bounded constructible pair F,G, the cone of the ordinary-to-singular graph comparison is therefore

    RHom_S(i*F,i*G⊗L).

If S is a closed manifold of dimension d and π is a topological fiber bundle with finite-type fiber, L is a complex of local systems, and the distinguished source regular column of the previous note at y∈S is F_y^∨⊗L_y⊗or_S,y^∨[−d−1]. The corresponding distinguished columns off S vanish. Here the assertion about L means locally constant as an object in the derived sheaf category, with its global twisting retained.

For S a finite set of isolated points the whole cone reduces to

    ⊕_{v∈S} F_v^∨ ⊗ G_v ⊗ C̃*(f⁻¹(v);k).

Comparison is an isomorphism on a pair exactly when, at each exceptional point with nonzero reduced fiber cohomology, at least one of F_v and G_v is acyclic. Over a field nonzero bounded finite complexes have nonzero tensor product. Taking self-pairs shows that the largest full thick subcategory on which this comparison is fully faithful consists of objects with zero stalks at all such points. On a triangulation having every exceptional point as a vertex, all the source regular columns vanish except possibly at these vertices, and their complexes are F_v^∨⊗C̃*(f⁻¹(v);k)[−1]. Indeed P_σ(v)=0 except for σ=v, and mapping into a point-supported target uses the ordinary stalk–pushforward adjunction. These statements hold at the original triangulation level for isolated exceptional points.

If f is a small resolution of a connected compact irreducible complex variety, its source is smooth and the unit-marked complex Rf_*k is the unshifted middle intersection complex IC⁰_Y, chosen to restrict to k in degree zero on the smooth open part. This is the small-map theorem. The unit k_Y→IC⁰_Y is unique with the normalization that it is the identity on the smooth open part: its degree-zero Hom is H⁰(X;k)=k. Consequently the scalar ordinary-to-singular comparison for the graph realizes the canonical map H*(Y;k)→IH*(Y;k). Two such resolutions have equivalent comparison bifunctors valued in complexes, naturally for maps of ordinary coefficients, as well as identical source regular diagrams. This assertion uses only the unit-marked underlying complex. Internal composition in the singular Hom bifunctor uses the multiplication Rf_*k⊗Rf_*k→Rf_*k obtained from the source, as one sees by the adjunction and projection formula. [Goresky–MacPherson, *Intersection Homology II*, §6.2, pp. 120–121, small maps and resolutions](https://www.math.purdue.edu/~arapura/otherpapers/goresky_macph.pdf#page=45) · [Local Verdier columns and carrier realization](2026-12-06-182728-how-verdier-duality-determines-the-regular-columns-of-a-constructible-sheaf.md)

## The two rulings of a projective quadric cone

Take the complex projective threefold

    Y = { [A:z] ∈ P(Mat₂(ℂ)⊕ℂ) | det(A)=0 }.

Its singular point is v=[0:1]. It is the cone over the Segre surface P¹×P¹. In the first resolution f₊ remember the image line of A in ℂ², and in f₋ use the image line of the transpose. In either case impose containment in the chosen line even at A=0. Both incidence varieties are smooth P²-bundles over P¹: at a fixed image line H the fiber is the space of lines in H⊕H⊕ℂ. Hence the vector bundle is O(−1)⊕O(−1)⊕O and the projectivization parametrizes lines. Each incidence map is an isomorphism off v and its fiber at v is P¹. Since the missing point has complex codimension three and the fiber dimension is one, each map is small. These are precisely the two small resolutions of the Schubert divisor in Gr₂(ℂ⁴) in Goresky–MacPherson's first example, via the Plücker embedding. They already showed that the canonical intersection-homology identification fails to preserve the ring. The calculation below gives the obstruction to **any** graded algebra isomorphism over H*(Y;k) and applies to every coefficient field. [Goresky–MacPherson, *Problems and Bibliography on Intersection Homology*, §IX.A, Example 1, pp. 221–222](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/borel.pdf#page=229)

For either resolution W=i_*k[−2]. Ordinary H²(Y;k)→IH²(Y;k) is an inclusion of a line in a plane, with all other degrees isomorphic. Indeed the P²-bundle has Betti numbers 1,2,2,1 in degrees 0,2,4,6 and zero otherwise; the map H²(X;k)→H²(P¹;k) is onto because the base class restricts to its generator on the exceptional section. The triangle k_Y→Rf_*k_X→i_*k[−2] now gives the assertions and zero odd cohomology of Y. Equivalently, topologically Y is obtained from X by collapsing the exceptional section.

For the constant module F=k the sole source regular group is k in degree three at v. For the unshifted bounded intersection-complex mark F=IC⁰_Y, its stalk at v is k⊕k[−2]. Its source regular column is k in degrees one and three, and its self-comparison cone has dimensions 1,2,1 in degrees zero, two, four. These are statements in derived categories of ordinary finite algebras; the constant mark is an ordinary module. The intersection complex is a bounded complex and the graph realization alone need not put it in the ordinary module heart. Equality of the source regular diagram with the full regular response uses the ARC:171 regular-orthogonal auxiliary coefficient, available in characteristic zero. The additive formulas and multiplicative distinction are valid over every coefficient field.

Let h be the pullback of the hyperplane class on Y in both resolutions. Let a (respectively b) be the pullback of the positive generator of H²(P¹;k) from the image-line base of f₊ (respectively f₋). The projective bundle formula gives

    H*(X₊;k) = k[a,h]/(a²,h³−2ah²),
    H*(X₋;k) = k[b,h]/(b²,h³−2bh²).

The generators have degree two. The top integrals of ah² and bh² are one, by integration on the base and on the fiber. The two abstract rings are isomorphic by interchanging rulings. The two maps from H*(Y;k) cannot be identified by such an isomorphism.

To see this last assertion, take the planes D_u,D_v on Y obtained by fixing respectively the image line of A and the image line of its transpose. In X₊ their strict transforms have divisor classes a and h−a. The first is a fiber of the P²-bundle. For the second one linear combination of the two image-line-valued column coordinates is zero, a section of O(1)⊗O_{P¹}(−1), where the first factor is the relative tautological dual. In X₋ their divisor classes are h−b and b in the same order. The strict transforms are degree-one over the respective planes, so their fundamental classes push forward to [D_u] and [D_v] for both resolutions.

The comparison in degree four on ordinary cohomology is an isomorphism. Let γ be the ordinary class whose pullback to X₊ is ah. Its pairings with D_u and D_v are respectively 0 and 1, using a²=0 and ∫ah²=1. In X₋ write its pullback as x h²+y bh. Pairing with D_v gives x=1, and pairing with D_u gives x+y=0 since ∫h³=2 and ∫bh²=1. Therefore f₋*γ=h²−bh. The calculation used only the integral complex orientations, so it remains valid after reduction to k, also in characteristic two.

If a graded algebra isomorphism Φ satisfies Φ f₊*=f₋*, it fixes h and it sends ah to h²−bh. Multiplication by h from degree two to degree four in X₋ is an isomorphism with the respective bases h,b and h²,bh. Hence Φ(a)=h−b. Yet a²=0 and (h−b)²=h²−2bh is nonzero even in characteristic two, as h²,bh are independent. This rules out Φ over H*(Y;k). In the graph realizations the scalar singular endomorphism algebra has exactly the cup product on the corresponding X; the scalar ordinary ring and its map are those of Y. Thus equivalent additive comparison data and identical regular columns can coexist with different multiplications over the same ordinary ring. The missing input is the algebra structure on the proper direct image, which is additional to the underlying intersection complex and its unit.
