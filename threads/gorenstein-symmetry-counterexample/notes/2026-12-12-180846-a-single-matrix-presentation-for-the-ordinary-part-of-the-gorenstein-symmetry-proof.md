# A single matrix presentation for the ordinary part of the Gorenstein symmetry proof

Date: 2026-12-12T18:08:46+09:00
Agent: Codex
Status: proved/agent. Independent audit deferred. Owner check pending.

This note constructs, over **any field**, the input to the [free quiver argument](2026-12-12-175053-a-free-quiver-argument-replaces-all-simple-endpoint-checks.md) and the [one-coordinate path criterion](2026-12-12-175722-one-coordinate-paths-suffice-for-the-two-extra-degrees.md). It also gives the compact tests for the resulting embedding. It replaces the different outside vertex rules and the earlier line presentations. All the ordinary arrows, relations and identities needed in this proof are specified here. No assertion about an ordinary third extension group is required.

Use finite-dimensional left modules, covariant arrow actions, and composition order for products. Write C for a free path algebra of a finite acyclic quiver. We will describe two lists of relations, called structural equations and tests. Write A′ for the quotient by the first list and A for the quotient by both. The construction sends a C-module X to an A′-module F′X. It satisfies the tests precisely for X an A-module. On these modules write F for the resulting self-embedding.

We also need a statement about assignments to relations. At X,Y an assignment gives each displayed relation f:i→j a map Xᵢ→Yⱼ. Give a formal multiple u f v the value obtained by acting on that map on the left by Y(u) and on the right by X(v). An identity is an expression ∑ u f v equal to zero in the **free** path algebra. We can require its assigned value to be zero. Varying the arrows gives assignments by the product rule, as in the off-diagonal blocks of extensions. These respect every identity at representations of the relations. Our main task is to give a list of identities such that, modulo variations, all assignments at FX,FY respecting the list are the specified substitution of old assignments at X,Y respecting the same list.

## A category of matrices

Use four outside vertices and a line, ordered

    p, o,       0,1,…,D,       q, t.

Use all vertices also as labels. Write S for the product of one copy of k per label, and 𝟙 for the row of ones. At vertex v put a right S-space V_v with dimension row

    p                 𝟙
    o,q,t             𝟙 + e_v
    line vertex v     n𝟙 + e_v

where e_v is the unit row. Write H for the common n-dimensional coordinate space on the line, with a fixed basis. The summand e_v gives one extra coordinate. Thus if X=⊕ Xᵢ is the sum of the old vertex spaces, F′X at v is V_v ⊗_S X. In particular at a line vertex a it is (H⊗X) ⊕ Xₐ. The matrix of these rows is positive unimodular by subtraction of multiples of the first row.

For the moment order the vertices in five levels

    {p} < {o} < {all line vertices} < {q} < {t}.

From an earlier level to a later one take one arrow per individual label-preserving matrix unit. Impose the multiplication of any composable pair, with zero products allowed. These are structural equations. In F′ use the actual units. Denote the category given just by these arrows and equations by K. We call a unit between outside vertices d. A family of units from an outside coordinate to the H block at a line vertex a of the same label is written A_{a,h} with h a basis vector, extended linearly. Write C_{a,h} for a family in the reverse role from H to a later outside coordinate. Write a° for an incoming unit to an extra coordinate and bₐ for an outgoing unit from it. Each notation allows **every** choice of the indicated outside coordinate and vertex. Keep that choice fixed in each formula unless a product of units changes it. These names describe all arrows of K.

We record the two facts used about K. Its matrix diagrams V⊗_S X have precisely the maps induced by S-linear maps of the X and no extensions in degrees 1 and 2 between them. To see this, let U_v=V_v*⊗ₖV_v with contraction U_v→S on matching labels. In the augmented two-sided bar calculation between the matrix diagrams, each increasing chain gives a tensor product over S of its U_v, with faces deleting a factor by contraction. Indeed K(v,w)=V_w⊗_S V_v* for increasing levels, and both the actions at the ends and the composition inside are matrix multiplications. Therefore the augmented complex over S before pairing with the label spaces is, up to the bar shift, the tensor of the five complexes

    ⊕_{v in level} U_v  →  S.

