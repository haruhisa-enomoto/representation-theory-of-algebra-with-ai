Date: 2026-12-15T07:21:15+09:00
Agent: Codex
Type: literature

# Audit of Tang’s 40-step construction for Gorenstein symmetry

**Pass for the theorem and corollary.** For every field k the construction
gives an ordinary finite-dimensional unital k-algebra R with

    id(_R R) < ∞,                  id(R_R) = ∞,
    findim(_R R) ≤ id(_R R),       findim(R_R) = ∞.

Here findim uses finitely generated modules of finite projective dimension
on the indicated side. This matches [claim 255](../CLAIMS.md#255-gorenstein-symmetry-fails-over-every-field)
over each field. I found no gap in the proof, including the shortened
length bound and the revised proof of lifting with an extra action.

## Source and scope

Qiyue Tang, *On the Gorenstein symmetry conjecture: an attempt to simplify
the counterexample*, [hexagon:2612.01633v2](https://hexagonmath.org/2612.01633v2),
13 December 2026. All unqualified line numbers refer to
`references/items/hexagon/2612.01633v2/source/GSC_simplified.tex`
(SHA-256 `06596b941330843fb30dd6fd0560e173a6c6bb7061382272fe070f01807066b8`).
The repository helper verified the source file and PDF against the published
digests. The record declares primarily AI-generated text,
`no-human-author-claimed` and human understanding `some`.
Tang credits [Enomoto](https://hexagonmath.org/2612.01488v1) and describes
starting with that preprint. I checked the proof in §§2–10 against the
statements at 121–133, taking standard dg and triangulated category
theory as background. This checks the variant on its own terms. It
does not audit the historical survey, priority or a Lean implementation.

Compared with [the v1 audit](2026-12-13-183306-audit-of-tang-on-gorenstein-symmetry.md),
the line now has 40 steps. The 41 line vertices and four outside vertices
give **45 vertices in A = H⁰L** (525–539, 1222–1235), down from 65.
The repository’s [17-vertex construction](2026-12-12-191727-one-auxiliary-slot-for-all-intervals-of-a-17-vertex-presentation.md)
uses different relations. These counts give neither the dimension nor
the number of simples of the eventual R.

## The 40-step bound

I use the local notation of each cited passage. The issue in §§8–9
is to descend assignments of linear maps to relation
symbols, modulo variations of the arrow maps. Numerical equalities on
the substituted modules alone would give no control over those assignments.

* **Homogenization** (1507–1566). After the incidence comparisons and
  normalization of slides, errors act only on common coordinates, where
  the padding letter u acts as the identity. For a rewrite fix a common
  total length. Insert the required padding beside the relation symbol
  and slide the padding of the surrounding words to the end. All words
  used in the symbolic rewrites have named letters. Unnamed tags are read
  by projections. The difference between successive expressions for the
  same polynomial is covered by the internal identities (I1). One can
  therefore reuse the same padding at every step. Comparing adjacent
  placements costs one extra u, hence at most ten places.
* **Normalization** (1568–1678). At one position the named units present
  the full matrix algebra since the products xᵢ fⱼ multiply as matrix
  units and their diagonal sum is 1. Cross-position commutations present
  the tensor product. Comparing with these defining relations makes the
  commutation errors a derivation δ. The implementer Σᵢ eᵢ₁δ(e₁ᵢ)
  uses numerical matrices, so it consumes no line positions. Projecting
  a support error on both prescribed sides gives zero. Subtracting it
  preserves the commutations. Refining two cuts to three named interval
  factors identifies the split errors. For a diagonal mask Z the error
  on a joint coordinate satisfies V = 2εV with ε in {0,1}, forcing zero
  in every characteristic. This also works for the long expansion of
  a short mask since squaring its diagonal sum costs 18 letters before
  padding. For the inverse blocks, V = R₀VP and QVQ = 0 give zero on
  the selected invertible minor, including the case of empty support.
* **Longest comparison** (1832–1870). For a two-step table `Q_I`, select
  its assigned output tag y. Expanding the selector and the factors
  U, L, Z, R costs respectively 3, 6, 6, 9, 3 letters. At each paired
  position fᵢ xⱼ = δᵢⱼ d₁ contracts the transfer sum. The diagonal
  mask selects the input via (Σⱼ fⱼ)dₕ = fₕ and the auxiliary output
  via f′ᵢ d′ₗ(Σⱼ x′ⱼ) = δᵢₗ d′₁. These contractions only shorten
  words. Subtracting the two masks recovers the signed coefficient row
  with the first auxiliary projection. The two context letters `G_I` and
  `B_{a−1}` at the incoming end and the largest declared law length nine give
  **27 + 2 + 9 = 38 ≤ 40**. Moving the auxiliary projection into the
  incoming row and applying the two incidence tests yields exactly the
  two terms in 1865–1868. No nine-step table needs this expansion.

## From the ordinary presentation to the dg action

**Choice of constants and paths** (1222–1505). The five surjective
contractions over the split vertex ring tensor to a complex with homology
only in degree five. The augmented bar complex has shift one, giving
the Hom identification and vanishing of Ext¹ through Ext³ on standard
diagrams. Extensions thus split on the matrix category K. Incidence
fixes constants and removes the extra blocks. The matrix units off a
slot force identity factors there. The free rows, columns and scalar
maps recover the old arrows even for infinite-dimensional inputs.

For fixed line length there are O(m) names and O(m²) equations per
interval against m³ tags. An incoming family uses one row, and the
complementary projection reads all unnamed tags at once. The short
lists only need the names of the tables and inverse blocks. Their
masks determine the long lists before the minors are chosen. The
entries of the minors enter incidence last. In a path definition
the occurrence of its own tag in G₁ reads an old arrow. Thus the
new operator is determined by previous operators. Reading the
indicated column gives the self term, the free entry and, separately,
the scalar at position 4.

**Descent** (1507–1547, 1680–1830). The bar coboundary removes the
K-product errors. Factoring through the outside levels and comparing
both reductions on overlaps gives a single variation on the specified
blocks, including zero products. After the normalization above, the
test errors have the required supports. In particular the complementary
projection kills every named output of the unnamed test. For an interval
J, stack the tables Q and use the supported inverse M. The two reductions
of `Q_I S_J G_J` at 1712–1716 give V = QMV for the column V of contextual
test values. Hence every dependency of rows annihilates V, including
unused rows. Selecting the tags outside a subinterval gives exactly
the coefficient row of a relation with both contexts. Reading on first
inputs recovers every old internal identity. The two associations of
three units give the Kronecker delta at an internal common coordinate.
Pre- and postcomposition with outside units and the two incidence
overlaps recover (I2)–(I3). Splitting off the first or last factor
gives the extra-coordinate identities of (I4). The 38-place calculation
above covers its common columns.

**Two-term comparison** (1011–1217). One common coordinate at c
receives the extra slots in the exchange. Five others suffice for
b and positions 1–4. The physical terminal slots are now common.
Units selecting one pair of slots give a split
inclusion and a surjection, even when one endpoint requires an identity.
The extra pairs with neither label p cancel in isolation. The excess
projectives satisfy W₁ ≃ H₁ ⊕ U by the multiplicity equation.
In the inverse permutation no match joins b to b. Prescribing the
opposite coefficient at each occurrence of b therefore copies each
self term once. Of the remaining 3N matches, N/3 go from 4 to 4.
The reserved scalar matches use only one end each. The inverse
corrections use disjoint interior copies, multiplying left paths in
product order and right paths in reverse order. A partial chain has
an initial interior endpoint and no complete chain connects two
selected ends. Hence these corrections leave the lower Schur block
unchanged. With h ≥ 2 the variable demand is at most 7N/3, leaving
room for the fixed choices. The two cancellations keep V and kill U
on the cycle summand as required.

**Diagonal and full faithfulness** (165–188, 746–1008). At the left
regular module and the dual right regular module the coefficient Hom
is the dual of the enveloping algebra. Thus substitution on assignments
tests the full bimodule comparison. The free-quiver extension argument
and injectivity on raw assignments make the map m on degree-two kernels
surjective. The exact cone splits from the projective end. Descent
gives m⁻¹(J₀) ⊆ I(J₀) for the cuts of the listed identities, so iteration
of J ↦ mI(J) stabilizes with I(J) = U ⊕ J. This uses only right exactness.
The discrepancy in lifting a degree −2 arrow is already a boundary
before those arrows are added. Its correction has two negative letters
and zero reduced derivative. The resulting comparison is the reduction
of the evaluation counit by the finite path resolution. Two-sided
reduction preserves the highest nonzero cohomology of its bounded-above
cone. Thus the counit is invertible on the unbounded derived category.

## Three layers and the lifting argument

**Tests** (557–744). The weight cutoff respects removal of the last
letter. Each generator appears by layer two, so induction recovers
the entire path resolution. The two contributions to the link Hom
fibre lie in the same degree after the fibre shift. The prescribed
shifts make the sum P presilting. For the second image the unit
products identify each middle space with an external sum of the
images of the maps Jᵢ. Simultaneous inclusion and projection at c
recover the endpoints without a dimension argument. In the matching
table the two middle counts sum to c₀ + c₂. Every count grows at
least as fast as (z−3)ν minus a fixed constant, so whole prescribed
copies can be reserved. Disjointness gives a zero composite and
the two-layer gap admits its null homotopy.

**Roofs** (272–391). In v2 the proof first identifies the entire
orthogonal of the tests. No higher differential touches the middle
column of a three-term test. Finite truncation windows therefore
descend, and products and coproducts recover their homotopy limits
and colimits by stabilization in each degree. On the right, dualize
the unit and use that the dual module is local on the left. Faithful
field duality suffices without reflexivity. The extra regular factor
detects the same orthogonality. Each stage kills a basis of maps
from each test in a growing finite range of shifts. Degreewise
finiteness keeps these bases finite. Compactness makes the telescope local,
so a map from a perfect source factors at a finite stage. Taking
successive fibres gives the denominator. Killing an identity at a
finite stage proves the compact kernel assertion.

**One cone** (393–521). The split rows recover the vertex summands
with coefficients. Their corner rings remain local since the first
factor has residue k. Lifting a projective cover in the top degree
strictly decreases the total dimension after semisimple reduction,
so cones suffice without adjoining retracts. For a first lift X₀,
the fibre N of the localized map `ΦX₀ → U*` belongs to thick(P ⊠ L).
Over E = RHom(P,P)ᵒᵖ, evaluation recovers N from RHom(P,N).
The latter is perfect with its right L-action. The target RHom(P,X₀)
before localization needs only finite total cohomology. Projective
duality and the roof lemma thus lift the fibre inclusion, and its
cone corrects X₀ without changing its first image. Applying π to the
actual counit and composing with πj → 1 gives the composite counit
for the other localization. Both terms are local, so π reflects
invertibility there.

This proof also applies to Enomoto’s three layers (`main.tex`
1127–1190, 1887–1909, 3280–3294). The split rows, unshifted bases,
recognition on arbitrary modules and large multiplicity at c supply
the same tests. The length of the line plays no role here.

## Serre functors and ordinary realization

At 1886–1912 a nonzero perfect localization has a top cohomology
quotient onto a simple. This detects the required left orthogonal.
Positive multiplicities exclude every restricted simple from the
second image. In the gluing (223–270), the unit of H ⊣ G corresponds
under the two adjunctions to the counit of G ⊣ F in the Hom comparison.
Its cone is in the kernel. In the new triangle at 257–267 the dual of
projection to FW sends x to bG(x)η. Factoring through tGH gives the
two cones in the generated subcategory. The omitted Y gives the triple
(Y,GY,(0,1)) in its left orthogonal. Right orthogonality would make GY
local and Y → FGY invertible, contradicting omission. Shifting the
summand first and G second removes positive Hom. This gives a left
Serre functor with proper image.

For left modules that functor means the dual is perfect on the right.
At 192–221 the two triangular idempotents preserve the two tests
separately. If −d is the bottom degree, the connecting map on H⁻ᵈQ
is injective by evaluating the dual basis at 1. For d = 1 this uses
the isomorphism on H⁰N induced by p. The new generator recovers both
projectives and has amplitude at most d−1. Iteration takes at most d
steps. Field duality now gives finite left and infinite right regular
injective dimension.

At 1914–1964 set d = id(_R R). Nonsplitting and shifting the second
variable give nonzero Extⁿ(Cₙ,R) for each minimal right cosyzygy Cₙ,
n ≥ 1. The intervening injectives have projective dimension at most d,
so n ≤ pd Cₙ ≤ n + max(d−1,0). Shifting the first variable gives
growth by one once pd Cₙ > d. For a nonzero finite left module of
finite projective dimension s, minimality gives nonzero Ext into R
in degree s. For s = 0 use a projective summand of a finite free module.

## Canonical implications

* Claim 255 retains `proved/literature` for the per-field theorem and
  the little finitistic dimensions. The [uniformity assertion](2026-12-12-171142-one-finite-list-of-multiplication-tables-for-all-fields.md)
  remains `proved/agent`. In particular 1473 allows field-dependent minors.
* The ordinary replacement in claim 186 has direct `proved/literature`
  support in §3. The additional applications in that entry retain their
  existing status. Section 7 supports the six-coordinate alternative in
  claim 250. Section 4 gives an alternative argument for claim 254.
  Applying it to the specific 17-vertex construction remains an agent
  deduction. The source gives no upgrade for claim 251 or owner check.
