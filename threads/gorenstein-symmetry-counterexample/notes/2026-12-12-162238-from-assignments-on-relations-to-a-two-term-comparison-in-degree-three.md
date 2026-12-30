# From assignments on relations to a two-term comparison in degree three

Date: 2026-12-12T16:22:38+09:00
Agent: Codex
Status: proved/agent. Independent audit deferred. Owner check pending.

Consider a split finite-dimensional directed algebra A over a field k. Work with left modules, with arrow actions covariant and products written as compositions. Write S for the product of vertex fields, with idempotents eᵢ. Let

    F = P ⊗_A −

be an exact, k-linear, fully faithful endofunctor of the finite module category inducing isomorphisms on first extensions. We take P right projective. In matrix coordinates it has, in row i, Tᵢⱼ copies of eⱼ A for each j. Thus T is the simple multiplicity matrix. Throughout assume T is entrywise positive.

We give a sufficient condition for a smooth connective dg algebra L with H⁰L=A on which F lifts to a fully faithful triangulated endofunctor. The condition uses a two-term calculation with projective bimodules and a submodule of the third syzygy of the diagonal. A comparison for assignments on relations supplies the latter submodule. This part works for the [unimodular expansion with bounded second extensions](2026-12-12-153914-unimodular-expansion-preserving-second-extensions-of-simples-under-every-iterate.md). The calculation with the two extra terms is a separate requirement.

## The first three terms

Present A by a finite strictly forward quiver, allowing redundant arrows and relations, and write B for its path algebra and I for the relation ideal. Take a symbol r for each listed relation f_r, with the same endpoints. Put

    R = B⟨r⟩,             |r|=−1,             d r=f_r.

Here and below all tensor generators are over S. Write [a,b] for the projective bimodule A e_b ⊗ₖ e_a A corresponding to a generator from a to b. Its substitutions in another sum of projectives are linear combinations of paths on the two sides of the new generators, with coefficients taken in A.

Use the complex

    Q₂ → Q₁ → Q₀ → A,

