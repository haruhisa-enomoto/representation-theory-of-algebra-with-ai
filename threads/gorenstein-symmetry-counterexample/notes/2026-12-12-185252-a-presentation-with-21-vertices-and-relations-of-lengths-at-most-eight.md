# A presentation with 21 vertices and relations of lengths at most eight

Date: 2026-12-12T18:52:52+09:00
Agent: Codex
Status: proved/agent. Independent audit deferred. Owner check pending.

Here is a complete choice of the ordinary input for the [reduced diagonal](2026-12-12-182446-a-single-reduced-diagonal-proves-the-transfer.md), [one-coordinate paths](2026-12-12-175722-one-coordinate-paths-suffice-for-the-two-extra-degrees.md) and [two localizations](2026-12-12-182911-two-localizations-of-the-same-three-layers.md). It works over every field. The 21 vertices belong to the degree-zero quiver of L. There is no claim of this size for the final ordinary counterexample. Compared with the [five-level presentation](2026-12-12-180846-a-single-matrix-presentation-for-the-ordinary-part-of-the-gorenstein-symmetry-proof.md), two indices suffice for a tag. To compare a constant law on a column we need to read only a single row on four positions. All identities used on the line fit in **16 steps**.

Use left modules and composition order for products. Write C for the free path algebra, A′ for the quotient by the structural equations and A for the further quotient by the tests. We construct a matrix substitution F′ on C-modules taking values in A′-modules and restricting to F on A-modules. In describing F′, “old” refers to its input. In particular an old arrow is still arbitrary.

An assignment at X,Y gives each displayed relation f:i→j a linear map Xᵢ→Yⱼ. Assign to u f v the same map composed on the left with Y(u) and the right with X(v). An identity is a linear combination of these formal multiples equal to zero in the free path algebra. An assignment respects the identity if its assigned value is zero. Varying arrows by maps Xᵢ→Yⱼ gives an assignment by the product rule, respecting all identities at representations of the relations. Our main verification will be that assignments respecting a specified list at FX,FY come from assignments respecting that list at X,Y, modulo variations.

## Five levels

Use the vertices

    {p} < {o} < {0,1,…,16} < {q} < {t}.

Call 0,…,16 the line and the other vertices outside. Use all vertices also as labels. Let S be the product of the label fields. Put W=kᵐ⊗kᵐ, with m sufficiently large, and

    H = ⨂_{a=1}^16 (Wₐ ⊗ W′ₐ),             Wₐ=W′ₐ=W.

The slots Wₐ are active and W′ₐ auxiliary. A position means one factor kᵐ. A tag is a basis index of W, an ordered pair. The first tag (1,1) is denoted 0.

At vertex v take a right S-space V_v with z_v common coordinates on each label and a single extra coordinate at label v if v≠p. Use z_v=1 outside and z_v=dim H on the line. Put

    (F′X)_v = V_v ⊗_S X,                 X = ⊕ᵢ Xᵢ.

In particular the space at line vertex a is (H⊗X) ⊕ Xₐ. The multiplicity matrix T is positive unimodular. Subtracting z_v copies of the row at p from the row at each v≠p gives the unit row at v.

Take one arrow per individual label-preserving matrix unit from any level to any later level. The structural equations for these arrows are all products of two units, including zero products. Write K for the category so presented. Use the actual units in F′. Name the arrows as follows.

| Units | Notation |
| --- | --- |
| Between outside vertices | d |
| Into and out of the extra coordinate at a | a° and bₐ |
| Into and out of the h coordinate of H at a | A_{a,h} and C_{a,h} |

For each family fix the outside coordinate, including its vertex and label. Use every such choice. Extend A_{a,h} linearly in h.

The matrix diagrams V⊗_S X over K have exactly the morphisms induced by S-linear maps and no extensions in degrees one and two between them. Indeed set U_v=V_v*⊗ₖV_v with its labelwise contraction to S. The augmented relative bar calculation, before pairing with X,Y, is the tensor product over S of the five complexes

    ⊕_{v in level} U_v → S.

