# From a map to the finite sphere to a Koszul complex, before periodicization

Date: 2026-12-16T19:00:36+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

Let D=L_ℝ/L be a torus, L free abelian of finite rank d, and f:D→S³. Write a=f*[S³]∈Λ³(L*). For the [finite sphere Q](2026-12-16-182712-the-two-verdier-quotients-of-the-finite-three-sphere.md) and X_f of [the fibre calculation](2026-12-16-182844-the-ordinary-and-singular-cohomology-of-a-map-into-the-parameter-sphere.md), the **polynomial** complex of maps into a point after inverting the category arrows is quasi-isomorphic over R=k[u] to

    ( E[u],    A(ua)∧− ),      A(ua)=Σ_{j≥1} uʲ a^{∘j},                    (1)

where |u|=−2, E is the exterior algebra on Hom(L,k) and the powers are the signed tree insertions. Here k is ℤ or any scalar extension of the free data. In particular inverting u gives the formula for singular maps over fields, while tensoring with k[u,u⁻¹]/u k[u] gives the formula for **ordinary maps** into the inflated constant line. Over fields and ℤ these last groups compute cohomology of the actual homotopy fibre. This gives the full polynomial calculation in the construction of [the infinite family](2026-12-16-181957-the-infinite-exceptional-family-has-exact-period-two-at-infinity.md) by using one projective coefficient there.

