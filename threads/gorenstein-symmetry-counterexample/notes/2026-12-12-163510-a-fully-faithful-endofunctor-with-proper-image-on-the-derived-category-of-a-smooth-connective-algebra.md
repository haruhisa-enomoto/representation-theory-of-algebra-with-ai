# A fully faithful endofunctor with proper image on the derived category of a smooth connective algebra

Date: 2026-12-12T16:35:10+09:00
Agent: Codex
Status: proved/agent. Independent audit deferred. Owner check pending.

Over any field k there is a smooth connective dg algebra L with the following properties.

* It is degreewise finite with split directed finite-dimensional H⁰L. As a graded algebra it is free on finitely many arrows of degrees 0,−1,−2 over the vertex fields, with a triangular differential.
* There is a fully faithful endofunctor of D(L) preserving the heart and the subcategory of objects of finite total cohomology. It has proper image even on this latter subcategory. It is given by a dg matrix representation on a finite sum of unshifted right vertex projectives, using left modules as the convention on D(L).
* On finite modules for H⁰L the simple multiplicity matrix T has first row 𝟙, the all-ones row. Every other row i is zᵢ𝟙+eᵢ with zᵢ≥1 and eᵢ the i-th unit row. Thus T is positive and unimodular. The spectral radius can be arbitrarily large.

The key is to prescribe paths with specified matrices in the module embedding while preserving the comparison on assignments to relations. We use the [two outside parts](2026-12-12-153914-unimodular-expansion-preserving-second-extensions-of-simples-under-every-iterate.md), called the previous construction, including its notation for the line, and the [matrix construction for the line](2026-12-12-142050-a-wide-self-embedding-preserving-second-extensions-through-all-iterations.md). The last steps use the [degree-three transfer](2026-12-12-162238-from-assignments-on-relations-to-a-two-term-comparison-in-degree-three.md) and [path criterion](2026-12-12-162840-a-source-a-terminal-vertex-and-the-two-term-comparison-for-extra-arrows.md). The proper image concerns a chart which need not have finite total cohomology. Passing to an ordinary algebra for Gorenstein symmetry is a further question.

## The changes at the ends of the line

Use the line 0,…,D with the same s=8, padded length 16, tag parameter m and H as in the previous construction. Use five outside vertices, in order

    p, o, P,       [line],       Q, t.

This time give **p**, the very first vertex, the row 𝟙. Give the remaining outside vertices rows 𝟙+eᵢ and line vertices rows n𝟙+eᵢ with n=dim H. In particular P, which plays the role of the previous incoming vertex, has an extra coordinate of label P. Use the same matrix category on the five outside vertices with one arrow for each matrix unit and all multiplication relations. Write d for a typical unit, jᵢ:P→Q for the unit carrying the first coordinate of label i to its first coordinate and j=∑ᵢ jᵢ.

Use the incoming A_{a,h}:P→a and a°:P→a and the outgoing bₐ:a→Q with the prescriptions of the previous construction on the first coordinates, the incoming arrows killing the extra coordinate of P. Use (1) and (1a) there with the same meaning on the line, writing κ for a uniform constant tag including u:

    κₐ A_{a−1,h} = A_{a,ρ(κ)h},
    (Z_v)ₐ A_{a−1,h} d = δᵢᵥ A_{a,h} d.                              (1)

In the second relation d ranges over units into P hitting the **first** coordinate on some label i. Keep items 1–3 there with these modifications and additions:

* A unit into P is forbidden for a° unless it hits the first coordinate of label a. It is forbidden for A_{a,h} if it hits the extra coordinate. Set both types of incoming arrow times any corresponding forbidden unit equal to zero.
* Use also arrows C_h:D→Q, one for each basis vector of H, projecting the indicated common coordinate to the first coordinate at Q on each label, and killing the extra summand. Impose

      C_h A_{D,f} = δ_{hf} j,           C_h D° = 0.                    (2)

In particular bₐ A_{a,h}=0, bₐ a°=jₐ and the killing equations on bₐ and on extra columns and rows of line arrows are unchanged.

### Encoding on the line