The left terms are in homological degree one. In fact K(v,w)=V_w⊗_S V_v* between increasing levels. A chain with h vertices gives the h factors U_v in order, in bar degree h−1, and the faces are contractions, including at the ends. The empty chain augments by S. Each contraction is onto, so reduced homology can occur only in bar degree four. Pairing with label spaces is exact. In particular assignments on the K products respecting associativity on triples can be killed by variations of these arrows, by the relative bar formulas in degree two.

## The steps and their operators

Add one arrow yₐ:a−1→a per tag y on every step. This finishes the quiver. Its arrows are directed in the displayed order with the line ordered numerically. The tag 0 names the letter u. Each letter will act in F′ by the same operator on H⊗X at every step, zero on all extra blocks. Some letters are constants with prescribed action ρᵢ(κ) on H at label i. These are uniform across i except for the label projections Z_v, acting by δ_{vi}. The constant u acts as the identity on H. Add the structural equations

    yₐ (a−1)° = 0,         bₐ yₐ = 0,
    κₐ A_{a−1,h} = A_{a,ρᵢ(κ)h}                                     (1)

for all y, all constants κ and all indicated units. Here i is the label of A.

All remaining equations are on the line. Slide u across each other letter by yu=uy. Write the remaining laws with u=1. Pad each term on the right with u to its declared length, short 2 or long 8. Put every equation on every interval of that length with letters on consecutive steps. Slides are short. Except for the tests below, these laws are structural.

### Constant laws

Use the following short laws.

* At a position name the units x_i=E_{i1}, f_i=E_{1i}, d_i=E_{ii}, with just one name for E_{11}. Use every product of two giving zero or a named unit, and ∑ d_i=1. Commute units at distinct positions. These laws present the full matrix algebra on the positions concerned, since the x_i f_j form a full set of matrix units with diagonal sum 1.
* Use Pₐ for first-tag projection on Wₐ, P_* for first-vector projection on H, Π for first-vector projection on all auxiliary slots, and Π_I for the corresponding projection on the auxiliary slots of I. Use I of length 2 or 8. Define each by products of first diagonal units with intermediate names and binary equations. Include idempotence, commutations and absorption for these projections and their intermediate products, including individual first diagonal units. Thus a smaller coordinate subspace gives the absorbing projector. Include commutation with position units off the defining positions.
* Make Z_v orthogonal idempotents of sum 1 commuting with **all** uniform constants. Give unused tags constant value zero and the law yu=0.

Further uniform constants and short laws are specified below. None of the short laws except slides use a variable letter.

### Variables

These laws are long.

* Use a scalar letter for each d,a°,bₐ. For old endpoints v→w impose Y=Z_w Y Z_v and commutation with every uniform constant. Use the same notation as for the arrow. Its operator is identity on H times the old map.
* For each incoming H family from v use a row Bₐ=P_* Zₐ Bₐ Z_v. For each outgoing H family to w use a column Cₐ=Z_w Cₐ Zₐ P_*. Their entries at h are the corresponding old arrows.
* Use Gₐ=Zₐ Gₐ Z_{a−1} Pₐ, commuting with position units off Wₐ. Its column at tag 0 on Wₐ contains all the old step arrows and it acts by the identity on other slots. Use G_J for every nonempty step interval, with Gₐ itself for a singleton. Impose G_J=G_{J₂}G_{J₁} for every split with J₁ earlier. For nonsingletons include the endpoint projections on the two sides, G_J Pₐ=G_J for a∈J, and commutation with position units off its active slots. For every G_J include commutation with the preceding projection products supported off its active slots.
* Use additional definitions Y=Φ, in order, for the paths below. Each right side uses earlier operators. The **tag** of Y can occur as an index even in this definition. Use intermediate names for products and sums as needed. Transposing one position of an operator X, leaving its old paths unchanged, uses the expression ∑ x_i f_j X x_i f_j. Transpose H by doing one position at a time.

Write T_{a y} for the product of the two f's taking tag y to 0 on Wₐ. Thus

    gₐ(y) = T_{a y} Gₐ

acts by Pₐ times the old arrow yₐ, also when y=u.