The main observation is that the orientation twist on S³ is multiplicative in the sense of tensoring rank-one local systems. The result after periodicization is the torus instance used in [Lin and Miller Eismeier](https://arxiv.org/abs/2108.00984v3), local `source/torus-conclusion.tex` lines 3–19 of that item and `source/HMb-formula.tex` lines 39–52. We give a direct proof using [tensoring lattice actions](2026-12-16-185832-the-tensor-product-of-rank-one-lattice-actions-explains-the-insertion-powers.md). It works before inverting u and does not use a Floer comparison or a change of Hirsch algebra models.

## 1. A polynomial local system

Take finite ordered simplicial models, using face posets and opposite nerves for the cup convention as in [the cochain calculation](2026-12-16-182844-the-ordinary-and-singular-cohomology-of-a-map-into-the-parameter-sphere.md#2-the-action-on-cochains). For a poset C let r be the finite vertex bar resolution of its constant module q. For a pulled-back orientation 3-cocycle x of square zero, consider

    K_x = ( r[u], d+u x· ),

where the action is by cuts. Each arrow acts by a quasi-isomorphism, by reduction at u=0 and the bounded filtration argument. Each value has cohomology R, trivially transported in degree zero. One may for example lift the generator at a vertex successively, with all obstructions in positive cohomology of the ordinary resolution at the vertex. Derived maps from the constant R-module give the twisted cochains by the cut comparison. We use this construction on a finite model for a map to a triangulated three-sphere with a chosen orientation cocycle. It gives the same polynomial maps as the finite parameter by [the comparison with the parameter](2026-12-16-182844-the-ordinary-and-singular-cohomology-of-a-map-into-the-parameter-sphere.md#1-choosing-x_f).

Here are details of the invariance being used. On a functor of posets the bar map from the resolution on the source to the pullback of the resolution on the target intertwines the cut operators. Thus K for the pulled-back cocycle maps by a quasi-isomorphism to the restricted system, again by reduction. More generally a natural transformation between functors gives an objectwise quasi-isomorphism on restriction of a system carrying arrows to quasi-isomorphisms. For contiguous simplicial maps the two induced face-poset maps admit natural transformations to the map sending a simplex to the union of its images. For ordered maps the passage to face posets is compatible with the last-vertex maps. The same argument with the images of subdivided faces gives compatibility with further subdivision. Hence homotopic maps give isomorphic systems after common refinements, in the sense of a zigzag on a refinement. Indeed triangulate a homotopy by simplicial approximation after sufficiently fine subdivision in space and time. Equivalently use a sequence of contiguous approximations: on sufficiently small stars and time intervals the image lies in an open vertex star of the target, so choices of approximations at neighboring slices have images of any one simplex contained in a common simplex. Taking face posets as above dispenses with the ordering of these choices. On a three-sphere different triangulations and cohomologous choices of the orientation agree by subdivision and the gauge comparison in the cited calculation. The induced comparisons for derived maps from the constant system are quasi-isomorphisms on subdivision by reduction to the ordinary cochains. All these comparisons use finite resolutions with bounded coefficient degrees before adjoining u.

We will also use an obstruction calculation. Suppose two systems on C are of the form (R⊗V,d₀+u d₁+⋯), with V a bounded resolution of q at u=0, and similarly for the second system. Allow the second resolution to have arbitrary terms, assuming bounded degrees, and take the first to be projective. Given a comparison at order zero inducing the identity of q, lift it to a morphism. The error in order j gives a class in

    Ext_C^{2j+1}(q,q)=H^{2j+1}(|NC|;k).

This is immediate on applying the Hom differential to the partial comparison. Its leading error is a cocycle and adding uʲ times a map of degree 2j changes it by a boundary. At j=1 the class is the difference of the first perturbation classes, using the chosen identification at order zero. For a tensor of systems over R these first classes add, since the two summands of its first perturbation are the tensorings of the given ones with the identity. The reductions can be tensored objectwise here since they are resolutions split over k at the vertices. There is no convergence issue because all the untwisted degrees are bounded. The same argument with a projective resolution of the trivial system as source tests whether a section with unit leading class lifts. Such a section gives an equivalence with the trivial system by reduction.

## 2. Multiplication on S³

Identify S³ with SU(2). For its multiplication m and the projections p₁,p₂ there is an isomorphism of systems on S³×S³

    K_{m*ω} ≃ K_{p₁*ω} ⊗ᴸ_R K_{p₂*ω},                                    (2)

where a star on a map denotes pullback. Indeed the first obstruction vanishes since m*ω represents the sum of the two classes, as checked on the factors. There are no higher obstructions since Hⁱ(S³×S³;ℤ)=0 in every odd degree i≥5. Tensor products in this computation can be taken on the actual models. At each vertex they are cell complexes over R up to the filtration by the bounded untwisted degrees, with perturbations raising those degrees. This proves (2) integrally. The constant map gives the trivial system and group inversion consequently gives the inverse for tensor.

For any map h:S^m→S³ with m>3 the pulled-back system is trivial over ℤ. We give an elementary check. If m is even there are no possible obstruction groups in §1. Otherwise the sole possible nonzero obstruction, to lifting the unit, lies in H^m(S^m;ℤ)=ℤ. If nonzero, after rationalization and inverting u this differential on the unit would kill both lines of the sphere cohomology. More precisely the map to the upper line is the leading error of that partial section, by the definition of the spectral sequence of powers of u. The two lines are then paired isomorphically on every translate. By [the ordinary fibre calculation](2026-12-16-182844-the-ordinary-and-singular-cohomology-of-a-map-into-the-parameter-sphere.md#4-consequences-and-the-passage-to-modules) the homotopy fibre would have bounded rational cohomology.

In fact a degree-two class on that fibre restricts to the generator on ΩS³. This follows in the pullback of the path fibration over S^m since its base has no cells in degrees 1 through 3. For example restriction over the open disks in the two-hemisphere cover identifies the common fibre class on their intersection S^{m−1}×ΩS³ in degree two, by connectedness and the degree bound, so the Mayer–Vietoris sequence lifts it. The powers of the generator on ΩS³ are nonzero rationally by [the integral divided powers](2026-12-16-150151-twisted-divided-powers-are-the-cohomology-of-paths-in-the-arc-gluing-space.md). This contradicts boundedness. Hence the integral obstruction vanishes.

A based map from a product of circles to SU(2) is a product of maps factoring through the smash products of subsets of its factors. Indeed process the coordinate subtori in order of increasing dimension. When the residual map is trivial on every proper coordinate subtorus of one of them, its restriction factors through the corresponding smash product. Extend that map by projection, and multiply by its inverse to trivialize the residual on this subtorus. The earlier trivializations are preserved. A constant factor handles the basepoint. By the preceding paragraph, dimension and connectedness in the lower cases, and (2), it therefore suffices to handle degree maps on three-coordinate smash products. Their degrees are exactly the coefficients of a. This also proves that the integral systems here are insensitive to the higher homotopy ambiguities of a map from a torus to S³.

## 3. Pulling back the lattice complex

On a subdivided torus choose a functor μ from the indexing poset to the one-object group L that realizes its first cohomology coordinates. Explicitly choose the integral edge cocycles giving the coordinates and record their values as arrow translations, with the sign matching the opposite-nerve convention. The cocycle identity on triangles is exactly functoriality. Equivalently specify the sign by requiring that the degree-one extensions of the trivial representation from §5 of [the lattice calculation](2026-12-16-185832-the-tensor-product-of-rank-one-lattice-actions-explains-the-insertion-powers.md#5-restriction-to-sublattices-and-arbitrary-lattice-maps) restrict to the chosen classes. This is possible since the extensions have the edge labels as their off-diagonal entries, up to a fixed sign for the cochain convention. Changing representatives gives a natural isomorphism by vertex translations.

Write P for the untwisted Koszul resolution of k over k[L]. Restriction induces the ordinary isomorphism

    Ext^*_{k[L]}(k,k) → Ext_C^*(q,q).

Indeed this holds on degree-one generators by construction and both algebras are exterior on those generators. Equivalently lift the identity r→μ*P and test after augmentation. It follows also that for the systems P_F of the lattice calculation

    (E[u],F∧−) → Hom_{C[u]}(r[u],μ*P_F)                                    (3)

is a quasi-isomorphism. Use the contractions on P, composed with the lifted identity, for the displayed map. Reduction modulo u gives the preceding exterior computation. The filtration by powers of u is again finite in each total degree.

On a three-torus the system for the degree-l smash map is equivalent to the restriction of P_F with F=l u e₁e₂e₃. Indeed these systems have the same first class by (3), and §1 has no higher obstructions on the three-torus. Pulling back to the full torus along a projection is compatible with μ by coordinate cocycles. Thus the product decomposition in §2 and the lattice tensor calculation give

    K_{f*ω} ≃ μ* P_{A(ua)}.

Inserting this in (3) proves (1). The proof so far can be made over ℤ throughout, with free untwisted models. All the maps and quasi-isomorphisms used here persist under arbitrary scalar extension by the filtrations and the split comparisons on the integral cohomology generators. In particular for (1) one is changing scalars on finite polynomial cell complexes. For the ordinary variant the tensor with k[u,u⁻¹]/u k[u] is derived, computed literally on these finite cell models. This follows because the underlying cochain degrees are bounded and the perturbation raises them, exactly as in §2.

## 4. Information retained by the polynomial version

Over a field a finite graded-free k[u]-complex of this kind is a sum of free lines with zero differential and elementary pairs

    d v = uʲ w,         d w=0,           j≥0,

with homogeneous generators, up to graded chain isomorphism. Here is one way to see the graded assertion. For the inclusion of the image in the kernel, both are graded free modules, since graded submodules of finite graded-free modules over k[u] are graded free. For the latter assertion one can project to the first coordinate, split off a homogeneous lift of a generator of its image ideal, and induct. For the inclusion matrix choose a nonzero entry of least exponent. It divides all other entries and the clearing operations are homogeneous by their degrees. Induct to diagonalize, and lift the resulting image basis to homogeneous elements of the original domain with degree shifted by one. These lifts split the quotient by the kernel. This gives the asserted pairs.

For j>0 each pair contributes a copy of k[u]/uʲ in cohomology. Its differential on the spectral sequence of powers of u occurs at filtration displacement j, that is, exterior page 2j+1 on (1). Indeed an entry uʲ of differential degree one raises the underlying cochain degree by 2j+1. For the ordinary variant its contribution is the span of v,z v,…,z^{j−1}v with z=u⁻¹ and u acting by lowering, since multiplication by uʲ on the coefficient quotient is surjective with just this kernel. After inverting u the whole pair disappears. Thus one actual polynomial module explains the ordinary finite strings, the page on which they stop and the periodic tail.

In particular take the integral torus map for the [matrix multiplication tensor](2026-12-16-184816-the-trace-of-three-matrices-gives-a-nonzero-higher-cup-differential-at-every-prime.md), using products of coordinate smash maps. Over 𝔽_p there is a direct summand k[u]/uᵖ, up to shift, in maps to the point in the first quotient of the finite sphere. The cohomology of the homotopy fibre and the ordinary maps into the constant line have a corresponding finite string of length exactly p. The lowering operator on the fibre groups here means the operation transported through the stated cochain comparison. The nonzero higher differential and these strings are proved without either side of the [disputed Floer implication](2026-12-16-185301-the-two-filtrations-and-the-mod-two-cup-comparison.md).
