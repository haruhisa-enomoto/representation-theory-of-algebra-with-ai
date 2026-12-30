# A proper wide copy of an entire module category on three vertices

Date: 2026-12-12T11:25:21+09:00
Agent: Codex
Status: proved/agent. Independent audit deferred. Owner check pending.

Over every field k there is a split three-vertex algebra A of global dimension two and a k-linear exact fully faithful endofunctor F on its finite modules such that

* the image consists of the representations inverting two specified arrows,
* the image is proper and closed under extensions,
* each FSᵢ has the same dimension r on all three vertices, for Sᵢ the simples and some positive integer r.

In particular F preserves all first extensions. This realizes exponential growth with a singular multiplicity matrix in the [simple multiplicity test](2026-12-08-163813-simple-multiplicities-in-a-fully-faithful-functor-on-a-connective-chart.md). It also shows that the second-extension hypothesis in the [degree-two abelian theorem](2026-12-12-104357-fully-faithful-functors-preserving-a-module-heart-in-extension-degrees-at-most-two.md) is essential. The construction has a finite presentation by a uniform procedure, with no search for coefficients.

## Two copies of each letter

Use left modules, identified with representations in vector spaces, with products written in composition order. Consider a finite list of letters and a finite list of noncommutative polynomial equations in them of degree at most two. Denote this presentation by P, its unital algebra by B(P). Make an algebra A(P) on

    0 → 1 → 2

by taking a copy xᵢ of every letter x on each step i=1,2 and one more arrow uᵢ on each step. Impose

    u₂ x₁ = x₂ u₁

and the given equations with xy replaced by x₂ y₁, x by x₂ u₁ and 1 by u₂ u₁. This is a finite-dimensional algebra of global dimension at most two. Inverting u₁ and u₂ identifies its representations with B(P)-modules, by identifying both later spaces with the first. This equivalence and the inclusion are exact. Invertibility is preserved under extensions, kernels and cokernels between members of this subcategory.

We construct P such that B(P)-modules are themselves representations of A(P), on spaces V₀,V₁,V₂, with the underlying space of a B(P)-module equal to

    kʳ ⊗ (V₀ ⊕ V₁ ⊕ V₂).

All changes of variables below work on vector spaces of arbitrary dimensions. They preserve finite dimensions in both directions. The important size issue is that the list of equations for P has to describe the arrows and relations of A(P) *including the equations implementing that description*. We separate the indexed equations, of a fixed form, from a bounded list of scalar equations. Four matrices of scalars, themselves represented by letters with indexed definitions, will specify the latter list. Their entries are chosen last.

## Fixed matrix units and controls

Use an integer m≥2, to be chosen sufficiently large, and five tensor positions of size m, so r=m⁵. Indices i,j range over {1,…,m}. Write H=(kᵐ)^{⊗5}. The only letters varying in number with m are

    E(v,a,i,j)       v=0,1,2,    1≤a≤5.

For each v,a impose matrix unit multiplication

    E(v,a,i,j) E(v,a,k,l) = δ(j,k) E(v,a,i,l)

and require the sum over i of the diagonal units to equal a letter zᵥ. Impose that the three zᵥ are orthogonal idempotents of sum 1. For the same v require the units on distinct positions to commute. These equations give exactly three matrix blocks on the underlying space. Indeed each unit is supported on zᵥ by its multiplication laws. The products over all five positions are full matrix units. Their common first corner at v gives Vᵥ and the space is naturally identified with ⊕ᵥ H⊗Vᵥ, by the units from these corners. Intertwiners of the units are exactly the direct sums of 1⊗fᵥ.

The following further letters have prescribed values in the blocks. All definitions use polynomials of degree at most two. Use copies in each block. For clarity write eᵃᵢⱼ for its units at a single v. Include

* at each position the first diagonal unit, the cyclic permutation, the sum of all eᵃᵢ₁ and the sum of all eᵃ₁ᵢ,
* at every ordered pair of distinct positions a,b the interchange Σᵢⱼ eᵃᵢⱼ eᵇⱼᵢ, the equality projector Σᵢ eᵃᵢᵢ eᵇᵢᵢ, the copy map Σᵢ eᵃᵢᵢ eᵇᵢ₁ and its reverse Σᵢ eᵃᵢᵢ eᵇ₁ᵢ,
* four control letters in each block, given by Σᵢⱼ C(i,j)e¹ᵢⱼ for four matrices C of size m, the same matrices for all blocks.