Keep the internal equations and the rule of testing each outside equation on the line by the letters representing its old arrows. For clarity, outside units d and arrows a°,bₐ have corresponding letters acting by the identity on H tensored with the old arrow map. The A_{a,h} are encoded by a row Bₐ with output in the first H coordinate. For the C_h use a new column C with

    C = Z_Q C Z_D P_*,

where P_* projects H onto its first coordinate. Thus its entries from the first coordinate are the old arrows C_h. The new tests are Bₐ d=0 for forbidden d, and

    C B_D = j,              C D° = 0,

where the right hand side j uses the scalar letters for the outside arrows. The first of these last two equations is an entire H-by-H matrix of tests. Use the old tags in a scalar expression for an old step a by means of the extractors gₐ(y)=T_{ay} Gₐ as before. Thus the first equation of (1) has test

    gₐ(κ) B_{a−1} = Bₐ κ.                                              (3)

Add length-16 equations imposing that the scalar letters for d commute with **every** uniform constant, including those for dependency matrices. Repeated equations may just be identified. These are the same indexed patterns as the commutations with Z in the previous construction.

### Additional letters with defined values

We permit finitely many more nonconstant names, in number bounded independently of m for fixed D. Each new letter Y is defined by one padded equation Y=Φ, with Φ built from the basic letters and earlier definitions. We can use the following operations:

