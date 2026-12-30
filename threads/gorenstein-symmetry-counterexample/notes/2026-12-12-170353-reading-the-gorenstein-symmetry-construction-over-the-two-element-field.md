# Reading the Gorenstein symmetry construction over 𝔽₂

Date: 2026-12-12T17:03:53+09:00
Agent: Codex
Status: Reading guide to proved/agent results. Independent audit deferred. Owner check pending.

The [main proof](2026-12-12-164804-a-finite-dimensional-counterexample-to-gorenstein-symmetry-over-every-field.md) gives for each field k a finite-dimensional k-algebra R with

    id(_R R) < ∞,           id(R_R) = ∞.

Here is one route through the construction over the two-element field. It uses only ordinary Grothendieck groups, and the numerical data used to store linear dependencies consist entirely of zeros and ones. The algebra is specified by finite existence arguments. Its dimension, the exact value on the finite side and the smallest possible example are undetermined.

This guide assumes familiarity with finite-dimensional algebras, complexes of projectives, derived categories of dg modules and compact localization. It gives the exact choices to make where the supporting proofs treat several different presentations. A dg algebra is connective if it has no positive cohomology and proper if its total cohomology is finite-dimensional. A perfect module is in the thick closure of the regular module, where thick means closed under shifts, cones, finite sums and direct summands.

## What produces the asymmetry

There are three different algebras before the last ordinary realization.

| Algebra | Purpose |
| --- | --- |
| A | A finite directed algebra with an embedding of its own module category. An object with a single simple constituent cannot be in the image. |
| L | A smooth connective dg algebra with H⁰L=A. The embedding becomes fully faithful on all derived modules over L. The total dimension of L is allowed to be infinite. |
| B | A finite smooth proper connective dg algebra with three layers. Identifying the layers by inverting links gives L. A single finite bimodule gives adjoint functors on this window. |

Use left modules for these three. The important data are two fully faithful right adjoints j:D(L)→D(B) and f:D(L)→D(L). Here j repeats an object on the layers and f is the matrix action. We construct a finite adjunction G₀ ⊣ F₀ on the window with

    F₀ j ≃ j f,             G₀ F₀ j → j invertible.