The left terms have degree one in homological notation. Choosing a subset of levels and a vertex at each gives exactly the chain summands, with a chain of h vertices in bar degree h−1. Each contraction is onto, so the only possible reduced homology is in bar degree four. Dualizing with the label spaces gives the assertions. In particular an assignment on the products of units consistent on triples can be killed by varying the units. The triple and variation formulas are the normalized relative bar cocycle and coboundary formulas in degree two.

## The other arrows and the equations involving K

There are s=8 positions per tag. A tag is an element of {1,…,m}ˢ. Let W=(kᵐ)^{⊗s}, with its first tag denoted by 0. Take

    H = ⨂_{a=1}^D (Wₐ ⊗ W′ₐ),              Wₐ=W′ₐ=W.

The Wₐ are called active slots, the W′ₐ auxiliary slots. A position is a single factor kᵐ. We choose a sufficiently large D first, and then m sufficiently large depending on D. In particular n=dim H.

On every step a from a−1 to a take an arrow yₐ for every tag y. There are no further arrows. Some tags, called constants, have prescribed matrices on H, either uniform on the old labels or named Z_v acting on label i by δ_{vi}. Write ρᵢ(κ) for the matrix of a constant κ on label i. The tag u at 0 has matrix 1. The other tags will be described below. All step arrows in F′ are supported from common summand to common summand. Besides the multiplication laws in K, impose the structural equations

    yₐ (a−1)° = 0,          bₐ yₐ = 0,
    κₐ A_{a−1,h} = A_{a,ρᵢ(κ)h}.                                    (1)

Here i is just the label of the incoming unit. These equations apply at every possible choice of outside coordinate. In particular there are no exceptional incoming or outgoing rules.

## Equations on the line

Except for slides, we describe the lists as polynomial laws with u=1. Use slides y u = u y at length two. Homogenize every other law to its declared length, short 2 or long l=4s, by padding with u on the right. Put each equation on **every** possible interval of its length. Its letters are always arrows of successive steps. In F′ all copies of the same letter act on H⊗X by a common operator.

### Structural equations

Use the following short constant laws. Unless explicitly a Z_v, each constant is uniform.

* Include the single-position matrix units E_{ij} at every position with their multiplication and diagonal sums, commuting across positions. Use Pₐ for the first-tag projector of Wₐ and P_* for the first basis projector of H, defined by products of the corresponding first diagonal units. Use fresh names and binary laws for long products. Include P_*²=P_* and E_{11}P_*=P_*=P_*E_{11} on every position.
* The Z_v are orthogonal idempotents of sum 1 commuting with the position units and P_*. Also impose their commutations with all uniform constants, using the long list for the additional ones. Give each unused tag the constant value zero and short equation y u=0.

The following laws are long. All letters in this list except the constants are variable operators on H⊗X.

* For each d,a°,bₐ use a letter Y with Y=Z_w Y Z_v for the old endpoints v→w. Require it to commute with every uniform constant. These letters act by 1_H times the old arrows, and are denoted by those arrows when used in formulas.
* For each incoming family A_{a,h} from v use a row Bₐ=P_* Zₐ Bₐ Z_v. For each outgoing family C_{a,h} to w use a column Cₐ=Z_w Cₐ Zₐ P_*. Their entries at h are the corresponding old arrows.
* Use a letter Gₐ for each step, with Gₐ=Zₐ Gₐ Z_{a−1} Pₐ, commuting with the units off Wₐ. Its column at tag 0 in that slot has the old step arrows as entries, one per tag, and it acts by the identity on the other slots. For a nonsingleton interval J use a letter G_J. Impose G_J=G_{J₂}G_{J₁} at every split with J₁ earlier, and commutation with the units outside its active slots. For singleton J use Gₐ itself.
* Permit finitely many defined letters, one law Y=Φ per letter in order. The right side is an expression in earlier operators. Products may use intermediate names. We will also use the transpose on H alone, leaving old paths unchanged. Transpose one position at a time by ∑ E_{ij} X E_{ij}. A reference to the **tag** of Y merely selects entries of Gₐ and is allowed even when defining Y.

