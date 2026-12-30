# Unimodular expansion preserving second extensions of simples under every iterate

Date: 2026-12-12T15:39:14+09:00
Agent: Codex
Status: proved/agent. Independent audit deferred. Owner check pending.

Over every field there is a split finite-dimensional directed algebra R and a fully faithful exact endofunctor F of mod R with the following properties.

* The image is proper and closed under extensions.
* The simple multiplicity matrix is **positive and unimodular**, with spectral radius as large as desired.
* The maps on ordinary second extensions between simples induced by Fⁿ are isomorphisms for every n≥1. For any fixed finite modules M,N the dimensions of Ext²(FⁿM,FⁿN) remain bounded.

We do not assert that F preserves derived Hom. The construction combines the [second extension calculation on a line](2026-12-12-142050-a-wide-self-embedding-preserving-second-extensions-through-all-iterations.md), henceforth the line calculation, with the [matrix category](2026-12-12-150008-orthogonal-exceptional-modules-with-arbitrarily-large-unimodular-dimension-matrix.md#the-directed-algebra-and-its-last-extensions). The earlier [unimodular example](2026-12-12-152133-a-proper-wide-self-embedding-with-a-positive-unimodular-multiplicity-matrix.md) had growing second extensions. We will use two extra parts at the ends of the line to control the extra coordinates independently.

## Parameters and the prescribed representations

Use a sufficiently long line of vertices 0,…,D. Put three further vertices before it, ending in p, and two after it, starting at q. Call those five vertices the outside vertices. Write l for the total number of vertices, S=kˡ, and use eᵢ for the i-th unit row. All arrows are strictly forward. Products are written in composition order, and we use covariant representations.

Put s=8 and L=16. As in the line calculation let m be sufficiently large after D is chosen, write H₀ for the tensor product of D slots of s copies each of kᵐ. Use

    H = H₀ ⊗ H₀ ⊗ H₀^{⊗3},         n=dim H.

Only the first H₀ carries the D active slots. All other positions are inactive for every interval. The prescribed spaces at a representation on old spaces Uᵢ will be Vₐ ⊗_S U, where U=⊕ Uᵢ and the coordinate dimensions of the right S-modules Vₐ are

    at p                   𝟙,
    other outside a        𝟙 + eₐ,
    line vertex a          n𝟙 + eₐ.

Here 𝟙 is the all-ones row. The resulting matrix T is unimodular by subtracting multiples of the p row. On a line vertex the prescribed space is (H⊗U) ⊕ Uₐ. Call these the common and extra summands.

Between outside vertices use the entire matrix category on Vₐ in the stated order, with arrows d for all individual matrix units between distinct increasing vertices, and relations composing any two such arrows to their product (possibly zero). These arrows act by the given matrices. Choose at each i a first coordinate in the i-block of V_q. Write jᵢ for the matrix unit p→q from label i to that coordinate.

At every line vertex a include the following arrows:

    A_{a,h}: p→a          for each basis vector h of H,
    a°: p→a,
    bₐ: a→q.

Their prescriptions are inclusion into h⊗U, inclusion of Uₐ into the extra summand and projection of this extra summand onto the coordinate used in jₐ. The inclusion into the extra summand is taken to be zero off label a. Use linear notation in h. Write t for either incoming type.

On step a from a−1 to a take the same alphabet of mˢ tags as in the line calculation, including u and constants c and the other letters x. Here u is counted as a constant with prescribed matrix 1. On the common summand every constant has prescribed matrix ρᵢ(c) on H at each label i. This matrix is independent of i except for the letters Z_v, which are now constants with ρᵢ(Z_v)=δᵢᵥ. Every tag acts only from common to common, and u there acts as the identity.

## Relations involving outside vertices

In addition to the outside composition equations, use the following relations.

1. a° d=0 for any outside matrix unit into p on a label other than a. Also d bₐ=0 for any matrix unit out of q killing the chosen coordinate of jₐ.
2. bₐ A_{a,h}=0 and bₐ a°=jₐ.
3. For any step tag y, writing yₐ for its copy on step a,

       yₐ (a−1)°=0,                 bₐ yₐ=0.

4. For every uniform constant c including u,

       cₐ A_{a−1,h} = A_{a,ρ(c)h}.                                 (1)

5. For any matrix unit d into p on label i impose

       (Z_v)ₐ A_{a−1,h} d = δᵢᵥ A_{a,h} d.                          (1a)

The remaining relations are internal to the line. We next describe them first with u=1. All scalar equations will be put on the line with padding by u on the right, at every possible placement.

## Internal equations and reading the old arrows

We detail the changes to the line calculation. Use its slides u y=y u and quadratic constant computations, also the equations on Z now as **quadratic constant** equations (orthogonal idempotents with sum 1, commuting with the position matrix units and P_*). For each quadratic equation on constants, replacing the Z_v by δᵢᵥ gives either a tautology or an equation with no Z_v. The other quadratic constant equations use no Z_v as letters. In particular using the *tag* of a Z in a matrix-unit coefficient computation does not require the corresponding Z as an operator.

Use the same notation Pₐ for the first-tag projector on slot a, P_* for the first-coordinate projector of H, and T_{a c} for the product of s units taking tag c to the first tag on slot a. At padded length L use these letters and tests.

* Retain Gₐ and G_J as in the line calculation, with support and all inactive-position intertwinings, every nontrivial split of a longer interval J and all tests Q_I G_I=0. In particular Gₐ=Zₐ Gₐ Z_{a−1} Pₐ. The Q_I always refer to the **actual** line equations of the present construction. Put gₐ(c)=T_{a c} Gₐ for any tag c.
* Use a letter for each old outside arrow d and each old a°,bₐ. Require it to commute with the position units and P_*, and require Y=Z_w Y Z_v for its old endpoints v,w. We use the same symbols for these scalar letters when writing the tests.
* For each a use a letter Bₐ, with

       Bₐ = P_* Zₐ Bₐ Z_p.

* Impose the old outside composition equations and items 1–5 of the preceding section using these letters, with the following replacements. An entire family A_{a,h} is replaced by Bₐ (one equation in place of all h). A line arrow yₐ is replaced by gₐ(y). For (1) the equation is

       gₐ(c) B_{a−1} = Bₐ c,                                    (2)

  where u on the right gives 1. For (1a) use gₐ(Z_v) B_{a−1} d = δᵢᵥ Bₐ d.
* Include [Z_v,c]=0 for all uniform constants c as additional length-L equations. The position units and P_* already have these commutations at length two.

The equations fit: the longest additional products use one extractor of length s, one G and at most two further letters.

## The finite matrix definitions

Use the [matrix lists](2026-12-12-142050-a-wide-self-embedding-preserving-second-extensions-through-all-iterations.md#matrices-for-the-equations-of-the-line) Q_I of coefficients, R_I of row projections, and N_{t,J,I} of dependencies with the equations ∑ N_{t,J,I} Q_I=0. The Q_I,R_I act on the active slots of I. We modify the dependency matrices as follows. First compute the required row dependencies just on H₀. Extend each resulting matrix to H by tensoring with the first-coordinate projector on all auxiliary positions. This still gives the same equation, and detects all dependencies on H₀. We will test them on the auxiliary first coordinates.

We need two different properties of the matrix definitions.

* Q_I and R_I must admit the same bounded-cost replacement by expressions in matrix units on their indicated slots as in the line calculation.
* Once the quadratic constant equations and the commutations of Z_v with position units and P_* have been given zero values in the assignment computation below, every [Z_v,c] must also have zero value. We arrange this even for the dependency matrices. We need no bound on the cost of expanding an entire dependency matrix in position units.

Here are details of the choices.

### Encoding the dependency matrices

Write n₀=dim H₀. The entries to encode may be taken to be signed integers mapped into k, with fewer than n₀³ binary digits for sufficiently large m. In fact the final line lists below have integer coefficients bounded by a polynomial in m for fixed D, before reduction in k. They include **no entries** of the dependency matrices. Take an independent row basis from the indicated rows of the Q_I at each J and express every further row against it after multiplying by a nonzero minor of maximal rank over k. This gives a spanning list of dependencies by determinants of size at most n₀. With integer lifts of the coefficients these have O_D(n₀ log m) bits by the determinant expansion. This works over any characteristic.

Use the second H₀ to hold an output index and H₀^{⊗3} to hold the binary place t, starting at zero. For each matrix take two diagonal idempotents on H, with diagonal entries the t-th digits of the positive and negative parts of the lifted entry at the indicated input and output indices. For each such letter M include just M²=M and commutation with the individual diagonal units at every position among its quadratic defining laws. Its entries will be prescribed by (1).

Implement the matrix by first projecting auxiliary positions to the first coordinate, then filling those positions with the sum of all indices. Apply the difference of the two diagonal masks, weight by 2ᵗ, sum the input and place indices to their first coordinates and swap the second H₀ into the first. This is the desired matrix tensored with the auxiliary first-coordinate projector. All these operations other than the masks and weights use products of the individual sums, projections and exchanges in the line calculation. Name products with binary multiplication equations. The number of names can depend on D.

For clarity, the diagonal weights can be implemented **without** using large numbers in the line coefficients. At the j-th base-m position of t, starting with j=0, use a scalar operator bⱼ and a diagonal operator Wⱼ. Starting at b₀=2, impose

    Wⱼ E₁₁ = E₁₁,             Wⱼ J = bⱼ J Wⱼ,
    b_{j+1} = bⱼ ∑ₐ E_{a m} Wⱼ E_{m a}.

Here the units are on this position and J=∑_{a<m} E_{a+1,a} shifts the basis. Use extra names for intermediate products to make the equations quadratic. In the last sum, to avoid names indexed by a, one may instead use the following equivalent scalar extraction. Copy the last diagonal entry to the whole position by the equation

    b_{j+1} E_{a1} = E_{a m} (bⱼ Wⱼ) E_{m1}       for each a,

naming the common right subproduct (bⱼ Wⱼ) E_{m1}. Use this latter version and define J by a single-position control (equation (5) of the line calculation). The prescribed values are bⱼ=2^{mʲ} and Wⱼ with entry bⱼ^{a−1} at index a. Thus the product of the Wⱼ gives the required weights. No division is needed.

### Closing the lists

Use the [construction of the expressions for Q and R](2026-12-12-142050-a-wide-self-embedding-preserving-second-extensions-through-all-iterations.md#closing-the-matrix-definitions). Include a quadratic equation c u=0 for every unused tag c. We spell out the additions to that construction to check finiteness and order of choices.

For fixed D there are finitely many new scalar names independent of m. The additional loops through unbounded index sets are position intertwinings, lists for arbitrary tags and for uniform constant tags, the unused tags, and the weight and mask equations just given. Except for the unused-tag test, these have the same indexed shapes as the old intertwinings, extractor and unit formulas. The last index m is a fixed index for the unit expressions, and the shift J is handled just as any other single-position control matrix. The finite list excluded in testing whether a tag is a uniform constant other than u consists of u, Z and the nonconstant names, determined from the start. Equation (2) uses no numerical entries of a matrix required after the lists are made. The mask definitions do not use their entries either. All other new terms are scalar terms, including the outside unit products.

For unused tags, the occupied types for single-position matrix units have their fixed tag shapes and their two freely varying indices. For the type reserved for scalar names (including u) use a further single-position control, the diagonal projector on the assigned scalar numbers, whose entries are set after naming all products. The other indices in a scalar tag are fixed. Thus the unused-tag projection is the identity minus the sum of these occupied projections. It can be inserted into the formula for the indexed list on all tags, with the same restriction on its row projector. The equation defining that extra control itself has the form of (5) in the line calculation, so its entries need not be known while designing the formulas.

In particular choose first all locations, types, operations and the scalar names for the masks and their computations. Form the same bounded expressions for Q_I,R_I using the indexed patterns and the controls for scalar lists. Name intermediate products, assign remaining tags and rows, take m large, and fill in the single-position control entries including the scalar-list data. For the coefficient bound used above, the scalar-list controls require just the individual scalar coefficients and unit vectors, the other controls use zeros and ones, and the indexed sums have polynomial size in m. The potentially large weights never occur as literal line coefficients. Only now compute the dependence spaces, choose the masks and prescribe all values in (1). In particular no mask computation is used **as a subexpression** of a formula for the coefficients of the line. Its defining equations enter those lists as ordinary data. This gives the bounded proof cost for Q_I,R_I independent of D,m.

Suppose the outside representation has the prescribed form, and that at each line vertex the incoming t's on their indicated labels assemble to an isomorphism from the prescribed space. These conditions identify the incoming maps and, by item 2, also the bₐ. Equations (1), (1a) and item 3 identify all constants and give the common-to-common support of the other letters. Slides identify copies. On the common summand every equation now has its unpadded scalar meaning.

The letters representing d,a°,bₐ have form 1_H tensored with the old map. The Bₐ give arbitrary rows on H with values the old arrows A_{a,h}. The Gₐ encode the old step arrows as in the line calculation: on slot a the column at the first tag has the arrow maps in the rows of their tags, with all other columns zero and identity on inactive slots. Hence gₐ(c) gives the old cₐ with projector Pₐ. This projector causes no loss in a test, since in (2) the B output is the first coordinate and in the support tests the other letters are scalar on H. The Q_I tests give exactly the old line relations, and the remaining tests just described give all old outside relations. Conversely every old representation gives these prescribed maps. Intertwiners are precisely the old maps since the outside category already identifies them on the label spaces, the t's identify them on the line, and all old arrows are read off from the indicated letters. This proves the fully faithful exact embedding with matrix T.

The outside condition is extension closed by the bar computation on five outside vertices in the matrix category. Indeed the only possible positive extension between prescribed columns there is in degree four. In an extension the incoming maps then still assemble to isomorphisms by the short exact sequences on source and target. Thus the image is extension closed. It omits every simple by positivity.

## Which dependencies to use

Use assignments on relations and the quotient by arrow variations as in the [conormal description](2026-12-12-114347-preserving-second-extensions-of-simples-through-arbitrarily-many-iterations.md#assignments-to-relations). Thus a relation f:v→w receives a value Mᵥ→N_w. A term a f b receives that value with the actions of a on N on the left and b on M on the right. When we specify two reductions to the same polynomial, require the sums of the values of the successive replacement differences to agree.

Define D₂(M,N) using the dependencies below. All are identities in the free path algebra on the stated presentation.

* Use all dependencies internal to the line and all triple composition comparisons on the outside vertices.
* For each of a° d=0 and d bₐ=0 in item 1, compare with composing an additional outside matrix unit on the same side first. A nonzero composite is still forbidden.
* For bₐ t compare reducing first on either applicable side with an additional forbidden unit, that is, on bₐ a° d with a° d=0 or on d bₐ t with d bₐ=0. Compose any resulting outside arrows.
* Compare yₐ (a−1)° with reducing a forbidden matrix unit on the right first. For (1a) compare with composing an additional unit on the right first. Also compare bₐ yₐ with reducing a forbidden unit on the left first.
* On bₐ yₐ (a−1)° compare killing at either end. On bₐ cₐ A_{a−1,h} for a uniform constant compare killing on the left with applying (1) and then item 2. For Z_v do the same after appending d on the right, using (1a).
* For every line relation f compare reducing f (a−1)° by f or by killing its first arrows if its first step is a. Dually compare b_z f at its last vertex z. For any quadratic constant equation, **including slides of constants**, compare reducing it on A_{a−1,h} with applying (1) twice for equations without Z. For equations containing Z append d on the right and use (1) or (1a) as appropriate. The final sum vanishes by the prescribed constant matrices.

Since full consistency computes ordinary Ext², it injects into D₂. We claim

    dim D₂(FM,FN) ≤ dim D₂(M,N).                                      (3)

## Normalization on the new representation

Fix an assignment at FM,FN. The following changes by variations normalize it.

1. Kill the values on the outside composition equations. Triple comparisons suffice by the normalized bar complex for the matrix category on the outside vertices: the term on pairs consists precisely of the assignments, and the triple coboundary is the stated comparison. The degree-two cohomology is zero on these modules.
2. Vary each incoming a° to kill its forbidden values. For detail, in the p space each forbidden coordinate i≠a receives the individual matrix units from earlier vertices. Their assigned maps vanish on all columns other than the selected one and agree as maps on that label, by the two-unit comparisons. Indeed for units d from the immediate predecessor of p, precompose by arbitrary units from the earlier vertex into that domain. Zero products test all unselected columns, and all products selecting the same column into p compute the same specified assignment from the earlier vertex. This also determines the values for units from that earlier vertex. Thus a single variation on each forbidden coordinate suffices.
3. Vary bₐ to kill the values on bₐ t. By the comparisons with a° d=0 the value on bₐ a° factors through the indicated input label. Those input columns together give the whole space at a isomorphically. The comparisons on d bₐ t now give zero also on d bₐ=0 of item 1.
4. Vary the constants on each step separately on the incoming columns, killing (1), (1a) and the values on cₐ (a−1)°. For (1a), the two-unit comparisons give the required factorization through each label by exactly the argument in step 2. The comparisons with forbidden units give factorization on an extra column. The comparisons with bₐ give zero values on bₐ cₐ. For a nonconstant x use its extra input column and its extra output row to kill the values on xₐ (a−1)° and bₐ xₐ. The first factors through the prescribed input as before and the second lands in the indicated output coordinate by the comparisons with forbidden outgoing units. At the common corner they agree by the two reductions of bₐ xₐ (a−1)°. The common-to-common block of the variation is still free.
5. All remaining line assignments now act from common to common by the comparisons with incoming extra and outgoing arrows. The quadratic constant equations and constant slides have value zero by applying them to the A columns. On the common summands, kill the remaining slides by varying the common blocks, successively along the line.

Thus the only remaining values are on the internal scalar equations of length L. The normalized slide comparison implies equality of the values at different placements of each equation. With u=1 one can use any proof from scalar equations of cost at most D, charging the equations their padded lengths, exactly by the [padding argument](2026-12-12-142050-a-wide-self-embedding-preserving-second-extensions-through-all-iterations.md#normalization-at-the-inverted-maps). Every bounded computation on constants from the quadratic constant equations therefore has value zero.

We check all additional [Z_v,c] values. With Z=Z_v fixed, these values obey the product rule in each uniform constant equation. Indeed commute Z through that equation, whose own value is zero. The cost of this check uses only one further letter besides an individual quadratic law and charges L for a commutation. For the position units, P_* and u the values vanish by the shorter laws. They then vanish on single-position controls, unused tags and products and sums given by their individual definitions once the factors have zero commutation values. If M is a diagonal mask, its value on the commutator commutes with the individual diagonal units, by the mask commutations. It is therefore diagonal in the H indices. The product rule at M²=M forces each such block to vanish since the diagonal entries of M are the same scalar 0 or 1 on both modules. For the weights proceed by induction from b₀. Once the bⱼ commutation has zero value, the Wⱼ value kills the first coordinate and satisfies V J=bⱼ J V. Hence it kills every coordinate by iteration. The extraction equations then force the b_{j+1} commutation to have zero value on every coordinate. This proves the assertion for all the constants, including the dependency matrices. The induction used the **values** already proved zero, never substituting an unbounded string into a line identity.

Continue as in the line calculation. Kill the intertwining values for all scalar letters representing d,a°,bₐ and the Gₐ on their inactive positions. The commutator assignments give derivations of a tensor product of matrix algebras by applying a commutator to its defining laws, hence are inner. For a scalar letter the remaining commutator with P_* has value zero by the first-coordinate support and idempotence of P_*. The Z are already fixed constants here. Remove the support values for the scalar letters, Bₐ and Gₐ: for Y−P Y Q the value has zero P,Q block by multiplying by these idempotents, so is removed by its own variation. For letters with intertwinings, the value already respects them by commuting through the equation. Remove G_J definition values by induction over splits, comparing two splits by expanding into three subintervals, and using the intertwining of the factors to account for the inactive positions.

These operations use only common-block variations, repeated at each placement once the slides are zero. They preserve all the already normalized outside equations. Their proofs use the same constant word bounds as in the line calculation.

## Reading back the assignments

Use the normalized values on Q_I G_I=0 as old line values. The proof that these have exactly the required support and satisfy all internal dependencies is the [block computation](2026-12-12-142050-a-wide-self-embedding-preserving-second-extensions-through-all-iterations.md#the-induced-old-assignment): use R_I for the row support and the inactive position commutators and the Z for the other supports. In a larger interval J move Q_I past its disjoint later part using the bounded expression in position units and split G_J just at the ends of I. The value on Q_I G_J is the value on Q_I G_I with earlier and later actions. Equation ∑ N_{t,J,I} Q_I=0 multiplied by G_J gives every row dependency. Taking first tags on the input and the first auxiliary coordinates reads the corresponding relation with path contexts. This works equally for the new scalar tests since only the support and coefficient assertions about Q_I are used.

The other test values encode one assigned map for each old equation outside the line.

* For a test only on letters representing outside units, a° and bₐ, its value commutes with all position units, by the zero intertwining values and the product rule. It is supported at the old endpoints by the Z. Thus it is the identity on H tensored with one old value.
* If the equation instead contains the B row, it gives a row of values just as for the arrows A, including (2). For example on the left of (2), the output is at the first tag of step a by the extractor, and it is at the first coordinate in every other position by moving the corresponding E₁₁ through the inactive positions to P_*. On the right it is in that same output directly. Multiplying the test by any one of those projections thus fixes its value. The old endpoints follow from the Z support and commutations. In particular on the right of (2) this uses the zero value on [Z_p,c] even when c represents a dependency matrix.
* When a gₐ(y) is used with scalar letters and no B, its test value is a Pₐ block times the old value. Indeed it has first input and output tag at a, and commutes on all inactive positions. These follow from the G and extractor laws.

We check the outside dependencies for these values. In the comparisons using only outside letters, a° and bₐ, repeat the very same two reductions using their scalar letters. If B occurs as well, read the resulting equality in each column. For the comparisons in (1a) the incoming d are scalar on H, and the output is first-coordinate by the extractor argument. For bₐ cₐ A the same calculation uses (2) and the scalar equation for bₐ B, or the version with d for Z. The tests with extra input and output and a single y follow immediately by the product rule and the Pₐ form just described.

For a line equation f on a length-2 or length-L interval I, substitute gₐ(y) for each old arrow on step a in I. Just as for the two-step comparison in the line calculation, the resulting polynomial agrees up to zero-valued consequences with the corresponding extracted row of Q_I G_I. Indeed use the splits and inactive intertwinings and replace Q_I by its bounded expression. The value is the old f value with first-tag projectors on I. Multiplying by the scalar letter for a° on the right or b_z on the left now gives the comparison with killing at the first or last letter, by reading on those first tags. For a quadratic constant equation multiply instead by the B at its initial vertex without an outside d if the constants are uniform. Replace each of the two g's successively by (2), leaving a B at the final vertex times the constant equation. For an equation involving Z append the scalar d on label i, and use the version of (2) for Z replacing it on that column by δᵢᵥ. Commuting d through the other uniform constants here is allowed. The only such constants used with Z are u, the individual position units and P_*, whose commutations with d have been normalized. The result has the constant equation specialized at i. The latter has value zero as explained when defining the quadratic equations, also for constant slides. Reading the columns therefore gives exactly the last required old comparison. All uses of multiple positions at once in these tests are on at most L slots. Intertwining, projector and extraction arguments elsewhere check a single position at a time.

Thus the old values belong to the indicated assignment space. All the lengths required in this argument are bounded independently of D,m by the bounds in the line calculation, since the only new comparisons involve a bounded number of additional letters, boundedly many slots at once, and the same uniform replacements for Q and R. This justifies taking D first.

If these values are variations, realize the old variations on the line by changing the common blocks of the scalar letters representing the old arrows, the B rows and Gₐ columns, changing the G_J by the product rule. This respects all normalized zeros and gives exactly those values on the remaining tests. Thus the kernel of the map from normalized representatives to D₂(M,N) consists of variations. Every class has such a representative, proving (3).

## Values on simples

We justify that the partial dependencies suffice on simple pairs. In this case all outside path contexts of positive length act by zero. For the path algebra with arrow ideal J and relation ideal I (possibly with linear terms), full consistency means annihilating the relations among the displayed generators in I/(JI+IJ). Variations at simples just differentiate linear terms. We show that modulo variations every partial assignment is fully consistent.

For endpoints both on the line there is nothing to add. Consider the mixed pairs.

* From p to line vertex a, the equations in item 3 killing the extra input have independent terms yₐ (a−1)°. In (1) normalize the u values to zero by varying A_{a,h} for a≥1. At a≥2 the comparison on A with the slide c u=u c then kills every other value of (1): the last replacements are the equation for c on the new columns and the one for u on the columns transformed by ρ(c). At a=1, the remaining terms c₁ A_{0,h} for c≠u are independent.
* From earlier outside vertices into the line, only the immediate predecessor of p can give values on a° d and (1a), by the comparisons with an extra unit on the right. Indeed every unit from farther away factors through the immediate predecessor. For that predecessor the indicated a° d terms are independent. The slide with Z_v on the columns followed by d kills the (1a) values for a≥2 as above, since occurrences of (1) with a final d have nonempty context. At a=1 the terms (Z_v)₁ A_{0,h} d are independent.
* From the line to the outside vertices the terms bₐ yₐ and d bₐ are independent (there is only one vertex beyond q).

In each independence assertion the stated word occurs in just the displayed relation and does not occur in JI+IJ: no proper subword is a term of a listed relation. In particular A_{0,h} is not the linear term of any relation, and there is no uniform equation (1) for Z_v.

For the two outside endpoints p,q, remove the values on bₐ a°=jₐ by varying the distinct jₐ. For a≥1 the values on bₐ A_{a,h} vanish by comparing bₐ uₐ A_{a−1,h}. At a=0 the indicated terms are independent by the same word test.

For other pairs of outside endpoints the only remaining equations are the outside multiplication rules. By the triple comparisons, modulo variations they give ordinary degree-two maps between the outside simples over the matrix category. These vanish unless the outside distance is two. Indeed on the reduced bar complex with both simple endpoints fixed, the inner positions between those endpoints contribute the tensor factors (Vᵢ* ⊗ₖ Vᵢ → S) from the matrix calculation. The outer actions vanish. Each factor has only its kernel as homology, giving just the full distance. A variation used here on a direct outside arrow does not affect any other comparison for this pair of simples.

At distance two the terms on adjacent outside arrows are independent by the word test except possibly products involving a jₐ. If such a product is zero, its value vanishes by the comparisons on bₐ a° with a forbidden unit on the corresponding side. If nonzero, this product is the unique factorization of the resulting matrix unit through the intermediate vertex: its multiplicity at label a is one, both at p and at q because a is a line label. Thus that value may be removed by varying the direct arrow. The remaining values are on independent terms. This proves the assertion for all pairs, giving D₂=Ext² there.

## Iteration

For arbitrary M,N and every t≥1,

    dim Ext²(FᵗM,FᵗN) ≤ dim D₂(FᵗM,FᵗN) ≤ dim D₂(M,N).

The maps on second extensions are injective since F is exact fully faithful and induces isomorphisms on first extensions. Indeed a vanishing splice is witnessed by a lift of a first extension through the other short exact sequence, and such a lift in the image comparison gives a lift on the original objects. For simple pairs the inequalities are therefore equalities. The spectral radius is unbounded by the positive line diagonal entries as m grows. The construction does not establish full faithfulness in a triangulated category. The ordinary algebra R is directed and has finite global dimension.