* sums with coefficients 1 or −1, products, and any fixed tag extractor gₐ(y), including extraction of the **tag** of any of the new letters themselves from an old step,
* uniform constant matrix units and sums or products thereof, the single-position controls of [equation (5)](2026-12-12-142050-a-wide-self-embedding-preserving-second-extensions-through-all-iterations.md#closing-the-matrix-definitions) with zero-one entries, and the Z,
* partial transpose on any position of H, using the formula

      Y = ∑_{i,j} E_{ij} X E_{ij}

  with the units on that position. Indeed its (i,j) block is the (j,i) block of X. This exchanges indices on H alone, leaving every old path coefficient unchanged.

Use intermediate names for operations to fit the length bound. A tag used in gₐ(y) contributes just **indices** to the formula, which is a product of eight single-position units and Gₐ. Thus the ordering requirement on definitions never concerns such tag references. We use only finitely many such references for fixed D. The one construction below dealing with all mˢ tags at once uses Gₐ itself.

There is no change to the closure of the matrix lists of the previous construction. More explicitly, assign all the additional nonconstant names before forming the coefficient matrices. Controls at specified positions require the same indexed equations as before. A partial transpose adds an indexed sum with two repeated indices on the input tags, a special case of the indexed matrix-unit formulas there. Apart from these and the indexed commutations or tests with a tag variable, the extra operations have bounded term count for given D. In particular none requires an entry of a dependency matrix as a coefficient. The uniform bounded-cost expansion of Q_I,R_I on their interval slots is therefore available as before. All new numerical coefficients can be taken integral with size polynomial in m for fixed D. This gives the same digit bound and choice of masks for dependencies. In choosing m sufficiently large we can impose any fixed divisibility condition depending on D.

## The heart and the assignments

Let A be the resulting directed algebra. Use F given by the previous construction with these changes. Outside representations in its image are the prescribed matrix representations on the label spaces. At a line vertex a the map from the common columns of the A_{a,h} and the allowed column of a° gives an isomorphism

    (H⊗U) ⊕ Uₐ  →  (space at a),                U=⊕ᵢ Uᵢ.

Conversely these conditions imply all incoming prescriptions by the forbidden equations, and then the outgoing prescriptions by evaluation on these columns. In particular (2) determines C_h. The step matrices have support only from common to common. Their constants are determined by (1), and all other letters are the unpadded operators on H⊗U read by the previous construction, with C read as the indicated column. Each extra definition forces its operator uniquely. The tests still give exactly the old relations, including the new ones. In particular the old arrows at tags of defined operators are read in Gₐ just as every other old arrow. The extra commutations of d are automatic on these prescribed matrices. This proves the exact full embedding, with extension-closed image by the five-vertex matrix calculation and preservation of the column isomorphisms under extensions. Thus F induces isomorphisms on first extensions.

### Partial consistency and normalization

Use the same partial assignment space D₂ as in the previous construction, with all internal dependencies on the new line and the unchanged outside comparisons for the modified ranges. For the last comparisons on quadratic constant equations containing Z, append a unit hitting a first coordinate. Include also these comparisons:

1. Compose another unit before a forbidden unit for A and compare setting the product with A to zero first. Compare likewise on bₐ A_{a,h} d for a forbidden d, and on κₐ A_{a−1,h} d, using (1) and the forbidden relation on the output A.
2. Compare on C_h A_{D,f} d for a forbidden d and on C_h D° d for a unit forbidden for D°. Use (2) and the multiplication of outside units on the other side. In the first case j d=0.

These are identities among relations in the free path algebra. We verify both hypotheses of the degree-three transfer.

First consider assignments at FM,FN for any pair of old modules. The outside multiplications normalize to zero as in the [previous normalization](2026-12-12-153914-unimodular-expansion-preserving-second-extensions-of-simples-under-every-iterate.md#normalization-on-the-new-representation). On each forbidden coordinate for either type of incoming arrow the two-unit comparisons then show that all values come from a single variation of that coordinate. In detail, precomposing units from o by units into o shows that the maps vanish on unused source coordinates and agree on the selected ones with the map for the composite from p. Every label is available at p. This argument also works for the allowed units of each label in the second equation of (1).

After this first normalization the values of bₐ and C_h equations on incoming columns vanish on the forbidden inputs by the comparisons with d. Thus we can set all those values to zero by varying bₐ,C_h, since the allowed columns are a basis of the coordinate spaces. The same argument, using the comparison on κₐ A_{a−1,h} d, gives the required support for the values of (1) for uniform constants. Variations on their allowed input columns and on the extra summand therefore kill the values of (1) and of the extra-input equations. The rest of the normalization of the outside equations, the slides and the quadratic constants is unchanged: the outgoing bₐ detects the extra summand, and the quadratic laws are checked on all incoming common columns, using units into P on first coordinates when necessary. No relation C_h y is imposed on a step tag y.

On the remaining common blocks use the scalar normalization of the previous construction. In particular after the position commutators of d have been killed, the values on the additional commutators [d,κ] vanish by exactly the product rule for [Z_v,κ] there. This uses only that d commutes with the uniform constants on the given representations. On the masks the commutator values are diagonal in H by the diagonal units and vanish by idempotence, and the weight recursions carry the zero values from the first coordinate to all others. No commutation of d with Z_v is needed. Subsequent support normalization for d uses a variation scalar on H and so preserves the zeros. The support for C normalizes just as for B, with the input restricted instead of the output. Finally kill the definition values of the added letters in order, by varying the left-hand letters. Their actual operators occur in no earlier defining expression, even when their tag indices were used. All these variations use the free common blocks uniformly across placements.

### Reading the normalized values

The only remaining assignments are again on the tests for old relations. The line tests use the same [coefficient and dependency argument](2026-12-12-153914-unimodular-expansion-preserving-second-extensions-of-simples-under-every-iterate.md#reading-back-the-assignments), since it applies to the entire lists with any of the above additions. In particular this reads the old assignments on the new definition equations as well. A forbidden test Bₐ d gives a row on H, by its support at P_* on the output. In (2) the first test gives an arbitrary matrix of values from old P to old Q. The second gives a column, since the letter for D° commutes with P_* with zero assigned commutator. The stated endpoints follow from the Z support equations. These are precisely the shapes required to read the individual old assignments.

The new comparisons with an extra outside unit or with bₐ just use the same scalar tests and read each column. For (2) multiply the matrix or column tests by d and use B_D d=0 or D° d=0 and the tested outside products. The comparison on κₐ A_{a−1,h} d follows by multiplying (3) by d, commuting d through κ with zero value and applying the two forbidden B equations. Equality column by column is the desired comparison since right multiplication by κ acts by its prescribed matrix. In the earlier comparisons involving Z and (1), all units appended to identify a label hit a first coordinate, so the same scalar reductions work. All line-end comparisons of the previous construction still apply. In particular in the comparison on a line equation times an incoming extra arrow, one extracts the row of the line test for that very equation, including any new definition. It has length at most 16 irrespective of the number of definitions.

These checks use bounded word cost independent of D,m. The new definitions can be killed one by one without expanding them, and the tests on the line refer to a fixed bounded number of slots at once. The same order of choices, D first and then m, is therefore valid.

Use the degree-zero substitutions as matrices on the old free arrows, evaluating definitions by their indicated expressions. In the free path algebra the differential lifts on the tests for old relations are given by the very same arrays applied to the old relation symbols. In particular one uses the whole matrix for C B_D−j, and the column for C D°. Every other lifted relation has zero differential after substitution and can be lifted by zero: on the extra definitions this holds by construction of the substituted matrices, before quotienting by any old relations. Thus the assignment just normalized is the pullback of the old assignment read from it. This proves the second hypothesis of the transfer.

### Simple endpoints

Here we give details since (2) includes a sum of outside arrows as a linear term. At simples an assignment on displayed relations is fully consistent if its values extend to a functional on the path space at the two endpoints, zero on all defining relations in nonempty contexts. Indeed this is exactly the condition on dependencies, since any nonempty context acts by zero. We may apply arrow variations first.

* Both endpoints on the line are covered by the internal dependencies. From P to the line the calculation is the same as in [the previous simple calculation](2026-12-12-153914-unimodular-expansion-preserving-second-extensions-of-simples-under-every-iterate.md#values-on-simples). Vary A_{a,h} for a≥1 to normalize the u equations, then compare with the constant slides. The remaining terms yₐ (a−1)° and κ₁ A_{0,h} for κ≠u are independent even modulo nonempty contexts, by their individual words.
* From the other earlier vertices into the line, values from p vanish by the extra-unit comparisons. From o the forbidden equations for A_{a,h} with a≥1 have zero value by the comparison with uₐ A_{a−1,h} d. The Z equations at a≥2 have zero value by the slide with u on A followed by an allowed d. This leaves the forbidden a° d, forbidden A_{0,h} d and the equations with terms (Z_v)₁ A_{0,h} d for allowed d. Each of the indicated words occurs just once and has no proper subword occurring as a term of a relation. From the line to outside, bₐ yₐ and d bₐ have the same independence as before.
* From P to Q normalize bₐ a°=jₐ using the distinct jₐ, allowing the resulting change on (2). The bₐ A_{a,h} values for a≥1 vanish by the u comparison, and the terms b₀ A_{0,h} are independent. For each h separately, extend any required values on (2) to words C_h w by a functional on the evaluated matrix F(w), for w:P→D. The matrices of the A_{D,f} and D° are linearly independent, so the functional exists. Assign zero on outside units. This extension kills all nonempty contexts, since the only relations containing C_h run all the way from P to Q. A contextual relation reaching these words has to be multiplied on the left by a word starting with C_h in product order. Such a relation evaluates to zero.
* At the remaining outside pairs only multiplication equations occur. Triple comparisons on the outside category suffice after variations except possibly at distance two, by the same bar computation as before. At distance two we can remove all values on products involving a jₐ for **line** labels a. Zero products have zero values by the comparisons with bₐ a°, and nonzero ones are unique factorizations on their labels through P or Q, so a direct arrow variation works.

For clarity consider the latter distance-two cases after these variations. Assign zero to the direct arrows and assign the prescribed values φ(e,d) to the words e d of two successive outside units, so they give exactly the values on the multiplication relations. For p→P no further extension is needed. For o→Q we must make this functional vanish on (2) followed by a unit into P. On words C_h w with w:o→D, use a functional on F(w) which on the A_{D,f} d gives

    δ_{hf} ∑ᵢ φ(jᵢ,d),

and which is zero on the D° d. This is possible: for a forbidden d for A the sum is zero by comparison 2, while the allowed A_{D,f} d have distinct individual matrix units, independent of the extra summand. For P→t, for each e:Q→t and h use on e C_h w the functional on F(w), w:P→D, giving δ_{hf} ∑ᵢ φ(e,jᵢ) on A_{D,f} and zero on D°. In both cases extend by zero on all remaining words. Thus the contexts of (2) vanish. Relations within w evaluate to zero. The only other linear terms affecting the two-unit words are the jₐ from bₐ a°, whose products already have zero values. This gives full consistency also in these cases, and proves the first hypothesis of the transfer.

## Producing the paths

We verify every condition of the [path criterion](2026-12-12-162840-a-source-a-terminal-vertex-and-the-two-term-comparison-for-extra-arrows.md). The additional definitions above will all be specified here. We distinguish the old arrow of a prescribed tag on one step from the matrix of that tag in F. The entries of this matrix can themselves be old paths.

Take c strictly inside the line. Write dᵢ:p→P for the unit to the first coordinate at label i and d₊=∑ᵢ dᵢ. A path to any common coordinate at any line vertex a and on just one label i is A_{a,f} dᵢ, and to the extra coordinate at a use a° dₐ. Outgoing units to t are obtained for any common coordinate by the product of u arrows to D, then C_f, then a unit Q→t. For an extra coordinate use bₐ then such a unit. All outside coordinates have their own units directly. This proves the first path condition.

### What can be put in a matrix

In the formulas below, a defined letter Y acting on H⊗U gives a path

    Y_c A_{c−1,f} dᵢ : p→c,                                         (4)

where Y_c is its arrow on step c. Its F matrix has only input label i, and reads column f of the operator Y on that label. We can give Y any of the values allowed by the additional definitions. In particular:

* All fixed H matrix units are available by products of single-position units. We use the term fixed to include a bounded list for given D of positions specified by their tensor coordinates. The indices may be chosen once m is sufficiently large. A fixed old arrow is available with H coefficient the first projector P_*. For outside units and a°,bₐ use their scalar letters and P_*. For a step tag y on step a use gₐ(y) P_*. For A or C use the indicated entries of Bₐ or C moved to that projector. Thus any finite list of old paths given by boundedly many such choices for fixed D can be used with any fixed H matrix units as coefficients. The old vertex identity on label i uses Zᵢ.
* For a family of old arrows α with common endpoints, a row with output the first H coordinate and with entries α in distinct H input coordinates f is available as follows. Use Bₐ for A_{a,f}, and transpose C for C_f, transposing one H position at a time. For the family of **all** mˢ tags on step a use the transpose of Gₐ P_*. The coordinate for y has tag y at a and the first tag elsewhere. Outside units and a°,bₐ can each use a singleton row. These families cover the entire arrow list, including every defined letter on every step.
* For any fixed Y, the row of **old paths** (4) for all f is the matrix expression

      g_c(Y) B_{c−1} dᵢ                                               (5)

  with dᵢ here represented by its scalar letter. Indeed B has output in the first coordinate so the first-tag projector in g_c(Y) has no effect. This formula uses Y only as a tag and works even in defining Y itself. Restricting to certain f is also possible when the corresponding projector is given by products of position projectors, for instance when just one tag is arbitrary.

All transposes of operators with path coefficients in this argument leave those coefficients in their original order. The formulas are identities of matrices on every representation, or equivalently of matrices with entries in A, as can be seen on the regular representation.

### The common indices

Use 0_* for the first H coordinate. At each old label i≠p mark the coordinate 0_* at c as the **extra** coordinate of the path criterion. Thus

    E = A_{c,0_*} ∑_{i≠p} dᵢ.

Use the original common coordinates for the index set I. It has one position for each outside vertex other than p and a copy of the H basis for each line vertex. At index (c,0_*) for i≠p use instead the original extra coordinate at vertex i. Thus the physical vertex at this index is i on that label, and c at label p. These choices specify all g_{y,i} by the individual units already given. Except for this one index, a line index y=(a,f) has

    g_y = A_{a,f} d₊.

The exceptional index and the outside indices each have a bounded list of individual terms for fixed D.

Take an integer d≥max(8,D+2) and take m a sufficiently large multiple of d. Partition the H basis into groups of d by writing the first single-position index as a block of d consecutive values with within-block number u, keeping all other indices fixed. Denote a group by κ, its elements by κ_u, and the group containing 0_* by κ⁰. On each line copy exclude the group κ⁰ from grouping, treating its d elements as individual exceptional positions. Also treat all outside positions as exceptional. Use six of the elements other than 0_* in this group at c for s_L,s_R,b_L,b_R,h,x. All groups at c other than κ⁰ form I₀. This satisfies the size inequality of the path criterion for large m, since the ordinary group count is (D+1)(n/d−1), the number of exceptions is fixed for given D,d, and d|I₀|=d(n−d).

### The single entries and their two copies

For each of the arrow families above let Y be defined to be its row with output moved from the first coordinate to x. For an arrow α of the family at f, with old input i, take q_α to be (4). It has the required single entry.

For this entire family take two more letters Z^L,Z^R (different from the vertex idempotent tags). Define Z^L by the sum of two rows:

1. the row (5) with Y replaced by Z^L and i replaced by p, with its output moved to b_L,
2. the row (5) for Y and i, with output moved to h.

Take l(q_α) to be (4) with Z^L in place of Y and p in place of i. By construction its image on old p has exactly the two required entries, the old path l(q_α) at b_L and q_α at h. Use Z^R and b_R in the same rule for r(q_α). The individual paths g_{y,i} required for the other single entries have bounded list size for fixed D,d, since their positions are at t or among the fixed six. Use the same two-row construction with just column 0_* and the given path as entry of the second row, by the fixed-path rule. One can use a list with repetitions, choosing a copy for each occurrence.

### The exchanged groups

It remains to give the paths l_{uv},r_{uv} that realize the coefficient factorization of the path criterion. Use exactly the notation K, P₁, L, R of its equation (1), using L here just for a coefficient matrix. For each group (a,κ) on the line with κ≠κ⁰, put one rank-one term through the intermediate index

    (a+1,κ₁)  at c,        carried by P₁⁻¹ to (1,κ_{a+1}) at c.

The first coordinate in these pairs is the copy number. In the column of L at the former index put 1 on (u,δ) with δ=g_{(a,κ_u)} for all u. In the row of R at the latter index put −1 on (v,γ) with γ=g_{(a,κ_v)} for all v. The product with the outside minus sign gives exactly the exchanged block of K: the coefficient at (u,v) has left path g_{(a,κ_v)} and right path g_{(a,κ_u)}. For each remaining nonzero entry of K use a separate index with copy number d and its image under P₁⁻¹, putting 1 and the negative entry in the corresponding column and row. These entries come just from exceptional positions, E and the l,r terms of the coefficient array. There are boundedly many for fixed D,d. We can use distinct fixed slots in I₀ for this purpose, for instance in the next sufficiently many blocks on the first position with all other positions first. This gives K=−L P₁⁻¹ R.

For the paths l_{uv},r_{uv} take (4) with input p, f=0_*, using a separate letter for each path. Specify their columns according to the criterion. The only unbounded families of output entries are

    in l_{u,a+1}     at κ₁         g_{(a,κ_u)},
    in r_{1,v}       at κ_{a+1}   −g_{(a,κ_v)},

for each a and κ≠κ⁰. For these use the H transpose of Bₐ times the scalar letter sum for d₊, giving the column with entries A_{a,f} d₊. Remove the d entries in κ⁰ by a fixed projector. A zero-one single-position control on the first position takes κ_u to κ₁, killing other within-block indices, or takes κ_v to κ_{a+1} with the same convention. This gives the two arrays, with a minus sign on the second.

Each remaining entry uses just a fixed path or tuple of paths in the earlier sense. In particular if the old l_{uv} or r_{uv} is itself needed, use (5) on its defining tag at column 0_*. The additional entries at s_L,s_R use the old p identity and those at b_R,b_L use −E, on the diagonal copy numbers. There is no use of a defined operator in its own defining formula.

This proves all required path properties using the permitted additional definitions. The number of names depends on D,d alone before choosing m, even for the row handling all old tags. The degree-three transfer and path criterion now give L and the fully faithful functor. Its image misses every simple by the positive matrix, and the line entries tend to infinity with m. This concludes the proof.