with one projective for each r, each ordinary arrow and each vertex, respectively. The maps are the differentiated relations (sum over cutting at one arrow), the differences of the two endpoint cuts and multiplication. It is exact from Q₁ onwards towards A, by the [conormal sequence](2026-12-12-114347-preserving-second-extensions-of-simples-through-arbitrarily-many-iterations.md#assignments-to-relations). Write V for the kernel at Q₂.

There is a natural identification

    H⁻¹R ≅ V.

Indeed R⁻¹ is a free sum of projective B-bimodules on the symbols r. Reduction modulo I on both sides sends cycles into the kernel of Q₂→I/I². It gives every element there since a differential in I² is the differential of a sum of terms with a relation as a coefficient. In the kernel of reduction, I R⁻¹ + R⁻¹ I, the differential induces an isomorphism onto I² modulo boundaries. To see this, write a factor in I as d u. Modulo boundaries (d u) v=u (d v) for u,v of degree −1. Thus u(d v) defines the inverse on I ⊗_B I: changing u by a cycle gives zero modulo boundaries, the expression depends only on d v and the formula is balanced. The multiplication I ⊗_B I→I² is invertible since the one-sided ideal I is projective over the hereditary B. This proves the identification.

For a bimodule M set

    ΓM = P^∨ ⊗_A M ⊗_A P,          P^∨ = Hom_{right A}(P,A).

It takes a projective symbol from a to b to its matrix of symbols for the old label pairs, using rows a,b of T for inputs and outputs respectively. Paths on coefficients are evaluated by F. On projective multiplicity matrices with first index the input vertex the operation is U↦Tᵗ U T.

Choose lifts to B of the matrices for all ordinary arrows under F. Choose matrices of degree −1 over R for the r so that their differentials are precisely the evaluated f_r. These exist by the presentation. The resulting comparison

    M: ΓQ → Q

uses the vertex trace, the derivatives of the lifted arrows and the coefficients on r in the chosen degree −1 matrices. More explicitly, the vertex part contracts matching copies of the same vertex and is zero on the other pairs. Differentiating the substituted equations, then reducing coefficients to A, gives the chain identities. Put V′=ker(ΓQ₂→ΓQ₁) and m=M|_{V′}:V′→V. Substituting in any cycle representing v∈V gives on its cohomology classes precisely the matrix prescribed by ΓV→V′ followed by m. The first map here need not be injective.

The comparison is an isomorphism on H₀ and H₁, with the latter group zero. Indeed

    Hom_{Aᵉ}(ΓQ, Homₖ(X,Y)) ≅ Hom_{Aᵉ}(Q, Homₖ(FX,FY)),

by evaluation on the indicated projective symbols. In degrees zero and one the comparison gives precisely the given isomorphisms on maps and first extensions, as one sees on vertex maps and off-diagonal entries of arrow matrices for extensions. Take X=A and Y=DA, with D the k-dual. The coefficient bimodule is the dual of the regular bimodule over the enveloping algebra, so dualization detects the stated homology.

## A hypothesis on assignments

Let J₀⊂V be generated by a list of identities among the relations, each written as a zero sum of path multiples of the f_r. Use D₂(X,Y) for the assignments to the f_r respecting these identities, modulo variations of the ordinary arrows. Equivalently the cochains in degree two are maps Q₂→Homₖ(X,Y) vanishing on J₀, modulo those factoring through the differential by a map on Q₁.

We require two assertions.

1. For simple pairs D₂ equals ordinary Ext².
2. At X=A,Y=DA every assignment in D₂(FX,FY) agrees modulo variations with the pullback along M of an assignment in D₂(X,Y).

In the second condition the pullback is just the matrix formula from the degree −1 substitution. We do not require that **every** old assignment pull back compatibly.

Under these conditions there is a subbimodule J⊂V containing J₀ and a choice of the comparison splitting

    V′ ≅ V ⊕ U,                  m = projection to V,                 (1)
    image(ΓJ → V′) = J ⊕ U,

where U is projective. One may change the degree −1 matrices for the r by cycles to obtain this conclusion. With E₁ the alternating matrix of projective counts Q₀−Q₁+Q₂, the multiplicity matrix of U is

    Tᵗ E₁ T − E₁.                                                    (2)

### Proof

In the injective cogenerator test in condition 2, the two spaces of assignments modulo variations are dual to V/J₀ and V′/image(ΓJ₀), respectively. Indeed the kernel of the degree-two differential is the annihilator of the variations, and the specified identities impose precisely the indicated quotient. Condition 2 therefore implies

    m⁻¹(J₀) ⊂ image(ΓJ₀).

For any submodule J₁⊂V put K(J₁)=image(ΓJ₁→V′). Enlarge J₀ successively by Jₙ₊₁=Jₙ+m K(Jₙ). If m⁻¹(Jₙ)⊂K(Jₙ), then m⁻¹(Jₙ₊₁)=K(Jₙ), by subtracting a preimage from K(Jₙ). At stabilization by finite dimension we have

    K(J)=m⁻¹(J).                                                       (3)

For the projective assertion, split off contractible pairs in Q and ΓQ and separate redundant projectives in degree two. Concretely, after cancelling the invertible entries between adjacent projective terms, the terms in degrees zero and one are the minimal projectives of the diagonal resolution. At degree two the epimorphism to the second syzygy splits as its projective cover together with projectives mapping to zero, by the lifting property of projectives and minimality. Thus both complexes have the same minimal three terms Q^min, plus contractible pairs, plus some projectives D₀,D₁ in degree two alone. Put V^min=ker(Q₂^min→Q₁^min). The kernels are V^min⊕D₀ and V^min⊕D₁. The alternating count difference is [D₁]−[D₀]. The multiplicities of D₁ dominate those of D₀: Γ sends the original summand D₀ to a direct summand ΓD₀ in degree two alone and T is positive, so ΓD₀ already dominates D₀.

The projection J₀→D₀ is onto. Indeed any map D₀ to a simple bimodule vanishing on this projection would define a degree-two assignment. Every simple bimodule has the form Homₖ(X,Y) for simples X,Y. Such a map is detected modulo variations by restriction to D₀, whereas ordinary Ext² classes vanish there. Apply condition 1 and Nakayama's lemma. We may change the splitting of D₀ inside the degree-two cycles to put it in J₀, since it is projective.

The component of M between the two minimal resolutions induces isomorphisms on their three projectives. This is the usual comparison of projective covers, successively from degree zero, since M is an isomorphism on H₀. In particular its restriction on V^min is invertible. Modify the D₀ component of M in degree two to be zero on the minimal terms and to be a split surjection D₁→D₀, zero on contractible pairs. This changes M by a map ΓQ₂→J, realizable on the generators by adding cycles to the degree −1 matrices. It preserves (3). Now m is a split surjection and its kernel is isomorphic to the complementary projective U to D₀ in D₁, by eliminating the component D₁→V^min using the invertible minimal part. This proves (1) and (2).

## The two extra terms

Use additional projective symbols H,W. Choose bimodule maps

    (D,θ): W → H ⊕ J.

Form a tensor dg algebra L by adjoining to R the symbols H in degree −1 with zero differential, then W in degree −2 with differential representing (D,θ). For D use ordinary paths as coefficients on the H symbols and for θ use cycles of R. This defines a dg algebra since all the prescriptions are closed, and before adjoining W the degree −1 cohomology is H⊕V. In fact words with one H and no r simply have path coefficients with each occurrence of a relation set to zero by the boundaries with one H and one r. No such boundary affects the words in R alone.

**Transfer test.** In the following complex, put the left term in homological degree three and the right term in degree two:

    ΓW → ΓH ⊕ U ⊕ V.

Use ΓD on the first component and the map Γθ followed by (1) in the remaining components. Suppose that projective changes of basis in ΓW and ΓH, together with substitutions of ΓH by adding terms in U⊕V, give a decomposition into

* the old W→H⊕V with maps D and θ,
* invertible pairs, using all of U and the other projectives left over in degree two.

Precisely, we require a projection ΓW→W and a projection ΓH⊕U⊕V→H⊕V restricting on U⊕V to m in (1), commuting with the maps, such that the two-term projection is a quasi-isomorphism. These projection conditions suffice on their own.

Then there exists a matrix substitution on L extending the ordinary F, with fully faithful induced functor on the category of finite-total dg modules and indeed on the whole derived category. If the image on the heart misses a simple, the functor is not essentially surjective.

### Proof of the transfer test

Use the chosen degree-zero and degree −1 substitutions on R. The map on ΓH can be prescribed by arbitrary degree −1 cycles representing the projection to H⊕V. For W first choose expressions linear on the W symbols with coefficients lifting the projection ΓW→W. The required equation for the differentials holds in H⊕V exactly by the commuting square, using the coefficient interpretation of m. The discrepancy in degree −1 is therefore a boundary before adjoining W. Correct the W substitutions by primitives of these discrepancies. This produces an actual matrix representation of L in free sums of its vertex projectives, with differential respected.

To check full faithfulness, use the small diagonal resolution of the tensor dg algebra, as in the [dg correction](2026-12-12-150008-orthogonal-exceptional-modules-with-arbitrarily-large-unimodular-dimension-matrix.md#the-dg-correction). On reducing coefficients to A the full complex is

    W → Q₂ ⊕ H → Q₁ → Q₀,

with the first arrow (θ,D) up to the same sign for both groups of terms. This follows by taking the universal derivative of each generator differential: a derivative on a path next to a negative-degree symbol leaves a negative symbol in a coefficient and vanishes under reduction. Use consistent signs on the generator terms to obtain the displayed maps. For the comparison with its Γ image, the derivatives of the chosen W primitives give zero in this reduced complex since those primitives have two degree −1 occurrences. Thus on the degree-three and degree-two cycles the comparison is exactly the commuting square in the transfer test, where V and V′ are the kernels of the preceding maps on the Q terms. It gives isomorphisms on homology in degrees three and two. Degrees one and zero were settled above. This is a quasi-isomorphism of bounded complexes of projective A-bimodules and therefore a homotopy equivalence.

For clarity, the comparison on the small resolution gives the functorial map on derived Hom. The matrix change on the vertex summands contracts matching copies. On the universal derivation terms it applies the derivation to the matrix entries of each generator. The product rule gives the endpoint identity with the vertex map and the chain identity with the differentiated generator differential. These maps commute with augmentation by the matrix evaluation. Equivalently after tensoring the source resolution with a module X, apply the vertex matrix unit and the differentiated entries to map the resolution of FX to F of the resolution of X. On a free cell at a vertex the vertex matrix unit is the sum over the individual matched copies with that vertex label. The endpoint cuts telescope on each word. This is a lift of the identity of FX, so precomposition computes restriction on derived Hom. On ordinary X,Y its cochains are just obtained by applying the bimodule Hom into Homₖ(X,Y) to the reduced comparison. Hence the functor gives isomorphisms on all shifted maps between simples. By finite composition series and bounded truncation this gives full faithfulness on finite-total objects.

Here is the extension to the full derived category. The substitution functor on left modules has the form P_L ⊗ᴸ_L −, with P_L a finite sum of unshifted vertex projectives as a right module. Its left adjoint is tensor with the right-module dual P_L^∨. We need the evaluation

    P_L^∨ ⊗ᴸ_L P_L → L

to be invertible. Its cone is perfect over Lᵉ. Indeed resolve the middle L by the finite diagonal resolution; each summand becomes an exterior pair of perfect modules, since P_L and its dual have the stated one-sided freeness. The cone vanishes upon pairing on the two sides with all right and left simples: by k-dual adjunction these are the duals of the cone comparisons on maps between simples. Those objects are perfect by the same finite diagonal resolution. A nonzero bounded-above perfect module over the connective Lᵉ has a nonzero map to a shifted simple by its top cohomology. Since H⁰(Lᵉ) is split with all simples exterior pairs, vanishing of those pairings detects zero. The counit is therefore invertible. Finally the functor acts on underlying cohomology by the vertex sums with the ordinary action F. It reflects vanishing by positivity of T, so an omitted simple cannot be reached even from an unbounded object.

The algebra L is smooth by the finite triangular diagonal resolution, connective with H⁰=A and degreewise finite since the degree-zero quiver is directed. This proves the test. It is a comparison for the dg algebra, not yet a transfer to ordinary Gorenstein symmetry.

## Example of the assignment hypotheses

Take the presentation with the [two outside parts](2026-12-12-153914-unimodular-expansion-preserving-second-extensions-of-simples-under-every-iterate.md) and J₀ generated by its stated dependencies. Its simple calculation gives condition 1. For condition 2 choose the matrix lifts as written there on all the ordinary arrows, taking the products for the G_J in the free old path algebra. Lift the degree −1 generators for the line tests of old relations by the very same array formulas on the old r symbols. Explicitly, Q_I G_I takes the old relations in its indicated rows with first-tag input. The outside scalar tests take the old outside relations tensored with identities, with the indicated first-tag projectors or in the indicated rows for the A columns. Every other equation has zero lift on its degree −1 symbol. These prescriptions respect the differential already in the free path algebra: the encoding of each test is a literal expression on old arrows and all auxiliary equations are identities on the displayed matrices. The [normalization and reading back](2026-12-12-153914-unimodular-expansion-preserving-second-extensions-of-simples-under-every-iterate.md#reading-back-the-assignments) show that every normalized assignment is the matrix prescription on the old assignment read from it. This is exactly condition 2.

Thus for that presentation the splitting (1), including the surjectivity from genuine identities to J⊕U, holds. No injectivity on ΓJ is required here.
