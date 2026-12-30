# Invariant polynomials and a fully faithful embedding in a singularity category

Date: 2026-12-06T12:11:24+09:00
Agent: Codex
Status: proved/agent. Independent audit and owner check are outstanding.

Over the complex numbers there is a fixed finite-dimensional ordinary algebra H and a finite module Z for which the two natural maps

    ℂ → RHom_H(Z,Z) → RHom_sg(H)(Z,Z)

are equivalences. The second target is the enhanced quotient of the bounded derived category by the perfect complexes. In particular Z has infinite projective dimension, and its singular endomorphisms in every nonzero degree, of either sign, vanish. For every finite-dimensional complex algebra R, the exact functor X↦X⊗Z gives fully faithful functors from Dᵇ(mod R) both into Dᵇ(mod(R⊗H)) and into its singularity category. One may arrange that every nonzero module in the image has infinite projective and injective dimension. In this construction the positive Ext from Z to the regular module is unbounded. Thus the two scalar endomorphism conditions arise independently of a bound on regular Ext.

The input consists of an exterior algebra, a monodromy representation, and a finite manifold with a known local-coefficient calculation. The reason for scalar endomorphisms is a vanishing of invariant polynomials and of their determinant-twisted duals. Varying the representation also produces examples with exactly one additional negative singular degree.

## How coefficients enter the regular evaluation

Use cohomological indexing, so k[s] lies in degree −s. For an algebra or a dg category A with finitely many objects, put

    O_A(M,N) = RHom_A(M,N),        F_A(M,N) = RHom_A(M,A) ⊗ᴸ_A N.

The triangle F_A→O_A→S_A computes the singular mapping complex S_A between proper modules. The map inserts a factorization through the regular module and all its higher bar terms. In particular F_A is the fiber of the actual ordinary-to-singular comparison.

Here is an operation that can be used with other coefficient calculations. Let P be the finite face poset of a connected space X. Let Bₚ be a coherent diagram of proper connective dg categories on P whose transitions are equivalences, and let U be a proper heart section carried equivalently along all transitions. A homomorphism π₁X→G makes every rational representation of a complex reductive group G a local coefficient system on X. Write Oₚ and Fₚ for O and F calculated on Uₚ twice. Suppose that for each finite-dimensional rational G-representation T one knows the sections

    RΓ(X; Oₚ⊗T),                 RΓ(X; Fₚ⊗T).

In particular assume that these have cohomology Tᴳ in sole degrees 0 and h respectively, allowing Tᴳ=0. Let C be another proper connective category with a strict G-action and an equivariant proper heart object Z₀. Twist the constant system with fiber C by π₁X→G, take its pointwise tensor with Bₚ, and let Q be the Grothendieck category of the resulting diagram. It has a proper heart section M=U⊗Z₀. For self-maps its ordinary and singular comparisons are determined by

    O_Q(M,M) ≃ RΓ(X; Oₚ ⊗ O_C(Z₀,Z₀)),
    F_Q(M,M) ≃ RΓ(X; Fₚ ⊗ F_C(Z₀,Z₀)).

Twisting the second input by a representation twists these formulas by the same coefficient. For two twists by W,W′ the extra coefficient is W*⊗W′.

Indeed ordinary and singular maps are each calculated by the finite complex over strict chains in P, applied to the pointwise maps. Taking fibers commutes with this finite totalization. The regular evaluation on external products is the tensor of the two regular evaluations. For proper connective algebras and heart modules here, compute ordinary Hom and regular duals using bounded-above semifree resolutions with finitely many generators in each degree and finite-amplitude targets. Such resolutions exist by taking finite generating sets of the remaining top cohomology successively. Equivalently truncate the targets to their finite cohomological ranges for the external Hom comparison, using the connective module t-structure and finite truncation triangles. For heart targets the top-to-bottom degree filtration has finite contributions to Hom in each fixed degree. The two-sided derived tensor then commutes with the external product by its bar resolution. These identifications are natural for equivalences of patches, including coherent equivalences, so they identify the local system of fibers with the indicated external tensor. All transition equivalences preserve perfect and proper objects. This proves the formulas by finite descent. [Singular descent](2026-12-06-114618-singular-maps-by-descent-and-the-punctured-space-of-path-variables.md) · [Tensor evaluation](2026-12-06-114929-preserving-all-extensions-while-forcing-infinite-homological-dimensions.md)

For a complex of rational G-representations which equivariantly splits into its cohomology representations, sections in the preceding formulas take its trivial constituents in each degree, shifting the second answer up by h. This also holds for a direct sum of infinitely many shifted finite constituents. Tensor over a field commutes with direct sums, and the finite complex over strict chains commutes with them even for unbounded coefficients. The finite-dimensionality hypotheses apply to the local dg algebras and heart objects, not to the cohomology of their mapping complexes.

