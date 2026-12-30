# Finite choices of coefficients and lengths over the two-element field

Date: 2026-12-12T16:56:23+09:00
Agent: Codex
Status: proved/agent. Independent audit deferred. Owner check pending.

This gives a shorter implementation of the [expanding matrix construction](2026-12-12-163510-a-fully-faithful-endofunctor-with-proper-image-on-the-derived-category-of-a-smooth-connective-algebra.md) for k=𝔽₂, or its field extensions. It yields the [ordinary Gorenstein symmetry counterexample](2026-12-12-164804-a-finite-dimensional-counterexample-to-gorenstein-symmetry-over-every-field.md) at this field without binary place indices, weights, or any bound on the size of integral lifts of minors. We specify an order of finite choices including a word length allowance. Only the construction of the scalar equation lists and their prescribed constant matrices changes.

Take

    s=8,      L=16,     D=10⁹,     d=D+2,     H₀=(kᵐ)^{⊗sD},
    H=H₀⊗H₀.

Here L denotes the padded length and D the length of the line. The second H₀ is auxiliary. Use c=1 for the vertex of the path criterion. Take m a sufficiently large multiple of d, as specified below. The first H₀ has D successive slots of s positions each. The support, matrix unit and transpose prescriptions of the construction use all positions of H. The step operators Gₐ act on slot a and as identity in all other positions, in the sense of the encoding on old modules. The exceptional positions, the exchanged groups and the six named coordinates of the path construction are selected in the same way as there.

## What is required from the list

On every interval of length 2 impose the same list of length-two equations on tags. Do likewise at length L. Each equation has one tag for each step in every word after padding by u. We index a word by its tags from earliest to latest. The coefficient matrix Q_I for interval I of one of these lengths is the following operator.

* Its input coordinates are the tuples of tags on the interval.
* Assign each equation its own output tuple, also allowing tuples for which no equation is assigned. The corresponding row consists of the coefficients of the equation, with unassigned rows zero.
* Extend by the identity on all other positions, including the auxiliary H₀. Define R_I similarly for the diagonal projector onto the assigned outputs.

The following two uses have different requirements. First, in the calculation on assignments, one must be able to **replace** Q_I and R_I by their sums of matrix units on the interval alone at bounded cost. Second, for every longer or equal interval J one needs all dependencies of the rows on the first H₀, with I ranging over intervals of the two lengths inside J. We only need names N_{t,J,I} giving coefficient matrices for these dependencies and satisfying

    ∑_{I⊂J} N_{t,J,I} Q_I = 0                                        (1)

as a quadratic constant equation, where ⊂ allows equality, including I=J when applicable. There is no requirement of a bounded expansion of N_{t,J,I}. In fact (1) can be put on the list before any numerical values have been computed. For each J use as many t as there are eligible subintervals I. If H₀ has dimension n₀, this gives room for n₀ rows per t and so for every dependency in a basis.

## One diagonal idempotent per dependency matrix

First fix the names and quadratic laws below. Once the two equation lists have been completed, compute Q_I on the first H₀. For each J, find a basis of all row tuples (v_I) with ∑ v_I Q_I=0 there, using ordinary linear elimination over 𝔽₂. These rows also give a basis after extension of the field, by exactness of tensor over 𝔽₂. Arrange them in the available row positions over t, filling others with zeros. Let M be any one of the resulting n₀ by n₀ blocks. We want N to be M tensored with the projector onto the first vector on the auxiliary H₀.

Use one constant Z(M) on H with the following quadratic laws:

    Z(M)²=Z(M),              [Z(M), E_{p,ii}]=0

for every position p and single-position diagonal unit E_{p,ii}. Here Z(M) is a uniform constant, distinct from the vertex letters Z_v. Its value on basis vector (x,y) of H will be the scalar M_{y x}. This is an idempotent even over an extension of 𝔽₂. The laws therefore hold. Let 0 denote the first H₀ index. Compute N by the following product:

    (x,0) ↦ ∑_y (x,y) ↦ ∑_y M_{y x}(x,y) ↦ ∑_y M_{y x}(0,y) ↦ ∑_y M_{y x}(y,0),