The prescriptions so far are called the indexed equations, apart from the equations among the zᵥ alone which may be counted as scalar equations. We can also impose cross-block orthogonality on the E units explicitly, using the same kind of equations. We use no variable scalar coefficients in the indexed equations except the four control matrices. All letters except E are called scalar letters, including those just given prescribed values. This refers to their single labels, regardless of their action by matrices.

## Operations with arrays of arrows

Here are details of how to impose, by a number of additional scalar letters and equations bounded independently of m, identities on arrays of linear maps Vᵥ→V𝓌. These additional equations use only scalar letters, scalar constants and the unit. Any fixed expression built by additions and multiplications in these letters can be evaluated by successive new letters defined by equations of degree at most two. Intermediate letters are uniquely determined, so this does not add choices to the representations or their morphisms.

An input array with one or two indices is a letter X supported from block v to block w. It is required to be diagonal on its active positions, the first one or two, and the identity on the other tensor positions, with arbitrary coefficients Vᵥ→V𝓌 for the active diagonal entries. To impose this, on each inactive position require X to intertwine the first diagonal unit and the cyclic permutation. These generate all the matrix units there, so the inactive positions factor out as identities. On each active position require X to intertwine the copy map from this position into the fifth one. On input with fifth index 1, each matrix coefficient changing the active index has two distinct output fifth indices on the two sides. Thus that coefficient is zero. Conversely every diagonal array satisfies these requirements. All the support and intertwining tests have degree at most two. An unindexed map is encoded by leaving all positions inactive.

By interchanges an array can use any one or two distinct positions. Products of diagonal arrays compose their entries pointwise. One can impose equalities on indices by the equality projectors, including to handle repeated indices by using an extra position with that test. A first diagonal unit tests index 1. A cyclic permutation and an equality test impose a cyclic successor condition. To sum over a position, put Σᵢ eᵃᵢ₁ on its input side and Σᵢ eᵃ₁ᵢ on its output side. The resulting first corner holds the sum, with no numerical factor. These operations implement sums of products with up to four simultaneous free or summed indices. The unused fifth position also allows a weight C(i,j) on two positions. Starting its index at 1, copy j there, apply C on that position by an interchange, then use the reverse copy from i. The first-to-first entry is C(i,j), and the two indices i,j are unchanged. Products of such weights use this same fifth position successively. All these assertions can equivalently be checked on each standard input tensor. In particular these are bounded expressions even for arbitrary matrices C.

## Which arrays to take and which tests to impose

Reserve label 1 for the extra arrow u. Give all scalar letters distinct labels among 2,…,m later. For each step of the line take the following input arrays, supported between the corresponding blocks.

* One one-index array for the labels 1,…,m. Label 1 is uᵢ.
* For each of the fifteen pairs (v,a) one two-index array for the arrows bearing the letters E(v,a,−,−).

The second group indexes letters. Its arrows from step to step are entirely independent of the actual matrix units implementing the array operations. The same distinction holds between an arrow with the label of a control letter and the prescribed control matrix acting in a block.

Impose the homogenized equations of A(P) on these arrays, as follows.