## The exterior algebra and its terminal object

Place a nonzero representation E in a single negative odd degree −a, with a≥1, put L=ΛE and set V=E*. Let q=a+1 and t=a dim E. Adjoin a terminal scalar object * to the one-object dg category L, with maps from the old object to * equal to k via the augmentation. Denote this two-object category by C. Let Z₀ take value k at both objects and send the basic arrow to the identity. All the data are equivariant. Then O_C(Z₀,Z₀)≃k, and the graded representations H*(F_C(Z₀,Z₀)) are

    Symʲ V                         in degree qj+1,       j≥1,
    det(E) ⊗ (Symʲ V)*            in degree −t−qj,      j≥0,

with no others. The equivariant complex can be taken as the direct sum of these shifted representations.

To see the ordinary assertion, derived maps of sections of the arrow L→k are the fiber of the difference between the two endpoint maps to RHom_k(k⊗ᴸ_L k,k). On Z₀ the endpoint terms are RHom_L(k,k) and k. The first map to the comparison term is the tensor–Hom adjunction isomorphism. Scalar identities therefore identify the fiber with k. In the singular category restriction to the old object is an equivalence. Projection of (N,W) to (N,0) has perfect kernel (0,W) for every proper pair. Restriction preserves perfects on representables, and extension by zero does too, because (L,0) is the cone of the inclusion of the scalar projective into the old representable (L,k). These constructions are equivariant and commute with the map from ordinary Hom.

The Koszul resolution of k over the exterior algebra gives RHom_L(k,k) with polynomial cohomology Sym(V) in generating degree q and k⊗ᴸ_L k with the degreewise dual coalgebra in nonpositive degrees. The resolution is the divided-power coalgebra on E shifted into homological degree q with differential induced by contraction and multiplication by E. It and its augmentation are equivariant. The top exterior pairing gives RHom_L(k,L)≃det(E)[t] as an equivariant right module, also seen by inclusion of the top socle in the dual Koszul resolution. The source of its evaluation on k is in degrees ≤−t, and the target in degrees ≥0. The comparison is zero in the equivariant derived category by these bounds. Its cofiber is S_L(k,k), with polynomial part in degrees qj and dual part in degrees −t−qj−1. The map k→S_L induced from Z₀ is inclusion of the scalar unit. Taking the fiber deletes this unit and gives the displayed degrees. All the complexes in this calculation have models in rational G-representations, from the equivariant Koszul resolution and the exterior pairing. Complete reducibility in characteristic zero splits these complexes. Thus passing to the discrete holonomy group retains the needed equivariant splitting. [The finite-group version and Frobenius calculation](2026-12-06-115528-prescribing-the-dualizing-comparison-by-maps-of-finite-spaces.md)

It follows that the total section M has scalar ordinary self-maps. Its regular-evaluation fiber consists of the invariant subspaces of the two displayed families in degrees increased by h. In particular it is zero if

    (Symʲ V)ᴳ = 0 for j>0,       (det(E) ⊗ (Symʲ V)*)ᴳ = 0 for j≥0.

The same calculation works for several odd generating degrees, with the graded symmetric algebra on the dual generators in degrees aᵢ+1 and t=Σ aᵢ dim Eᵢ. For a nonzero V with only one odd generating degree, any positive polynomial invariant has nonzero arbitrarily high powers, so the first family gives unbounded positive singular self-maps. No bound on h can remove them. This supplies both a construction rule and a test that excludes many choices of coefficients.

## A source of the invariant functor

Work over ℂ. Choose a closed oriented hyperbolic rational homology three-sphere X₁ and a spin lift of its holonomy to SL₂(ℂ). Let X₂=L(4,1) be the three-dimensional lens space with fundamental group C₄. Collapse the complement of an oriented ball in each manifold to get degree-one maps to S³. Take X=X₁×X₂ and the product map f:X→S³×S³. Let Y be its homotopy fiber. The product homomorphism π₁X→G=SL₂(ℂ)×C₄ defines the coefficient systems.

For every finite rational G-representation T,

    H*(Y;T) = Tᴳ in degree zero,       H_*(Y;T) = Tᴳ in degree zero.