### Tests

All tests are long. Only the tests are dropped for A′.

1. Test each product in K by the same multiplication of scalar letters, rows and columns. For example Cₐ Bₐ=d in a matching label tests the full array with right side δ_{hf}d for C_{a,h} A_{a,f}. In different labels the product is zero. The mixed products Cₐ a° and bₐ Bₐ are zero. At an outside intermediate vertex use ordinary multiplication by a scalar letter.
2. Test (1) by

       Gₐ (a−1)° = 0,        bₐ Gₐ = 0,
       gₐ(κ) B_{a−1} = Bₐ κ.                                       (2)

   Use δ_{vi} in place of κ on the right for κ=Z_v. There is one test per column of step tags or row of incoming units.
3. For I of length 2 or 8 take a constant Q_I and test Q_I G_I=0. On the active slots of I the rows of Q_I are the coefficients of **all** old line equations of that length, including the tests. Inputs are words in chronological order. Use one distinct output tuple per equation and zero on unused rows. On auxiliary slots of I use first-vector projection and elsewhere identity.

In the third test the entries of Q_I do not occur as numerical coefficients. We next fix all remaining laws so these instructions are finite.

## Fixing the numerical matrices

**Reserve the names and short laws first.** Use a difference of two zero-one matrices for each Q_I on its active slots. For each such matrix N use a constant Z diagonal on the paired slots of I with entry N_{yx} at (x,y), x active and y auxiliary. For any such diagonal mask impose Z²=Z, commutation with all diagonal units there and with all units elsewhere.

On each paired position use the three operators

    R_j=∑ x′_i,         L_j=∑ f_i,         U_j=∑ x_i f′_i,

where a prime refers to the auxiliary position and j identifies the pair. Take products R,L,U respectively over the positions of I. Use binary definitions with intermediate names, and commute each such factor and product with the units on its unused positions. The operator for N is

    U L Z R.

Indeed this sends (x,0) to ∑_y (x,y), then weights by N_{yx}, then sends (x,y) to (0,y) and finally to (y,0). Other auxiliary inputs are killed. Include the short equations defining Q_I by the difference and the following short laws, valid independently of the entries.

* At each pair use f_i U_j=d₁ f′_i, L_j d_i=f_i, f′_i R_j=d′₁ and d₁ L=L.
* Impose Π_I Q_I=Q_I=Q_I Π_I, commutation of Q_I with Π and with units outside the paired slots.

For G_J with J disjoint from I include long commutations with all the factors in these definitions, including masks, intermediate names and Q_I.

For each J stack the blocks Q̃_I=Π Q_I Π for I⊆J into Q:H→⊕_I H. Use all subintervals of the two lengths, allowing equality. Skip empty stacks. Take diagonal masks R₀ on H and P on the direct sum, block by block, and a row M of blocks. Include short laws

    C₀=P Q R₀,       M=R₀ M P,       M C₀=R₀,       C₀ M=P,       Q M Q=Q.                  (3)

Use fresh names for the blocks and intermediate binary products, including the definition of Q̃_I. Blocks of P outside its diagonal are zero.

**Set the short tables.** All short coefficients can be written using 0,1,−1. Use distinct names on left sides of definitions and distinct words in sums. In block multiplication use different names for different blocks. Thus there is no coefficient growth. This sets both masks for each short interval.

**Set the long tables.** For the mask of either sign on a short I include one additional long law

    Z = ∑_{x,y} N_{yx} D_x D′_y,                                    (4)

with D_x and D′_y the products of the four diagonal units at x and at y. This finishes the list. The same coefficient convention works for long equations. The words in (4) and in a transpose are distinct, and we may use fresh copies of terms in a sum by separate definitions. The two masks for each long interval are now specified. No law (4) is needed for a long interval.

**Set the outside coefficients last.** In (3) let P and R₀ select the rows and columns of a minor of size rank Q with invertible matrix, allowing the empty minor. Use its inverse extended by zero for M. Then Q M Q=Q since Q(im R₀)=im Q and M Q R₀=R₀. Insert all actual matrices into (1). The tests (2) use only the names.