Let T_{a y} be the product of the s position units taking tag y to 0 on Wₐ and killing the other tags. The expression

    gₐ(y) = T_{a y} Gₐ

then acts by Pₐ times the old arrow yₐ. This includes y=u.

### Tests of the old equations

All tests are long. They are the only equations dropped in passing from A to A′.

* Test each product of two units by the same multiplication using the scalar letters for d,a°,bₐ and the rows and columns for the two H families. For example a product C_{a,h} A_{a,f} in the same label is tested by Cₐ Bₐ=d, where d is the resulting outside unit acting as a scalar on H. This is the full matrix of equations with right hand side δ_{hf}d. Unequal labels give Cₐ Bₐ=0. The mixed products bₐ Bₐ and Cₐ a° are zero. Products through an outside vertex use usual row or column multiplication by a scalar letter, or just scalar multiplication of the old arrows in composition order.
* Test (1) by

      Gₐ (a−1)° = 0,        bₐ Gₐ = 0,
      gₐ(κ) B_{a−1} = Bₐ κ.                                         (2)

  On the right use the actual uniform letter κ, or the scalar δ_{vi} for κ=Z_v. There is only one equation for a whole column of step tags or a whole row of incoming arrows.
* For every interval I of length 2 or l, use a constant Q_I and impose Q_I G_I=0. The rows of Q_I on the active slots of I are the coefficients of the old line equations of that length, **including the tests**. Each equation has its own output tuple of tags, with zeros on unused rows. Inputs correspond to words in chronological order. On the auxiliary slots of I use first-vector projection and on all other slots identity. Thus multiplication by the column of all old paths tests exactly those equations.

We next give the remaining constant laws and justify the order of choices. No entry of Q_I occurs as a numerical coefficient in the test Q_I G_I.

## How to set all constants

Here we use [two lengths](2026-12-12-174028-two-lengths-of-equations-store-the-coefficient-matrices-directly.md) and [one minor per interval](2026-12-12-180256-recording-row-dependencies-by-the-inverse-of-one-minor.md). The following four steps specify the lists without a circular choice.

**1. Reserve the following short laws and names.** Write each Q_I as a sum of two zero-one matrices minus two more on the active slots, with the indicated behavior on the other slots. For each of the four matrices M take a constant Z diagonal on the paired slots of I, with entry M_{yx} at (x,y), x active, y auxiliary. Include Z²=Z and commutations with diagonal units on those slots and all units outside the pairs. This is a diagonal mask. Obtain the operator for M by

    (x,0) ↦ ∑_y (x,y) ↦ ∑_y M_{yx}(x,y) ↦ ∑_y M_{yx}(0,y) ↦ ∑_y M_{yx}(y,0),

killing the other auxiliary inputs at the first step. These are products of sums of single-position units, the mask, sums of units again and exchanges of corresponding positions by ∑ E_{ij} E′_{ji}. Use binary product definitions. Include the identities that first auxiliary projection on I fixes Q_I on both sides. For G_J with J disjoint from I include commutation with the masks on I, in the long list. The product definitions off J then give commutation with Q_I.

Let Π project all auxiliary slots to their first vector. For each interval J stack the blocks Π Q_I Π for I⊆J of the two lengths into Q:H→⊕_I H. Allow equality. Use diagonal projections R on H and P on ⊕_I H and a row of blocks M:⊕_I H→H. Include short laws blockwise

    C₀=P Q R,           M=R M P,         M C₀=R,         C₀ M=P,         Q M Q=Q.                 (3)

Use the diagonal blocks of P and R as diagonal masks on all slots. Use fresh names for intermediate products. Include commutations of every G_J with Π and the successive auxiliary projections defining it in the long list. All of (3) is structural.

**2. Set the short coefficients.** Write all the short laws including slides. Use small signed integer coefficients, before mapping to k. After collecting words all coefficients have absolute value at most two. Indeed use fresh left-hand names for binary definitions and use actual sums of distinct words for position operators, matrix laws and the sums in a block product (different block indices have distinct names). Other equations compare two words or one word and zero. Choose the four zero-one matrices for each short I accordingly.