On X₁, all positive symmetric powers of the standard holonomy are acyclic by the closed-manifold vanishing theorem and duality. On X₂, the fourfold cover is S³ and C₄ acts trivially on its scalar cohomology by orientation. Thus the two collapse maps are rational cohomology equivalences for the constant coefficient, and the other irreducibles have zero cohomology on the corresponding factor. Passing to the homotopy fiber preserves this assertion. For example, the odd-sphere path model adjoins a polynomial variable u of degree two with du the pulled-back orientation class; for the constants this is the contractible path model up to cohomology, and for the acyclic coefficients its filtration gives zero. This filtration converges in each degree because u has positive degree. Künneth and complete reducibility handle all products of coefficients, and duality over the field gives the homological assertion by applying the same argument to T*. [Menal-Ferrer–Porti, Theorem 0.1](https://arxiv.org/abs/1001.2242v2) · [The coefficient comparison for a path fiber](2026-12-06-112408-relative-cochains-and-orthogonality-for-reductive-local-systems.md#the-first-failure-and-examples)

Use the path categories of Y over the closed simplices of X as Bₚ. Their loop homology is exterior on two degree-one generators, so these patches are proper. With the constant section their ordinary sections are C*(Y;T). The costar and fiber dualities identify the regular-evaluation sections with C_*(Y;T)[−4]. Indeed the closed oriented manifold dimension is six, the top homological degree of the double-loop algebra is two, and both orientation lines are trivial. Thus the hypotheses of the operation hold with h=4. Omitting the lens factor yields the same hypotheses for SL₂ alone with h=2. [Costar calculation with local coefficients](2026-12-06-113205-a-dualizing-module-for-singular-maps-between-local-systems.md#the-contribution-from-a-face-and-its-link)

## Eliminating all additional singular maps

Take V=ℂ²⊗χ, with χ a faithful character of C₄, and choose a=1. The restriction of Symʲ V to SL₂ is nontrivial irreducible for every j>0. Its dual has the same property. At j=0 on the dual side the determinant of E=V* is χ⁻², the nontrivial character of order two. Consequently both invariant families vanish. We obtain F_Q(M,M)=0, so the canonical ordinary-to-singular map is an equivalence. Its target contains the identity. Scalar shortening of the proper connective Q gives an ordinary finite-dimensional H and a finite heart module Z. The exact derived embedding preserves the ordinary and singular maps and commutes with the comparisons, hence F_H(Z,Z)=0 as well. [Ordinary realization](2026-12-06-105455-finite-ordinary-algebras-for-local-systems-on-homotopy-colimits-and-fibers.md) · [Preservation in the singular quotient](2026-12-06-110355-simultaneous-hochschild-transgressions-and-the-residue-of-a-punctured-affine-space.md#the-residue)

For comparison, omit X₂ and take V to be the standard SL₂ representation, with a any positive odd integer. Only the determinant at j=0 survives and h=2. Thus F_Q(M,M) is k in degree 2−2a. Its evaluation into k is zero. For a>1 this follows by degree. For a=1, M is nonperfect: restriction to one patch preserves perfects, evaluation on the old exterior-algebra vertex preserves perfects, and further restriction along L→Bₚ⊗L at a one-object loop model takes a representable to a perfect L-module because Bₚ is proper over k. The restriction of the mark is the augmentation of L, of infinite projective dimension by its Koszul resolution. Its singular identity survives, so the image of the degree-zero evaluation into k is zero. We obtain scalar singular groups in degrees 0 and 1−2a, with all other groups zero. The singular endomorphism algebra is formal by degree and strict unitality.

The regular target answers a different question already in each patch. Write P_* for the terminal projective of C. Then RHom_C(Z₀,P_*) is the fiber of k→RHom_L(k,k). In particular it has Symʲ V in degree qj+1 for every j≥1. A total projective from a face and that terminal vertex is supported on the upper set of cofaces. The Hom from M into it is the local Hom tensor the cohomology of the pair (X,costar of the face), by the finite strict-chain calculation. Local tensor with the path regular column shifts degree by minus the top degree of the exterior double-loop algebra. The relative cohomology shifts back by dim X. This is a column calculation over a contractible upper set, so it sees the entire Symʲ V. It proves unbounded positive regular Ext in both constructions. Positive regular Ext in old columns survives scalar shortening as in the costar calculation cited above.

Finally let R be any finite-dimensional complex algebra. On two bounded complexes X′,Y′ of finite R-modules the regular-evaluation fiber for X′⊗Z,Y′⊗Z equals F_R(X′,Y′)⊗F_H(Z,Z)=0. Ordinary Hom is RHom_R(X′,Y′) by Künneth. These equivalences are induced by the actual external tensor functor and quotient, so they preserve all compositions. To force infinite injective dimension as well, replace H by H⊗Hᵒᵖ and Z by Z⊗D_kZ. Ordinary self-Hom remains k, the regular-evaluation fiber remains zero by the first factor, and restriction to Hᵒᵖ exhibits copies of the dual of a module of infinite projective dimension. Restriction preserves injectives because the ambient algebra is free on the relevant side. This proves all assertions about the universal functor. [External tensor and injective dimension](2026-12-06-114929-preserving-all-extensions-while-forcing-infinite-homological-dimensions.md)