The second arrow is the counit. Its reverse, the unit j→F₀ G₀ j, **cannot** be invertible together with preservation by G₀ of the image of j. Otherwise every jM would be F₀ jN≃j fN for some N, contradicting the omitted simples. The arrow category in the [last part of the proof](2026-12-12-164804-a-finite-dimensional-counterexample-to-gorenstein-symmetry-over-every-field.md#one-sided-serre-invariance) makes these two directions exactly the tests for forward and backward invariance of a subcategory under the ambient Serre functor. Thus the subcategory has a right Serre functor which misses objects.

The reason for using three layers is that the links have cones which together, after shifts, have no positive self-extensions. This gives a generator of the subcategory with no positive self-extensions. Its derived endomorphism algebra Q is proper connective. Under the equivalence with **right** perfect Q-modules, right Serre duality makes the right module DQ perfect. If DQ were left perfect too, the Serre functor would have an inverse. A finite triangular construction then removes all negative degrees while preserving both perfection tests. Right perfection of DR gives the finite **left** regular injective dimension.

## The single ordinary presentation to use

We give the list for the actual algebra A. This avoids having to combine the preliminary rank-one and unimodular examples. Write paths in composition order. The outside vertices and the line are ordered as

    p, o, P,       0,1,…,D,       Q, t,

where D here is the integer 10⁹. In this description Q denotes a vertex and D denotes the number of steps. Elsewhere D on a module or algebra denotes field duality. Use the [two-element coefficient choices](2026-12-12-165623-finite-choices-of-coefficients-and-lengths-over-the-two-element-field.md) with d=D+2 and c=1. The integer m is chosen last among the size parameters of the line. A tag consists of eight indices from 1 to m. The common space H is a tensor product of 16D copies of kᵐ. The first half has one slot of eight positions per step. The other half is auxiliary. Put n=dim H.

Each vertex also occurs as an old label. Use covariant representations. Let Uᵢ be the old vector spaces and U their sum. The representation F(U) of A obtained from an old representation has the following spaces.

| Vertex | Space |
| --- | --- |
| p | U |
| Other outside vertex v | U ⊕ Uᵥ |
| Line vertex a | (H⊗U) ⊕ Uₐ |

The last summand in each of the last two rows is called extra. The displayed dimensions give the rows of T, the matrix of simple multiplicities. Subtracting the appropriate multiples of the first row leaves the unit rows at the other vertices. This proves unimodularity. Every entry is positive.

### Arrows and relations outside the line

Between any two increasing outside vertices take all individual matrix units preserving labels. Impose the equations for composition of two units, including zero products. Their action in F is the prescribed one. Write jᵢ:P→Q for the unit from the first to the first coordinate at i, and j₊=∑ jᵢ.

At each line vertex a take incoming arrows A_{a,h},a° from P and an outgoing bₐ to Q. The index h runs through the basis of H. In F the A arrows include the first coordinates into h⊗U, and a° includes the first coordinate of label a into the extra summand. The arrow bₐ reads just this extra summand to the first coordinate at label a. On the last vertex add C_h:D→Q, reading the h common coordinate on every label to its first coordinate. The line arrows are yₐ:a−1→a for all tags y at every step. They act from common to common only.

Use the following outside relations, besides multiplication of units.

1. An incoming arrow times a unit into P that misses its allowed input coordinates is zero. A unit from Q killing the specified output coordinate times bₐ is zero.
2. Impose bₐ A_{a,h}=0 and bₐ a°=jₐ. Also C_h A_{D,f}=δ_{hf} j₊ and C_h D°=0.
3. Impose yₐ (a−1)°=0 and bₐ yₐ=0.
4. For any uniform constant κ, including the identity tag u, impose

       κₐ A_{a−1,h} = A_{a,ρ(κ)h}.

   Here ρ is the numerical prescription of the constant on H, with A linear in h. For each vertex tag Z_v and unit e into P hitting the first coordinate at label i, impose

       (Z_v)ₐ A_{a−1,h} e = δᵢᵥ A_{a,h} e.

These last two families determine all the constant matrices once the incoming columns identify the line spaces.

### The line in one table

Take u acting by the identity on the common summand. Impose slides y u=u y on two consecutive steps. The remaining equations, written with u=1, are padded by u on the right to length two for constant laws and length 16 for all others. Use every placement. A name in this table is a tag, so its arrow at each step is among the original line arrows.

| Names | Prescription and equations |
| --- | --- |
| Single-position matrix units | Impose the matrix unit laws, diagonal sums equal to 1 and commutation across positions. |
| Pₐ, P_* | Pₐ projects slot a to its first tag, defined by the eight first-index projectors with intermediate products named. P_* projects all H to its first basis vector. Impose idempotence and E₁₁ P_* = P_* = P_* E₁₁ for every position. |
| Z_v | Orthogonal idempotents of sum 1, commuting with single-position units and P_*. Their matrices project to old label v. Also require commutation with every uniform constant at length 16. |
| Gₐ | Impose Gₐ=Zₐ Gₐ Z_{a−1} Pₐ and commutation with all units off slot a. Its first-tag column on slot a contains all old step-a arrow maps at their respective tags. |
| G_J | For an interval J of at least two steps use equations G_J=G_{J₂}G_{J₁} for every split into consecutive intervals, J₁ earlier, and commutation with single-position units off J. |
| Scalar letters for e,a°,bₐ | Here e ranges over outside units. Require commutation with all position units and P_*, and Y=Z_w Y Z_v for an old arrow v→w. For e also require commutation with all uniform constants. These give 1 on H tensored with the old maps. |
| Bₐ, C | Impose Bₐ=P_* Zₐ Bₐ Z_P and C=Z_Q C Z_D P_*. These are a row of the old arrows A_{a,h} and a column of the old arrows C_h. |
| Coefficient operators Q_I,R_I and dependency operators N | Use the [finite choice of equations](2026-12-12-165623-finite-choices-of-coefficients-and-lengths-over-the-two-element-field.md#order-of-choices-for-the-coefficient-operators), including auxiliary constant definitions, the dependency laws and the unused-tag laws. Test Q_I G_I=0 for every interval of length 2 or 16. |
| Additional defined letters | Use the [path formulas](2026-12-12-163510-a-fully-faithful-endofunctor-with-proper-image-on-the-derived-category-of-a-smooth-connective-algebra.md#producing-the-paths) with the permitted operations of the [definition rule](2026-12-12-163510-a-fully-faithful-endofunctor-with-proper-image-on-the-derived-category-of-a-smooth-connective-algebra.md#additional-letters-with-defined-values). Include one equation per definition. |

Finally impose the internal tests for the outside equations. Replace e,a°,bₐ by their scalar letters. Use the row Bₐ for the family A_{a,h} and the column C for the family C_h. Replace an old step arrow yₐ by gₐ(y)=T_{a y}Gₐ, where T_{a y} takes tag y to the first tag in slot a and is zero on other tags there. It is a product of eight position units. Thus C_h A_{D,f}=δ_{hf} j₊ gives the **single** test C B_D=j₊ in scalar notation. The test for a uniform constant is

    gₐ(κ) B_{a−1} = Bₐ κ.

The numerical entries of ρ(κ) are absent from that test. This is what allows all line equations to be fixed before computing the dependency matrices.

## Why the derived comparison works

The heart image is prescribed by the five outside spaces with their matrix units and by invertibility of the indicated incoming columns. These conditions are preserved by extensions. For the outside spaces this follows by the [bar calculation](2026-12-12-150008-orthogonal-exceptional-modules-with-arbitrarily-large-unimodular-dimension-matrix.md#the-directed-algebra-and-its-last-extensions) with five vertices, where the only possible positive extensions between the prescribed columns have degree four. Once these conditions hold, the tests read off the old modules and maps. Thus F is fully faithful and preserves first extensions.

### What the relation calculation supplies

For a relation f from a to b an assignment at X,Y gives a linear map Xₐ→Y_b. The value on a path multiple of f is given by the corresponding precomposition on X and postcomposition on Y. One quotients by first-order variations of the ordinary arrows. Requiring all dependencies among the relations gives Ext² by the [conormal calculation](2026-12-12-114347-preserving-second-extensions-of-simples-through-arbitrarily-many-iterations.md#assignments-to-relations). The construction uses all dependencies within the line and just the following comparisons outside it.

* Use triples of outside units. For a forbidden product with an incoming arrow or an outgoing bₐ, compare composing another unit on the same side first. Do this also for the Z equations with a unit on the right.
* For two successive reductions of bₐ or C_h on incoming columns with a forbidden unit, compare killing first and applying the column equation first. Include the comparisons on a step tag times a forbidden extra input, on bₐ times a step with a forbidden output unit, and on bₐ yₐ (a−1)°. For a uniform constant followed in product order by an incoming common column and a forbidden unit, compare applying the constant equation with killing first.
* Compare killing bₐ times a constant with evaluating that constant on incoming common columns first, appending the appropriate unit for Z.
* Compare any internal line relation on an extra input or with a final bₐ to killing at the first or last step. Evaluate every quadratic constant equation, including constant slides, on incoming common columns by applying the two constants in succession, appending a unit hitting a first coordinate for equations with Z.

The two conclusions about this partial list are as follows.

1. It gives all consistencies for simple pairs. For the only new linear combination of outside units, in C B_D=j₊ in the encoding, one extends functionals using the actual matrices of paths to D. See [simple endpoints](2026-12-12-163510-a-fully-faithful-endofunctor-with-proper-image-on-the-derived-category-of-a-smooth-connective-algebra.md#simple-endpoints).
2. On FX,FY every assignment is, after variations, the indicated matrix substitution on an old assignment. The [normalization](2026-12-12-163510-a-fully-faithful-endofunctor-with-proper-image-on-the-derived-category-of-a-smooth-connective-algebra.md#partial-consistency-and-normalization) first kills the outside and constant values. The surviving line tests read off assignments on the old relations. On an interval J containing a shorter I the identity obtained by multiplying the dependency equation ∑ N_{t,J,I} Q_I=0 by G_J evaluates the assignments on I with the preceding and following paths in J. This gives the dependencies on J with just two splits of G_J. The [calculation on all contexts](2026-12-12-142050-a-wide-self-embedding-preserving-second-extensions-through-all-iterations.md#the-induced-old-assignment) and [reading the outside tests](2026-12-12-163510-a-fully-faithful-endofunctor-with-proper-image-on-the-derived-category-of-a-smooth-connective-algebra.md#reading-the-normalized-values) give the details.

To see why exactly these two facts suffice, begin the diagonal resolution of A with projectives Q₀,Q₁,Q₂ for vertices, arrows and displayed relations. Let V be its kernel at Q₂. Evaluate a projective bimodule and its path coefficients by the matrices of F, denoting this operation by Γ. On counts it acts by E↦Tᵗ E T. There is a comparison back to the old resolution by differentiating the substitution, with map m on the degree-two kernels. Fact 2 at the regular and dual regular modules dualizes to an inclusion: the preimage under m of the chosen identities lies in their substituted image. Closing under m of this image stabilizes by finite dimension. Fact 1 allows redundant relation projectives to be placed inside these identities. The [splitting argument](2026-12-12-162238-from-assignments-on-relations-to-a-two-term-comparison-in-degree-three.md#a-hypothesis-on-assignments) then gives a subbimodule J⊂V with

    ker(ΓQ₂→ΓQ₁) ≃ U′ ⊕ V,          image(ΓJ) = U′ ⊕ J,

where m is projection to V. The extra U′ is projective, with count matrix Tᵗ E T−E for E the counts of Q₀−Q₁+Q₂. This uses no claim of preservation of ordinary third extensions.

### How to absorb U′

Adjoin degree −1 generators for the relations with differential the corresponding old polynomials. Then V is exactly the cohomology in degree −1. Use further degree −1 generators H′ with zero differential and degree −2 generators W with differential representing a map W→H′⊕J. Here H′,W denote sums of projective bimodule symbols. The remaining problem is to get the old two-term map back from

    ΓW → ΓH′ ⊕ U′ ⊕ V

by cancelling invertible pairs, with projection on U′⊕V equal to m.

In the [path criterion](2026-12-12-162840-a-source-a-terminal-vertex-and-the-two-term-comparison-for-extra-arrows.md) begin with W₀−H₀ having count E, now using H₀ for projective symbols, so substituted excess exactly accounts for U′. Add many copies of symbols p→i to W and i→p to H′ for all i≠p. Each label other than p has one extra coordinate in the aggregate of all rows other than p. After cancelling the extra-extra identities, exactly the original symbols at p survive in those extra coordinates. The common coordinates have an invertible matrix P. Elimination contributes products through P⁻¹.

The exchange of a copy index with a coordinate index inside groups of d makes each exchanged group have rank one when one rearranges coefficients according to left and right paths. Indeed the entries in that rearrangement have the left path indexed by the second copy number and the right path by the first. One intermediate coordinate therefore gives the entire group. This leaves room to reproduce the old matrix itself after cancellation. The [other entries of the inverse](2026-12-12-162840-a-source-a-terminal-vertex-and-the-two-term-comparison-for-extra-arrows.md#the-first-three-blocks-of-3) give the required identification on complements and the old maps involving W₀ and H₀. The [last block](2026-12-12-162840-a-source-a-terminal-vertex-and-the-two-term-comparison-for-extra-arrows.md#the-last-block-of-3) also reproduces all the corrections.

The necessary matrices of paths are actual expressions on the line. For example, if eᵢ:p→P is the outside unit into the first coordinate at i, the image of

    Y_c A_{c−1,h} eᵢ

reads column h of the prescribed operator Y on input label i. To put the corresponding row of **old paths** in a definition use g_c(Y) B_{c−1} eᵢ in scalar notation. The tag of Y here is just an index used to select a row of G_c. The formula can even define the operator Y itself. The [explicit exchanged groups](2026-12-12-163510-a-fully-faithful-endofunctor-with-proper-image-on-the-derived-category-of-a-smooth-connective-algebra.md#the-exchanged-groups) give all large arrays by one-position controls applied to columns of arrows.

Finally the [degree-three transfer](2026-12-12-162238-from-assignments-on-relations-to-a-two-term-comparison-in-degree-three.md#the-two-extra-terms) lifts the comparison to a dg substitution on L. The cancellation proves a quasi-isomorphism on the small diagonal resolutions after reducing coefficients to A. In particular the action preserves every shifted map between simples. The counit cone of the dg bimodule adjunction is perfect over Lᵉ and its pairings with all exterior simple modules vanish. A nonzero such compact object would map to a shifted simple by its highest cohomology. Hence the counit is invertible and f is fully faithful on the entire derived category.

## From the chart to the ordinary algebra

Use the following proof records in order.

1. [Three-term tests](2026-12-12-164145-compact-generators-of-the-localization-kernel-for-the-expanding-matrix-action.md) detect the image on every cohomology module by exactness at the middle term. They give compact generators for the localization with right adjoint f.
2. [The window](2026-12-12-164306-a-three-layer-compactification-with-a-tilting-generator-of-its-kernel.md) puts every word in weight minus its cohomological degree. Its three layers retain the words fitting in each layer difference. Inverting the links gives L. The link cones shifted by their lower layer have all maps between them in degree zero.
3. [The correction on the kernel](2026-12-12-170003-lifting-the-graph-by-a-correction-supported-on-the-compact-kernel.md) starts with the finite substitution on B. Its error in the adjunction counit is killed by primary localization. It therefore lives over the endomorphism algebra of the shifted cones, tensored with the chart. Unimodularity of T lifts its class, and compact localization and the dense-subcategory criterion lift the object. A single cone corrects the graph, preserving the specified comparison.
4. [The two directions of Serre invariance](2026-12-12-164804-a-finite-dimensional-counterexample-to-gorenstein-symmetry-over-every-field.md#one-sided-serre-invariance) give the proper subcategory and its silting generator. This uses [the arrow category and its four tests](2026-12-08-144409-one-perfect-dual-of-a-proper-dg-algebra-from-the-signed-localization.md#arrow-category-and-its-four-tests). The [ordinary realization](2026-12-04-233749-preserving-both-dual-perfection-tests-from-a-proper-connective-dg-algebra.md) then gives the asserted two dimensions.

For a general field keep the same proof, replacing the second tensor factor construction of the dependency operators by [the signed digits and weight equations](2026-12-12-153914-unimodular-expansion-preserving-second-extensions-of-simples-under-every-iterate.md#encoding-the-dependency-matrices) and taking D sufficiently large. The field is unchanged in the remaining steps.