### Providing the paths

Use c=1 and choose the common coordinates of the [path hypotheses](2026-12-12-175722-one-coordinate-paths-suffice-for-the-two-extra-degrees.md#path-hypotheses) there, reserving another for the exchange with the extra coordinate. Every scalar unit required from p and to t is already in K. The following definitions are included before setting the tables.

For the family A_{0,h} directly from p on label i a defined letter Y gives paths

    Y₁ A_{0,h} : p→c.

Their images read precisely the h columns of Y on input i. The row of **these old paths**, with output at the first coordinate, is itself given by

    g₁(Y) B₀

using the same input family. This expression only uses the tag of Y.

Every family of old arrows can be arranged in a row with first-coordinate output and zeros in unused columns. Use a scalar letter times P_* for d,a°,bₐ, use Bₐ for incoming families, transpose Cₐ for outgoing families and transpose Gₐ P_* for all step arrows at a. Move a row output to any specified coordinate by a product of position units.

For the paths q_α use one Y per family with its row moved to position x of the path hypotheses. For the paths l take one Y on input p for each required family and each chosen position y. Give it the family row at y and its own old path row at b_L by the formula above. For families of q_α the same formula with the tag defining q_α gives the family row. All the scalar unit paths g and E in those hypotheses are sums of individual incoming units from p. The pair of prescribed entries involving 1ₚ and −E is obtained in a single column in exactly this way, using P_* Z_p for the identity and moving entries by position units. Repeat with the prescribed positions for r. These constructions suffice by linearity.

### Size and embedding

The number of row families, special coordinates and extra definitions is bounded independently of m. Each whole H family uses a single row, including for the prescribed paths. There are O(m) named position units and otherwise only boundedly many names before adding unused tags. Thus m² tags suffice for large m. Even with unused tags the number of equations in either list is O(m²). Position products and commutations use at most two free indices. Tests (2), slides and commutations with uniform letters use at most one tag at a time. The row slots already number m⁴ at length two. This proves one can assign all names and rows first.

A representation of A′ comes from F′ precisely when its restriction to K is a matrix diagram. In such coordinates (1) imposes common support and fixes every constant on all columns. Slides identify the placements. The position commutations force the scalar letters and Gₐ to act by the identity on the required factors. The supports, rows, columns and definitions now give exactly the arbitrary old arrows. A map of K diagrams is a map on the labels. Intertwining the operators is exactly intertwining the old arrows. This works in arbitrary dimensions. Exactness follows on vertex spaces and extension closure from the K calculation. Thus F′ is fully faithful and induces isomorphisms on first extensions.

The tests are arrays of the old relations, so they single out exactly the A-modules among the inputs. In particular F has image precisely the A-modules whose K diagrams are matrix diagrams. For substitution on relation symbols use zero on structural equations and the same arrays of old symbols on tests. This is compatible with the differential in the free path algebra and injective on raw assignments since every symbol has a separate coordinate, even for repeated equations.

## Identities

Use the following list, always comparing expressions for the same polynomial by multiples of displayed relations.

1. Use associativity on triples in K and **all** dependencies internal to the line.
2. In (1) compare acting on an incoming unit before or after precomposition with one more outside unit. Use the reverse comparison for outgoing extra rows. Include zero products.
3. Compare the two reductions of bₐ yₐ (a−1)° and of bₐ κₐ A_{a−1,h}. In the latter use (1) on the column and then the product in K.
4. Compare any line equation on an incoming extra column or with an outgoing extra row with killing at the first or last step. For each short law on constants, including their slides, also compare acting on an incoming common column with applying (1) twice.

The last comparisons exist because the short constant laws hold separately at every label.

## Removing structural values

Take assignments at FX,FY respecting the list. Kill the K product values by varying its units. Item 2 now says that the values for a step on incoming columns restrict a single variation of that step on the indicated inputs. Indeed precompose any unit from o by the units p→o. The values vanish on the unused inputs and their selected components agree with the values from p. A value from p itself vanishes off the specified label by factoring its unit this way. This covers every extra input, and every common input for a constant. The dual argument at q→t works for the outgoing extra rows. The two prescriptions agree on overlaps by item 3, so we can kill all (1).

Every line value now has zero extra blocks by item 4. Short constant laws have zero value by the incoming common columns. For each variable letter vary successive copies on their common blocks to kill the slide values. These are successive differences because u acts as identity there. The values on any remaining law agree across placements by sliding u from one end to the other.

We use the following rule with u=1. Two expansions of the same polynomial by relation multiples have the same value if each relation has cost at most 16, counting its padded length plus the number of letters in its two contexts. Indeed pad terms to the same length and slide u to one end. This gives an internal dependency with the same values. Thus a law of value zero may be used for rewriting with zero error. In particular long laws allow eight surrounding letters. We give details of the lengths below.

* For the commutations of a scalar letter or Gₐ with the indicated position units, the values extend to a derivation of the matrix algebra generated by those units. Commute the letter through each defining product, diagonal sum and commutation. This gives the product rule and zero on the defining relations. A derivation δ of a full matrix algebra into any bimodule is inner. With full units e_{ij}, use N=∑ e_{i1}δ(e_{1i}) to obtain δ(x)=xN−Nx. Vary the letter accordingly. Commutations with projection products then have zero value by one binary definition at a time.
* For each support y=P y R, the value V satisfies P V R=0 by applying the projections and their idempotences. Here P,R are products of at most two named projections. Vary y by V to remove the value, using the sign for y−P y R. This preserves the preceding commutations since V intertwines the same units, by commuting through the support equation. This step includes Bₐ,Cₐ.
* Kill split values in order of increasing interval length. Any two splits have equal values by factoring into the three consecutive parts at their two cuts and using shorter splits. Vary G_J by that common value. The endpoint, input and commutation laws for nonsingletons now have zero values by a split, moving an input projector past the disjoint part when needed.
* For commutation with a diagonal mask Z, commute the letter through Z²=Z and the diagonal commutations of Z. The commutator value V commutes with the diagonal units there and V=Z V+V Z. On each resulting block Z acts by the same scalar 0 or 1 on both sides, so V=0. This works for scalar letters and for G_J disjoint from the mask positions. Binary definitions propagate this conclusion to Q_I and its intermediate names. For scalar commutation with M in (3), the row V of values satisfies V=R₀ V P and V C₀=0 by the product rule. Hence V=V C₀ M=0. Treat intermediate products by their definitions. Commutations with unused zero constants follow from their zero laws.
* Write T for the sum on the right of (4). It commutes with all diagonal units and T²=T by reducing products of diagonal units. Commuting through (4) and using Z²−T²=Z(Z−T)+(Z−T)T gives the same diagonal and idempotence argument for the value on (4), as Z=T at both representations. In this check T² has length 16, reduced using only short products and commutations of two letters. A use of (4) next to T costs 8+8.
* Remove the values on the extra definitions successively by varying the left-hand letter. Selecting that letter's tag does not use its operator.

All other steps here compare a defining law against a single letter, a binary split or a pair of projections on each side. The longest support has four letters and no such comparison needs more than eight surrounding letters. In the derivation argument only the defining laws of the positions are checked as polynomial identities. The formula for N is then ordinary linear algebra on actual operators. Long products defining projections never have to be expanded at once.

## Reading the tests

The remaining values have the shapes of the arrays. Here and below a projection or intertwining valid on a polynomial by structural laws of zero value holds on the value assigned to that polynomial. This follows by comparing applying the projection or intertwining with the reduction.

For K products use the scalar, row and column supports. In particular Cₐ Bₐ is a full matrix. In the first two tests of (2) the value has first input tag on Wₐ and commutes with the other positions. In the third the value is a row. On the left the extractor gives first output tag on Wₐ and the other first diagonal units pass through it and Gₐ to B_{a−1}. On the right Bₐ is already a row. All endpoints follow from the Z_v supports and commutations. These calculations apply one position unit or one label projection to words of at most four letters.

For a line test let Λ_I be the value on Q_I G_I. It has the first active input tags on I and the indicated old endpoints. On the auxiliary slots of I it has first-vector support on both sides. Outside the paired slots it commutes with the position units.

In the stack for J write J₋,J₊ for the earlier and later remainders of J outside I. By splitting G_J at the two ends of I and commuting past disjoint operators the value on Q̃_I G_J is

    Π G_{J₊} Λ_I G_{J₋} Π,                                         (5)

with 1 for empty parts. Stack these values in a column V. By (3) on G_J we have V=Q M V. Indeed one expands the final Q G_J on either side by (5). The expression for (5) uses at most six letters, plus the two possible left factors from Q M. Hence every row dependency of Q kills V. At J=I this kills all unused output rows. We have recovered one old map per old relation.

Reading on first auxiliary vectors and first active inputs on J gives **all internal dependencies** of item 1 for these assignments. A row of Q gives precisely an equation on I multiplied by specified earlier and later words. Its row in (5) evaluates those two contexts on X and Y. Every dependency in the old path space occurs among such rows by fixing the unused positions.

The K triples of item 1 are the two reductions of products of three scalar, row or column operators. A chain has at most one line vertex. If internal, the adjacent pair is C B, C a°, b B or b a°, with respectively two, one, one or zero H indices. If at an end there is at most one free H index. Thus reading the entries gives all triples, including the zero products.

For items 2 and 3 use the same reductions on the operators in (2). For example an outside unit d on the right of the last test commutes through the uniform κ with zero error, and B d is the composite row or zero by the product test. The two zero reductions for extras use Gₐ (a−1)° and bₐ Gₐ. A particular tag is selected by T_{a y}, which commutes with the scalar letter bₐ. Thus bₐ gₐ(κ) B_{a−1} gives the two reductions through bₐ Bₐ κ and zero. The indicated specialization applies for Z_v.

For item 4 on extra coordinates compare Q_I G_I times the incoming scalar letter with splitting off the first G and applying (2). For an outgoing extra row commute b through Q_I, split off the last G and apply (2). In these calculations Q_I acts as a coefficient on the latter reduction. The words for the triple and extra comparisons have at most five letters before applying the indicated laws.

### The short rows

It remains to compare a short constant law on an incoming common column. For a short I write T_y for the product of the four f's selecting the output tuple y on I to the first tags. Multiply the test Q_I G_I on the left by T_y and on the right by B at the initial vertex. We can use with zero error

    T_y Q_I = ∑_x (Q_I)_{yx} T_x Π_I,                               (6)

where (Q_I)_{yx} refers to the active slots. Here is the complete length check.

For either sign write T_y U L Z R G_I B. Expand U as four factors and move the four selectors to their pairs, using f_i U_j=d₁ f′_i. Collect the four d₁ next to L, which absorbs them. This gives L T′_y Z R G_I B, with primed selectors on the auxiliary slots. The four selectors plus L,R,G_I,B leave exactly eight places for (4). Move the primed selectors through the diagonal units and multiply at each position. Only the row y survives. The words are now

    L D_x T′_y R G_I B.

Expand L into four factors and use L_j d_i=f_i. Expand R and use f′_i R_j=d′₁. This proves (6) in the required context. Apart from (4) the expansions have length at most 15 and all reductions at length 16 are products or commutations of two named units. No corresponding calculation is needed for a long row.

Move Π_I through G_I to B, where it acts as identity by the row support. Split G_I. By inactive commutations each T_x G_I gives the product of the two g's at the indicated tags. Move these across B successively by (2). The result is the row at the last vertex times the short constant law on the specified label. It has value zero since Z_v specializes to a scalar and every other law is unchanged. After (6) the word T_x Π_I G_I B has length seven. In removing Π_I expand the support of B, absorb Π_I against P_* and contract the support again, using at most six letters of context for a long law. The two applications of (2) then have at most three surrounding letters. Reading each column gives exactly the last comparisons of item 4.

All variations after the slides were uniform over the placements. We have proved the required pullback modulo variations. Thus this presentation supplies every ordinary hypothesis of the reduced diagonal, the path construction and the two localizations, over any field.