with other auxiliary inputs killed by the first operation. The operations are the tensor products of the single-position maps ∑ E_{i1} on the second factor, application of Z(M), tensor products of ∑ E_{1i} on the first factor, then pairwise swaps. Give their products names with binary multiplication laws. This uses a fixed number of names for given D and each block independently of m. The lengths of these products can depend on D.

This prescription does two things. It makes (1) true on H, and it ensures the needed commutations with uniform constants in the [assignment calculation](2026-12-12-163510-a-fully-faithful-endofunctor-with-proper-image-on-the-derived-category-of-a-smooth-connective-algebra.md#partial-consistency-and-normalization). To see the latter, let Y be either a vertex letter Z_v or a scalar letter for an outside unit. The values on quadratic constant equations have been normalized to zero. The values on [Y,E_{p,ij}] are also zero. Commute Y through the laws above. The assigned value V on [Y,Z(M)] commutes with all diagonal units and satisfies

    V = Z(M) V + V Z(M),

with the actions on the output and input representations, respectively. Hence V has only diagonal H blocks, on which the left and right scalars for Z(M) are identical. This forces V=0. The product rule through each named binary product then gives zero commutation values up through N. Each argument uses just one defining equation with one Y and the commutation laws on its letters. The number of arguments does not enter the word cost.

## Order of choices for the coefficient operators

We make explicit the use of [the two sorts of coefficient lists](2026-12-12-142050-a-wide-self-embedding-preserving-second-extensions-through-all-iterations.md#closing-the-matrix-definitions). A scalar name in this section means a single specified tag as opposed to a family with one or more indices ranging from 1 to m. Its action on H need not be scalar. All bounds on the number of such names are independent of m, once D,d are fixed.

### Initial names and operations

Use a tag type for each matrix unit family E_{p,ij}, with two free indices, and one type for scalar names with a single number. Use fixed indices 1 in any spare positions. Set u at the first tag. Use all other tags as zero constants, with the equation y u=0 on each unused tag y. A uniform constant means a constant independent of the old vertex label, including the zero constants and u.

Choose first the following.

1. The named letters of the [outside and line construction](2026-12-12-163510-a-fully-faithful-endofunctor-with-proper-image-on-the-derived-category-of-a-smooth-connective-algebra.md#the-changes-at-the-ends-of-the-line), in particular the old arrow encodings, the slot projectors and P_*, and the operators Q_I,R_I,N_{t,J,I}, the idempotents and products for (1). Include the matrix unit laws, with commutations across positions.
2. The operators supplying the [required paths](2026-12-12-163510-a-fully-faithful-endofunctor-with-proper-image-on-the-derived-category-of-a-smooth-connective-algebra.md#producing-the-paths). Assign the nonconstant names including every intermediate nonconstant definition now. Their number is fixed at this stage. In particular a row of **all** old step arrows uses a transpose of Gₐ P_* with one stage per position. The columns share a single output tag. The distinct fixed slots used for exceptions in the factorization may be specified by the first sufficiently many blocks on the first position, with the remaining indices 1. Their number depends only on D,d.
3. At each applicable position or pair reserve the elementary operators

       ∑ E_{p,i1},    ∑ E_{p,1i},    ∑ E_{p,ii} E_{q,ii},    ∑ E_{p,ij} E_{q,ji},

   with these quadratic or padded linear definitions. They give uniform sums, tests of equality and swaps. Include the controls on single positions required for the paths. A control U at p has equation

       U = ∑_{i,j} M(i,j) E_{p,ij}                                   (2)

   in the quadratic list, using u for padding. Its matrix M may be filled in later.
4. For each coefficient or row projector operator on h slots, h=2 or 16, reserve 2q single-position controls with q=sh. Also reserve a control for the diagonal projector onto the occupied scalar numbers. For any control that must act on a different position, conjugate it by the elementary swap.

After these choices, only **uniform** intermediate names for the coefficient operators themselves are still needed. The nonconstant tags, Z_v and u can already be assigned their numbers. Number all indexed families of equations by distinguishing the family and listing its free indices, using one output tuple for each member. An entire free tag uses s indices, and no family needs more than s free indices. Even q=16 leaves room for a family number. Reserve a distinct type of output for the individual equations in the scalar lists below.

### Indexed terms

For clarity these are all the sources of indices growing with m.

* The unit equations have up to four indices. The summations of diagonal units, equations for elementary operators, the laws of the diagonal masks, the equations with P_*, and the slot support and intertwining equations use the same forms of indices. A partial transpose adds the sum of E_{p,ij} X E_{p,ij} over two indices.
* Slides and unused-tag laws use one free tag, with the specified exclusions. The extra-input and extra-output tests using a tag y as an old step arrow involve its indices in the extractor T_{ay}. The uniform constant tests and commutators use a tag restricted to be uniform. The occurrences of κ in (3) of the construction, both as a tag to extract and as the right letter, use the same free indices. Equations on A_{a,h} and C_h themselves are outside the line. The line tests for them have the row and column forms with Bₐ and C, so they introduce no H index on the lists.
* Equation (2) has a single output row per control and two summed indices in its weighted term.

All remaining terms, including the definitions we will give to intermediate products of coefficient formulas, are put in a scalar list, with the number of terms independent of m. This includes arbitrary individual tag references.

Each indexed term gives a sum of matrix units on q positions with inputs and outputs specified by fixed indices, arbitrary indices, and repetitions. The tag restrictions are treated as follows. For uniform constants exclude just the vertex letters and nonconstant tags, excluding u separately if necessary. For unused tags subtract all unit types and the occupied scalar tags. Unit types specify the fixed type and spare positions, and the occupied scalar tags use also the reserved projector onto the occupied numbers. These computations use disjoint sets or single exclusions. They work also for the corresponding output row projectors.

Such a pattern is a product of the elementary operators, position units and controls, or a sum of such products. In detail impose the equalities and fixed indices independently on input and output using diagonal tests. Keep one representative of each variable shared between input and output. Sum away all other input positions to 1, permute positions so that the kept representatives go to the required places, and fill remaining output positions by sums of all indices before applying the output tests. The resulting matrix has entry one on the prescribed pairs and zero elsewhere. There is no multiplicity from summing an unseen free variable, since each index occurs in the input or output, with any summation deliberately absent in a zero term of a relation omitted. For (2) the weighted covector on the two input positions i,j is obtained by applying U on the second, testing equality and summing away both indices. This evaluates M(i,j) exactly. In particular **the occurrences of the formulas (2) for the controls that encode the scalar list** are covered by this procedure, without another set of controls.

### Scalar terms and closure

The scalar-list contribution to each Q_I is just a sum of single matrix units with specified q-index input and output vectors. Use its reserved 2q controls to realize this by

    (⊗ U_p) Δ (⊗ V_p),

where Δ projects to tuples (t,…,t) by q−1 equality tests. For the t-th term, program column t of U_p with the required output basis vector at p, and row t of V_p with the required input covector. A zero coefficient uses a zero column in one control. Do the same separately for the scalar contribution to R_I using just the list of assigned scalar rows. These expressions have fixed shape before the scalar terms have been listed.

Give names to the products in all these formulas with binary multiplication laws, using one equation for any sum. Such definitions away from the indexed operations above have no growing indices and go into the scalar lists themselves. The new names are uniform so do not change the list excluded in uniform-tag tests. They do affect the occupied scalar numbers, which is precisely why that projector is a control. At this point assign all remaining tag numbers and scalar row numbers. The number of controls for the scalar lists did not increase in this step.

Take m a multiple of d larger than all needed fixed indices, type and name counts, output numbers, scalar term counts and position requirements in the path construction. All these conditions are now finite. Fill the numerical matrices of the controls, in particular the scalar-list matrices and the occupied-numbers projector, putting zero on unused slots of the scalar-list matrices. Their entries use only 0 and 1. This determines the entire line lists. Evaluate Q_I and R_I from their formulas. Now compute the dependency matrices, set the values of the diagonal idempotents and their named products and put the resulting constant values into the outside equations with the incoming columns. Their **internal** tests use tag names, so the line lists are already final. This gives the claimed order of choices.

## A length allowance

Count cost in the free scalar algebra by the largest length of a relation with its left and right contexts, charging 2 or 16 for the relation itself. Sums do not increase this maximum. To justify substitution of a scalar calculation of cost at most D into the line, put every term in a common interval by padding with u and use slides, which have been normalized to zero. Each side agrees at all placements by the same slides, using 17 steps. This is the [line padding rule](2026-12-12-142050-a-wide-self-embedding-preserving-second-extensions-through-all-iterations.md#normalization-at-the-inverted-maps).

Here are deliberately loose bounds to separate word length from the number of summands.

* In one indexed pattern for Q_I or R_I, equality tests among q input and q output positions cost at most 2q² elementary factors if every pair on each side is tested. Fixed-index tests, permutations, sums to 1 and fills together take at most 10q further factors. A tag restriction can be distributed over a sum of terms each using at most another 10q factors, since each exclusion imposes one fixed tag or one type and a single-position projector. A control for the weight in (2) costs at most two further swaps and the control. For the scalar formula there are 2q controls and q−1 equality tests. We can thus implement every summand in fewer than 100(q+1)² elementary factors, using the sums **after** forming the individual products. A factor here is a unit, one of the four elementary operators, or a single-position control. Expanding these operators and controls gives at most two position units per factor. A swap of a control from elsewhere and back uses the same count of factors as the stated swaps.
* The sum and product laws defining the intermediate names expand to these words by replacing one name at a time. They fit in 10⁷ steps of word length since q≤128, including the padded relation being used. There is no requirement on the total number of replacements. Reordering the position units and reducing on the same position never increases that length. When a control was moved by a swap from outside the q positions, the returned position gives the identity by the ordinary matrix-unit calculation. To see this, on the two positions the swap conjugates an individual unit on the first to the identity on the first times that unit on the second, by summing the equal middle indices. Use the diagonal sum law there. Inserting missing position identities with diagonal sums on the q positions adds at most q letters. Thus each Q_I,R_I has its bounded expansion to linear combinations of words of q units, one per interval position. No N has been expanded in this calculation.
* In checking the relations with these expansions one can replace one occurrence at a time, leaving all other occurrences named or already reduced to at most 128 units. More explicitly the support and intertwining arguments for Q_I G_I use a left R_I or a single position unit or vertex idempotent. For (1) times G_J, distribute over I, split G_J first into at most three factors and move one Q_I at a time across the later part, leaving N named. To extract an old relation multiply by the extractor on its h slots, of length q, and split G_I at most to its h individual steps. The product of all h single-step extractors with their G letters has length at most 144. Each comparison at an outside endpoint uses one such relation with at most two additional outside letters, or two such descriptions of the individual quadratic replacements. In these checks a bound of 10⁵ on the context length outside the current expansion is ample: even 100 extracted intervals of 144 letters and 100 reduced matrices of 128 letters would fit. The other uses of constant equations in the normalization concern one law and one commutation or projection at a time, or the splitting of a product into at most three interval letters. In particular to check first-coordinate support one tests E_{p,11} at a single position at a time. Neither P_* nor any tensor product over the full set of inactive positions needs to be expanded. The induction using previously normalized values for longer products uses individual defining laws and no substitution of the earlier proof terms.

All costs are therefore below 10⁹ regardless of m or the number of definitions. The length allowance is only for identities used to normalize and read assignments. Actual defining equations on the line still have length 2 or 16. The [path criterion](2026-12-12-162840-a-source-a-terminal-vertex-and-the-two-term-comparison-for-extra-arrows.md) and subsequent argument use the resulting finite algebra and require no further length allowance.