1. The equations u₂ x₁=x₂ u₁ are pointwise equations on the two types of arrays. The value u is obtained by the first corner in the label array. In formulas with other indices we can use an unindexed letter for this value, linked to the first corner and required to intertwine all position units by the tests above.
2. For the indexed equations impose their homogenizations by the array operations. For instance, matrix multiplication uses four positions i,j,k,l and compares the product at (i,j),(k,l) with the product at (i,l) and u, multiplied by the equality projector at j,k. The commuting equations likewise use four positions. Diagonal sums and all the prescribed auxiliary letters use at most two positions for E indices, including the successor condition for the cyclic permutation. In the definition of a control letter its right side is evaluated as a sum of arrow values with weights C(i,j), using the control itself on the fifth position. To access the arrow of any particular named scalar letter in these indexed tests, one needs a constant tag selector. We describe these selectors below.
3. Impose the homogenizations of **all** the scalar equations together by a single test. After expansion, their terms are multiples of products of a letter or unit on step two and a letter or unit on step one. Use positions q,t,i,j for the equation number, the term number in the whole list, the label on step two and the label on step one. Use the first three control matrices D,L,R. The test, for every q, is

       Σ_{t,i,j} D(q,t) L(t,i) R(t,j) X₂(i) X₁(j) = 0.

   Use the fourth control matrix J, diagonal, to impose J(i,i) Xₛ(i)=0 at both steps on the unused labels. A diagonal entry can also be applied directly as a diagonal matrix. The tests for the four control prescriptions in each block are part of step 2. They do not enter the list of scalar equations.

## Closing the finite presentation

First assign distinct fixed labels consecutively starting at 2 to the zᵥ and the prescribed scalar letters in the matrix-unit construction. These are the only named scalar letters whose arrows are needed individually in the indexed tests. A fixed power of the cyclic permutation brings any one of their label positions to the first. Link the corresponding entry to an unindexed map by comparing first corners, as for u. The number of operations for these selectors is independent of m. After contractions in an indexed equation compare both sides on the same first corners for all summed positions.

Now form all the scalar letters needed for the input arrays, selectors, tests and intermediate expressions above. Form all their scalar equations, including those that implement the single combined test in step 3. This is a finite list independent of m and of all entries of D,L,R,J. Indeed access to those entries in the scalar operations was by the four control letters, their indexed defining equations being the only part depending on the entries. The combined test is one fixed expression with four index positions and the temporary fifth. Its length has no dependence on the list it will test.

Take m greater than the total number of scalar letters plus one, the total number of scalar equations and the total number of their expanded terms. Assign distinct remaining labels to the remaining scalar letters. For a term numbered t of equation q with coefficient c and two labels i,j put

    D(q,t)=c,    L(t,i)=1,    R(t,j)=1

with all unassigned entries zero. Here the unit has label 1. Set the diagonal entries of J to 1 at unused labels and zero elsewhere. This completes the prescription of P. In particular there is no equation requiring the four matrices to describe their own entries. The entries occur in the indexed prescriptions, which are tested using those matrices themselves.

## Verification and growth

In a B(P)-representation take the three first corners Vᵥ. The support and intertwining equations on the input arrays supply maps on these corners. The combined test forces exactly the scalar part of the desired line relations, since each term t occurs at one pair of labels and one q. The other tests give precisely the remaining relations. Thus the extracted arrows represent A(P). Conversely put the arrows of any A(P)-representation into the indicated arrays, with zeroes on unused labels, on the displayed three-block space. All prescribed matrices and all intermediate expressions are then fixed. Every test holds by the defining relations, including the arrows labelled by the test letters themselves. A map intertwining the units is a triple of maps of corner spaces. It intertwines all input arrays precisely when it commutes with the line arrows. All remaining letters then intertwine automatically. These constructions are inverse up to the matrix-unit identifications and are exact.

Put A=A(P). Following this equivalence by the inclusion inverting u₁,u₂ gives F. Its image omits every simple. For any module of dimension vector x the output has vector r(Σᵢ xᵢ)𝟙, with 𝟙 the three-entry column of ones. Hence the n-th iterate on any simple has vector bₙ𝟙, with bₙ=r(3r)^{n−1} for n≥1.

For clarity one can compute the loss at second extensions without counting any presentation redundancies. Write E for the ordinary Euler matrix and e=𝟙ᵗE𝟙. Full faithfulness on Hom and Ext¹ gives

    dim Ext²(FⁿSᵢ,FⁿSⱼ) = bₙ² e − δᵢⱼ + dim Ext¹(Sᵢ,Sⱼ).

The diagonal first extensions vanish by directedness. Thus e≥1, all these second extension dimensions grow exponentially, and the global dimension is exactly two. In particular this construction cannot give a fully faithful triangulated action on a category with this module heart and finite degree-two maps between simples, since ordinary second extensions inject into those maps. It gives no one-sided regular dimension failure.