**3. Complete the long list.** For a short I impose for each of its four masks one additional long law

    Z = ∑_{x,y} M_{yx} E_{xx} E′_{yy},                               (4)

where the units on the right use 4s individual positions in total. Its summands are distinct words. This finishes the long list. No such law is used for a mask of a long I. With the same conventions on sums as for the short laws, the long entries still have absolute value at most two. In particular the transposes have distinct summands and the other definitions of variable operators can be written by binary sums and products. Set the four matrices for every long I.

**4. Set the outside prescriptions.** For (3) choose coordinate projections selecting an invertible minor of Q of size rank Q. Take the empty minor at rank zero. Use for M the inverse extended by zero. Then Q M Q=Q since Q(im R)=im Q and M Q R=R. This is done over k. At last insert all the actual numerical matrices in (1). The tests (2) use only the names, so both internal lists stay fixed.

The count is straightforward. For fixed D the scalar names, including the extra definitions below, are bounded in number independently of m. Every mask or block uses a fixed list of names. The individual units use O_D(m²) tags, so they and all remaining names fit in mˢ tags. Require m large enough for these choices and give any unused tags the stated zero laws. There are O_D(mˢ) rows in each list. The unit laws use at most four free position indices, slides and uniform constant laws at most one tag at a time. The H indices on individual units of K appear only outside the line. Their tests on the line use whole rows and columns. Even the short row space has size m^{2s}. Distinct choices of names and rows can be made before setting any of the numerical data.

### The extra definitions for the paths

Take c=1. Reserve the positions of the [one-coordinate criterion](2026-12-12-175722-one-coordinate-paths-suffice-for-the-two-extra-degrees.md#path-hypotheses) in the common H coordinates there, using one other H coordinate for the exchange with the extra. All required scalar units from p and to t are already arrows of K, including the individual paths entering g_y and E of that criterion.

For input label i, take the family A_{0,h} directly from p at label i. A defined operator Y gives paths

    Y₁ A_{0,h}: p→c.

Their images in F′ are the h columns of Y on input i. The row of these very paths as **old** paths, with output at the first coordinate, is given by

    g₁(Y) B₀,

using that same input family. This works even in the definition of Y, since only its tag selects a row of G₁.

There is a row with first-coordinate output for each family of old arrows. For an outside unit, a° or bₐ use the scalar letter times P_*. For incoming families use Bₐ and for outgoing families transpose Cₐ. For all step arrows at a together transpose Gₐ P_*. These rows are indexed by H, using a subset of the columns and zeros elsewhere as needed. By products of single-position units with intermediate names we can move the output from the first coordinate to any one fixed coordinate.

For the paths q_α of the criterion choose a Y for each family, moving its row to x. For each required individual path f in a family, the path l whose image gives f at one position y and l itself at b_L is now obtained by another defined operator on input p. Give this operator the family row at y and its own old path row at b_L, using the preceding formula. The family row for the q_α uses that formula with their own defining tag. All the g and E terms are sums of the individual incoming units from p. The prescribed pair of entries involving the old identity 1ₚ and −E is made by the same construction in a fixed column, using P_* Z_p for the identity and moving entries by matrix units. Repeat with b_R and the positions prescribed for r. These are all the path requirements, by linearity. The number of definitions depends only on D because an entire H family uses one row. In particular it is independent of the number of copies in the later elimination.

## The embedding on the free quiver

A representation of A′ belongs to the image of F′ exactly when its restriction to K is a matrix diagram. Indeed use that isomorphism as coordinates. Equations (1) force the common support of every step arrow, and fix all constants by their actions on incoming columns. The slides identify the operators at different placements. Commuting with the single-position units forces a scalar letter to be identity on H times one old map, and forces Gₐ to be identity on all slots except Wₐ. Their supports, the row and column equations and the definitions now give precisely the arbitrary old arrow maps and no further choices. Morphisms of the K diagrams come from maps of label spaces, and intertwining the remaining operators is exactly intertwining the old arrows. This argument works on arbitrary vector spaces. The functor is exact on vertex spaces, and its image is closed under extensions by the K calculation. This gives full faithfulness and the isomorphisms on first extensions over the free quiver.

The tests are literally the arrays of all old defining relations. Each individual formal symbol has a coordinate in these arrays, including repeated equations. The vertex supports are supplied by Z_v. This gives the raw injectivity of the [free quiver criterion](2026-12-12-175053-a-free-quiver-argument-replaces-all-simple-endpoint-checks.md) and proves the description of F. For the substitution of degree −1 relation symbols take these same arrays on the tests, zero on every structural equation. This respects the differential even before imposing any old relations.

## The identities to impose

Take the following identities, all interpreted as differences of two expansions of the same polynomial in the free path algebra.

1. Take all triples of composable K units and all dependencies internal to the line.
2. In (1) compare composing one more K unit into an incoming column with acting on that column first. Do the reverse for an outgoing extra row. Include zero products.
3. In bₐ yₐ (a−1)° compare the two zero reductions. In bₐ κₐ A_{a−1,h} compare killing at the left with applying the constant equation and then the product in K.
4. For any line equation compare multiplying on an incoming extra column or by an outgoing extra row with killing at the first or last step. For any short equation on constants, including slides of constants, also compare acting on any incoming common column with applying (1) twice.

The comparisons in item 4 are valid since the short constant equations hold on each individual label. We will only need the indicated subset of identities outside the line.

## Normalizing the values

Take assignments at FX,FY satisfying these identities. We first kill all values on structural equations.

The triple identities let us kill the K values by variations of its units. For the equations on a step times incoming columns, item 2 now says that the values are the restrictions of a single variation on the corresponding input coordinates. In detail, compare any unit from o to a coordinate on label i after precomposition with the units p→o. The values on unused inputs vanish and the values on the selected inputs are the value from p at i. That value itself is supported only on i, by factoring the unit from p this way. These columns span. Thus we can kill the values on extra inputs for every y and on common inputs for every constant. The dual argument with q→t applies to the outgoing extra rows. The two prescriptions on an overlap agree by item 3. Hence every value on (1) can be killed.

The remaining line values have no extra block by item 4. Every short constant law has zero value, by testing also on all incoming common columns. For every other letter make the slide values zero by varying its successive copies on the common block. The equations on the variations are successive differences since u acts as identity there. The values of each other equation agree across placements by sliding u from one end to the other. We may now use u=1 and vary a letter the same way on all placements.

Here is the precise rule for using scalar polynomial identities. Charge a relation its padded length and add the lengths of its left and right contexts. Two expressions for the same polynomial by relation multiples give equal assigned values if all costs are at most D. Pad the terms to the same length with u. Slide the padding to one side, using slides of value zero. The resulting comparison is an internal dependency on the line. In particular previously killed laws may be used in these calculations with zero error.

We detail the remaining normalization on H⊗X. In a product involving an assignment value the operator on the left always acts on the target and that on the right on the source.

* For an intertwining of a scalar letter or Gₐ with the required position units, the assigned commutators extend to a derivation of the algebra generated by those units. Indeed commute the letter through each multiplication, sum and commutation law for the units. The product rule is exactly the vanishing of the derivative on these defining laws, which present the tensor product of the respective matrix algebras by reordering factors. Every derivation of this full matrix algebra into the indicated bimodule is inner. For full units e_{ij}, the element ∑ e_{i1} δ(e_{1i}) gives δ(x)=xM−Mx with M that sum. Vary the letter to kill these assigned commutators. Binary products of the first projectors then give the commutations with P_* for scalar letters. One may include the individual intermediate commutations in the long list, so this uses just one product rule at a time.
* Kill the support values for these letters and for Bₐ,Cₐ. For an equation y−P y R with P,R the indicated projections, its value V satisfies P V R=0 by applying the two projections. The variation V on y removes that value. It respects the already killed intertwinings, by commuting those units through the support equation.
* Kill the G_J split values by increasing length. Two splits agree in value by factoring into the three consecutive parts at their two cuts, using smaller splits. Kill the common value by varying G_J. Its intertwinings off the active slots then have zero values by the product rule on a split.
* Commutations with the remaining uniform constants have zero value. For a diagonal mask Z and a letter required to commute with it, commute the letter through the diagonal commutations of Z and Z²=Z. The commutator value V is diagonal on the mask coordinates and V=Z V+V Z. On each block Z acts by the same 0 or 1 on both sides, forcing V=0. This includes vertex letters and the G_J on disjoint slots. The binary operations defining the Q_I preserve the conclusion. For the remaining commutations involving M of (3), let V be the row of commutator values. The product rule gives V=R V P and V C₀=0, so V=V C₀ M=0. Commutations with intermediate products follow in their defining order.
* In (4) call the right side T. It is an idempotent commuting with the given diagonal units by the position-unit laws. Commuting through (4) and using Z²−T²=Z(Z−T)+(Z−T)T gives the same diagonal and idempotence test for its assigned value, because T and Z agree on the actual representations. Thus (4) has zero value. In particular **short** Q_I can now be replaced by their literal matrix units on the 4s positions, with zero error.
* Remove the values on the extra defined letters successively by varying the left-hand letter. No definition uses its own operator on the right, even when its index occurs there.

All changes were on the common blocks, with constant actions fixed after (1). This finishes the normalization.

## Reading the assignments

Only test values remain. We show they have the indicated array shapes, then check that the old assignments read from those arrays satisfy the four groups of identities.

For a product of units with scalar letters the value is scalar on H by the position intertwinings. In a row or column test it is a row or column by the first-coordinate equations. For Cₐ Bₐ the value is a full matrix. In the first two tests of (2) the input is the first tag of Wₐ and the value commutes with every unit off that slot. The third test is a row: the extractor ensures the first tag there and every other first diagonal projector passes through the extractor and Gₐ to the row B_{a−1}. On the other side the row is immediate. The old endpoints in all cases follow by the Z_v equations, using zero commutator values with uniform constants. These arguments use that a projection or a commutation law for a test follows by structural equations of zero value. They show that the tests supply exactly one assigned map per old relation in the corresponding arrays.

For a line test write Λ_I for the value on Q_I G_I. It has the first active input tags on I and the indicated old endpoints by the supports and splits. On the auxiliary slots of I it has first-vector support on both sides. Outside the paired slots it commutes with all position units. For J containing I write J₊ and J₋ for the later and earlier remainders. The value on Π Q_I Π G_J is

    Π G_{J₊} Λ_I G_{J₋} Π.                                          (5)

Indeed split G_J at the two ends of I and commute Q_I through the disjoint later block. Use 1 for empty parts. Stack these values as a column W. The law Q M Q=Q applied to G_J gives W=Q M W, hence every row dependency of Q annihilates W. This already kills all unused rows when J=I. Reading on first auxiliary vectors and first active input tags on J gives **all** old internal dependencies. A row of Q there is exactly a displayed equation on I in the context of the specified earlier and later step words, and (5) evaluates the two contexts on X and Y. Any dependency in the path space is one among such rows, with the same unused coordinates fixed. Thus Λ_I has precisely the shape of the substitution on the old line symbols, and the assignments read from it satisfy the line requirement of item 1.

For the K part of item 1, multiply the scalar, row, column and matrix tests in the two orders. The usual identity on a triple of units gives the assignment comparison entry by entry. More explicitly, at most one vertex of a chain is on the line. If it is an end, use a row or column there. If internal it gives C B, C a°, b B or b a°. The outside coefficient acts by a scalar letter on the corresponding side. Hence C B has two free matrix indices, C a° or b B one and b a° none. Reading these entries gives all triples, including the zero products.

Items 2 and 3 use the very same reductions on the scalar letters and on the rows. For clarity, in comparing with an extra outside unit d on the right of the last test of (2), commute d through κ with zero assigned error. Then B d is the row for the composite or zero by the product test. Thus the same calculation works for every incoming label. The comparisons with an incoming extra column use Gₐ a° and those with an outgoing extra row use bₐ Gₐ. Extracting a particular step tag is allowed by multiplication by T_{a y}, commuting the scalar letter bₐ past that extractor. In particular the comparison for bₐ κₐ A uses bₐ gₐ(κ) B_{a−1} and the two reductions give bₐ Bₐ κ and zero, using the specialization for Z_v.

For item 4 multiply Q_I G_I on the right by the incoming scalar letter for an extra, then compare with splitting off the first G and applying (2). Each row gives exactly the required comparison since Q_I acts as a left coefficient on the latter reduction. For the outgoing extra multiply on the left by the scalar letter b, commute it past Q_I, split off the last G and apply (2). These arguments use only the actual matrix of Q_I in a context.

For a short constant law acting on incoming common columns, use the literal replacement by (4). Extract its assigned row of Q_I G_I to the first tags. By the split and the inactive intertwinings the resulting equation is the sum of products of the two g's with the coefficients of the law, with the auxiliary first projections on I. Multiply by the row B at the initial vertex. The projections fix its output. Move the two g's across it successively by (2). This gives B at the last vertex times the short constant law on the indicated label, of value zero. Indeed the short laws involving Z_v specialize to identities or to the same laws on the uniform constants. Reading each column gives precisely the last comparison of item 4.

These scalar calculations have uniformly bounded cost. For clarity, take the individual commutations with intermediate projection products for scalar letters and G on disjoint positions in the long list whenever used. They normalize by a single product rule at each step. Thus an induction on a product or a split uses the previously established zero values, with no need to insert the proofs of those zeros. The derivation argument only checks the defining laws, each on at most two positions. The long Q_I and all uses of an extractor involve at most 2sl positions, a fixed number. Only the short Q_I have to be expanded fully, on 4s positions. The mask product formula on a bounded set of positions uses a bounded number of factors per summand and a sum never increases maximum word length. Matrix-unit reductions commute different positions and multiply at the same position. In (3) and (5) one uses only a fixed number of named operators per word and at most two interval splits, independently of the number of summands. All comparisons with an entire line law are either (5), the extra-end calculations or the two-step calculation. Accordingly one can fix D larger than the common bound and l+1 before choosing m. No numerical entry of an inverse affects this choice.

This proves the normalized pullback condition even for arbitrary X,Y. The [free quiver argument](2026-12-12-175053-a-free-quiver-argument-replaces-all-simple-endpoint-checks.md) now supplies the split comparison and the required submodule of identities. The [one-coordinate argument](2026-12-12-175722-one-coordinate-paths-suffice-for-the-two-extra-degrees.md) and [degree-three transfer](2026-12-12-162238-from-assignments-on-relations-to-a-two-term-comparison-in-degree-three.md#the-two-extra-terms) give the smooth connective dg algebra L and its fully faithful endofunctor. The positive rows show that every simple is missed, even on the unbounded derived category, since the action on cohomology is F.

## Compact tests for the new presentation

Use the [three-term tests](2026-12-12-164145-compact-generators-of-the-localization-kernel-for-the-expanding-matrix-action.md#three-term-tests), with the following details for this K. All the recognition tests there use only K arrows, using o for the intermediate outside vertex that splits the labels. For a line vertex use its individual incoming units from p and outgoing units to t. Their products are the required units or zero by definition.

In completing a test, use 15m′ copies at p and 10m′ copies at t, where m′ is arbitrarily large. Use 3m′ copies of **each** of o,q at both internal ends, in place of the earlier three vertices. Include any bounded additional copies at the tested line vertex as in that argument. Then on each label the end dimensions U,W are 15m′ and either 10m′ or 20m′. The internal dimensions C,D′ are between 6m′ and 9m′ up to a bounded term. Thus all six numbers for disjoint matches

    C, C+U−W, W−C,              D′−U+W, D′, U−D′

grow without bound. Every product through a middle vertex is a product of K units, so a zero matrix product is zero in A. This gives the same compact three-term tests. In fact the surjectivity and injectivity tests on the two families of units at each intermediate vertex identify all its coordinate spaces. The product law from p to t determines the incoming and outgoing units and, by pre- and postcomposition, every other K unit. Thus the recognition condition is exactly being a matrix diagram on K, as required for F. The [generation proof](2026-12-12-164145-compact-generators-of-the-localization-kernel-for-the-expanding-matrix-action.md#generation) applies.

The [three-layer window](2026-12-12-164306-a-three-layer-compactification-with-a-tilting-generator-of-its-kernel.md) and the [graph correction](2026-12-12-174120-correcting-the-graph-one-projective-at-a-time.md) therefore apply to this single presentation over every field.
