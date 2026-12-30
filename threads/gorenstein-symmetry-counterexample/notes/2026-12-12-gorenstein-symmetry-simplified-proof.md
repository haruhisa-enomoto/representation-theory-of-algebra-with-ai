# A proposed refutation of Gorenstein symmetry over every field

12 December 2026 · Mathematical handoff for formalization · Codex

**Target.** For every field k there exists an ordinary associative unital finite-dimensional k-algebra R with

    id(_R R) < ∞,                  id(R_R) = ∞.

Here id means injective dimension of the indicated regular module. Equivalently, with D the k-linear dual, DR is perfect on the right and is not perfect on the left. Specializing to k=𝔽₂ already refutes the universal implication.

**Status.** This is a mathematical proof proposed by an agent, recorded as `proved/agent`. There has been no independent audit, owner verification or Lean verification. The proof constructs the algebra by finite choices and existence arguments. No multiplication table, numerical dimension or exact value of the finite injective dimension is claimed. The 17 vertices below belong to an intermediate algebra.

**Use of this file.** The mathematical question for formalization is the displayed existence statement, with both sides for the same R. The desired result is a checked proof or a precise identification of the first unresolved mathematical step. The owner sets the formalization scope separately. This file confers no authority to modify the research records, change their status or publish them.

## How the proof works

The object ultimately omitted by a functor is a single simple module. Every column of the multiplicity matrix is positive, so the image cannot have the dimension vector of a simple. The work is to preserve morphisms in every degree and then keep the omission visible when passing to an ordinary algebra.

1. **[A directed algebra A](#part-1-the-ordinary-algebra-and-its-self-embedding).** A system of matrix units fixes all changes of basis except the maps on 17 label spaces. Operators on one common tensor product then encode all the arrows and all the equations of A. This gives an exact self-embedding F. We need two extra properties, one concerning identities among equations, the other concerning entries of certain paths.
2. **[A comparison of diagonals](#part-2-comparison-after-reduction-to-degree-zero).** First add degree −1 symbols with the relations as differentials. A three-term calculation splits off the discrepancy in the comparison as a projective bimodule U. The identities in Part 1 show where to find U among the substituted cycles.
3. **[The two extra degrees](#part-3-removing-the-discrepancy-by-two-extra-degrees).** A block elimination using the paths of Part 1 removes the discrepancy. The resulting smooth connective dg algebra L with H⁰L=A has a fully faithful endofunctor f on the unbounded derived category, acting by F on cohomology.
4. **[A finite category](#part-4-a-compactification-on-three-layers).** Three layers of L form a finite smooth proper dg algebra B. Repetition of modules gives an embedding j. There is an adjunction G ⊣ F₀ on this category with F₀ j ≃ j f and with counit G F₀ j → j invertible. The actual counit matters.
5. **[An ordinary algebra](#part-5-from-one-omitted-object-to-an-ordinary-algebra).** In a gluing of two copies of per B an inverse Serre functor preserves a subcategory strictly. The repeated simple outside the image gives a witness. A universal extension lowers the negative amplitude one step at a time while keeping that witness. The endomorphism algebra at amplitude zero gives R.

Each part states the input it uses. Parts 2–3 can be read first with the conclusions of Part 1 as assumptions. Part 5 works with just the adjunction and orthogonality conditions at its start. For the provenance of the construction see the end of this file.

## Conventions and background

Use left modules unless otherwise indicated. Products of paths and maps are in composition order. A field is arbitrary throughout. A quiver representation is covariant. A matrix substitution replaces each vertex by a fixed sum of copies of old vertices, and each arrow by a matrix of old paths. Its functor applies these matrices to the old representation.

We assume the usual basic theory of dg modules, derived tensor and Hom, t-structures, mapping cones and triangulated categories. Use cohomological shifts, Hⁱ(X[n])=Hⁱ⁺ⁿ(X). D(T) denotes the unbounded derived category of a dg algebra T. We use D on a module for field duality. A connective dg algebra has no positive cohomology. A proper one has finite-dimensional total cohomology. A smooth one has perfect diagonal bimodule. Write per T for the perfect category, the thick closure of the free module. Thick means triangulated and closed under direct summands. These are the compact objects, for which mapping out commutes with arbitrary direct sums. Modules over a finite dg category and over its algebra of morphisms are identified.

All functors in the derived construction use dg enhancements. Tensor products of bimodules in Parts 4–5 are derived. Hom denotes the mapping complex when used in a fibre or duality formula. Orthogonality means vanishing in all shifts. A presilting object has no positive self-maps. It is silting if it generates the category as a thick subcategory, and tilting if in addition all its negative self-maps vanish. A Serre functor S satisfies Hom(X,Y) ≃ D Hom(Y,SX) and is an equivalence. A one-sided Serre functor requires the indicated representability only. Local notation, in particular the names of auxiliary matrices and projective sums, is reset in each part.

## Part 1. The ordinary algebra and its self-embedding

The two quotients introduced below separate the task of encoding old arrows from that of testing old equations. In particular no computation of higher extensions of ordinary modules is needed here.

Use left modules and composition order for products. Write C for the free path algebra, A′ for the quotient by the structural equations and A for the further quotient by the tests. We construct a matrix substitution F′ on C-modules taking values in A′-modules and restricting to F on A-modules. In describing F′, “old” refers to its input. In particular an old arrow is still arbitrary.

An assignment at X,Y gives each displayed relation f:i→j a linear map Xᵢ→Yⱼ. Assign to u f v the same map composed on the left with Y(u) and the right with X(v). An identity is a linear combination of these formal multiples equal to zero in the free path algebra. An assignment respects the identity if its assigned value is zero. Varying arrows by maps Xᵢ→Yⱼ gives an assignment by the product rule, respecting all identities at representations of the relations. Our main verification will be that assignments respecting a specified list at FX,FY come from assignments respecting that list at X,Y, modulo variations.

### Five levels

Use the vertices

    {p} < {o} < {0,1,…,12} < {q} < {t}.

Call 0,…,12 the line and the other vertices outside. Use all vertices also as labels. Let S be the product of the label fields. Put W=kᵐ⊗kᵐ, with m sufficiently large, and

    H = (⨂_{a=1}^12 Wₐ) ⊗ W′,                    Wₐ=W′=W.

The slots Wₐ are active. A position means one factor kᵐ. The auxiliary slot W′ serves all intervals. In particular dim H=m²⁶. A tag is a basis index of W, an ordered pair. The first tag (1,1) is denoted 0.

At vertex v take a right S-space V_v with z_v common coordinates on each label and a single extra coordinate at label v if v≠p. Use z_v=1 outside and z_v=dim H on the line. Put

    (F′X)_v = V_v ⊗_S X,                 X = ⊕ᵢ Xᵢ.

In particular the space at line vertex a is (H⊗X) ⊕ Xₐ. The multiplicity matrix T is positive unimodular. Subtracting z_v copies of the row at p from the row at each v≠p gives the unit row at v.

Take one arrow per individual label-preserving matrix unit from any level to any later level. The structural equations for these arrows are all products of two units, including zero products. Write K for the category so presented. Use the actual units in F′. Name the arrows as follows.

| Units | Notation |
| --- | --- |
| Between outside vertices | d |
| Into and out of the extra coordinate at a | a° and bₐ |
| Into and out of the h coordinate of H at a | A_{a,h} and C_{a,h} |

For each family fix the outside coordinate, including its vertex and label. Use every such choice, keeping it fixed within each formula unless a composition changes it. Extend A_{a,h} linearly in h.

The matrix diagrams V⊗_S X over K have exactly the morphisms induced by S-linear maps and no extensions in degrees one and two between them. Indeed set U_v=V_v⁎⊗ₖV_v with its labelwise contraction to S. The augmented relative bar calculation, before pairing with X,Y, is the tensor product over S of the five complexes

    ⊕_{v in level} U_v → S.

The left terms are in homological degree one. In fact K(v,w)=V_w⊗_S V_v⁎ between increasing levels. A chain with h vertices gives the h factors U_v in order, in bar degree h−1, and the faces are contractions, including at the ends. The empty chain augments by S. Each contraction is onto, so reduced homology can occur only in bar degree four. Pairing with label spaces is exact. In particular assignments on the K products respecting associativity on triples can be killed by variations of these arrows, by the relative bar formulas in degree two.

### The steps and their operators

Add one arrow yₐ:a−1→a per tag y on every step. This finishes the quiver. Its arrows are directed in the displayed order with the line ordered numerically. The tag 0 names the letter u. Each letter will act in F′ by the same operator on H⊗X at every step, zero on all extra blocks. Some letters are constants with prescribed action ρᵢ(κ) on H at label i. These are uniform across i except for the label projections Z_v, acting by δ_{vi}. The constant u acts as the identity on H. Add the structural equations

    yₐ (a−1)° = 0,         bₐ yₐ = 0,
    κₐ A_{a−1,h} = A_{a,ρᵢ(κ)h}                                     (1)

for all y, all constants κ and all indicated units. Here i is the label of A.

It is useful to distinguish a tag, which is a fixed pair of indices, from the operator attached to it, which may involve old arrows. In particular the old arrow tagged u is an ordinary arrow. It is the new operator attached to u that acts by the identity on the common space.

All remaining equations are on the line. Slide u across each other letter by yu=uy. Write the remaining laws with u=1. Pad each term on the right with u to its declared length, short 2 or long 6. Put every equation on every interval of that length with letters on consecutive steps. Slides are short. Except for the tests below, these laws are structural.

#### Constant laws

Use the following short laws.

* At a position name the units x_i=E_{i1}, f_i=E_{1i}, d_i=E_{ii}, with just one name for E_{11}. Use every product of two giving zero or a named unit, and ∑ d_i=1. Commute units at distinct positions. These laws present the full matrix algebra on the positions concerned, since the x_i f_j form a full set of matrix units with diagonal sum 1.
* Use Pₐ for first-tag projection on Wₐ, P★ for first-vector projection on H and Π for first-vector projection on W′. Define each by products of first diagonal units with intermediate names and binary equations. Include idempotence, commutations and absorption for these projections and their intermediate products, including individual first diagonal units. Thus a smaller coordinate subspace gives the absorbing projector. Include commutation with position units off the defining positions.
* Make Z_v orthogonal idempotents of sum 1 commuting with **all** uniform constants. Give unused tags constant value zero and the law yu=0.

Further uniform constants and short laws are specified below. None of the short laws except slides use a variable letter.

#### Variables

These laws are long.

* Use a scalar letter for each d,a°,bₐ. For old endpoints v→w impose Y=Z_w Y Z_v and commutation with every uniform constant. Use the same notation as for the arrow. Its operator is identity on H times the old map.
* For each incoming H family from v use a row Bₐ=P★ Zₐ Bₐ Z_v. For each outgoing H family to w use a column Cₐ=Z_w Cₐ Zₐ P★. Their entries at h are the corresponding old arrows.
* Use Gₐ=Zₐ Gₐ Z_{a−1} Pₐ, commuting with position units off Wₐ. Its column at tag 0 on Wₐ contains all the old step arrows and it acts by the identity on other slots. Use G_J for every nonempty step interval, with Gₐ itself for a singleton. Impose G_J=G_{J₂}G_{J₁} for every split with J₁ earlier. For nonsingletons include the endpoint projections on the two sides, G_J Pₐ=G_J for a∈J, and commutation with position units off its active slots. For every G_J include commutation with the preceding projection products supported off its active slots.
* Use additional definitions Y=Φ, in order, for the paths below. Each right side uses earlier operators. The **tag** of Y can occur as an index even in this definition. Use intermediate names for products and sums as needed. Transposing one position of an operator X, leaving its old paths unchanged, uses the expression ∑ x_i f_j X x_i f_j. Transpose H by doing one position at a time.

Write T_{a y} for the product of the two f's taking tag y to 0 on Wₐ. Thus

    gₐ(y) = T_{a y} Gₐ

acts by Pₐ times the old arrow yₐ, also when y=u.

#### Tests

All tests are long. Only the tests are dropped for A′.

1. Test each product in K by the same multiplication of scalar letters, rows and columns. For example Cₐ Bₐ=d in a matching label tests the full array with right side δ_{hf}d for C_{a,h} A_{a,f}. In different labels the product is zero. The mixed products Cₐ a° and bₐ Bₐ are zero. At an outside intermediate vertex use ordinary multiplication by a scalar letter.
2. Test (1) by

       Gₐ (a−1)° = 0,        bₐ Gₐ = 0,
       gₐ(κ) B_{a−1} = Bₐ κ.                                       (2)

   Use δ_{vi} in place of κ on the right for κ=Z_v. There is one test per column of step tags or row of incoming units.
3. For I of length 2 or 6 use a fixed number b of constants Q_{I,r}, 1≤r≤b, and test Q_{I,r} G_I=0. The rows of the b blocks together are the coefficients of **all** old line equations of that length, including the tests. The input on I is a word in chronological order. Assign a separate pair (r,y) to each equation, where y is a tag. The output in block r is tag y in the first slot of I with all other slots of I at tag 0. Use zero on every unused row. On W′ use Π and on slots outside I and W′ use identity.

We suppress r when discussing one block Q_I. Its entries do not occur as numerical coefficients in the test Q_I G_I. We next fix all remaining laws so these instructions are finite.

### Fixing the numerical matrices

**Reserve the names and short laws first.** Each block has an input index x on its 2|I| active positions and an output tag y. Use a difference of two zero-one arrays N. For each one use a constant Z diagonal on those active positions and W′ with entry N_{yx} at (x,y). For any such diagonal mask impose Z²=Z, commutation with all diagonal units there and with all units elsewhere.

Pair the first slot of I with W′, position by position. On active position j use L_j, and at the pairs also use R_j and U_j, given by

    R_j=∑ x′_i,         L_j=∑ f_i,         U_j=∑ x_i f′_i,

where a prime refers to the auxiliary position. Take the product L over all 2|I| active positions of I and the products R,U over the two pairs. Use binary definitions with intermediate names. In L adjoin one position at a time. Commute each named factor and product, including L, R, U, with the units on its unused positions. No individual summands in the three sums require further equations. The operator for N is

    U L Z R.

Indeed this sends (x,0) to ∑_y (x,y), then weights by N_{yx}, then sends (x,y) to (0,y) and finally to the designated output row for y with the auxiliary positions reset to 0. Other auxiliary inputs are killed. Include the short equations defining Q_I by the difference and the following short laws, valid independently of the entries.

* Use L_j d_i=f_i and d₁ L=L at each active position of I, and f_i U_j=d₁ f′_i and f′_i R_j=d′₁ at each pair.
* Impose Π Q_I=Q_I=Q_I Π and commutation of Q_I with active position units outside I.

For G_J with J disjoint from I include long commutations with all the factors in these definitions, including masks, intermediate names and Q_I.

For each J stack all blocks Q_{I,r} for I⊆J into Q:H→⊕_{I,r} H. Use all subintervals of the two lengths, allowing equality. Skip empty stacks. Take diagonal masks R₀ on H and P on the direct sum, block by block, and a row M of blocks. Include short laws

    C₀=P Q R₀,       M=R₀ M P,       M C₀=R₀,       C₀ M=P,       Q M Q=Q.                  (3)

Use fresh names for the additional blocks and intermediate binary products. Blocks of P outside its diagonal are zero.

**Set the short tables.** All short coefficients can be written using 0,1,−1. Use distinct names on left sides of definitions and distinct words in sums. In block multiplication use different names for different blocks. Thus there is no coefficient growth. This sets both masks of every block on a short interval.

**Set the long tables.** For each block on a short I and each of its two masks include one additional long law

    Z = ∑_{x,y} N_{yx} D_x D′_y,                                    (4)

with D_x and D′_y products of four and two diagonal units, respectively. This finishes the list. The same coefficient convention works for long equations. The words in (4) and in a transpose are distinct, and we may use fresh copies of terms in a sum by separate definitions. This specifies the two masks per block on every long interval. No law (4) is needed for a long interval.

**Set the outside coefficients last.** In (3) let P and R₀ select the rows and columns of a minor of size rank Q with invertible matrix, allowing the empty minor. Use its inverse extended by zero for M. Then Q M Q=Q since Q(im R₀)=im Q and M Q R₀=R₀. Insert all actual matrices into (1). The tests (2) use only the names.

### The paths needed in Part 3

In the following paragraph coordinate indices are names for **whole basis vectors** of the common spaces, distinct from the individual tensor factors called positions in the operator construction. The symbol D in the path argument denotes a set of 16 indices. For a path r, write F(r) for its matrix after substitution, retaining the old path entries. We use the following convention in describing those entries. A path f in an entry from label a to label b acts by the old map Xₐ→X_b and all unspecified entries are zero.

Recall that p is first, t last and the multiplicities are given by

    Tₚ=𝟙,             Tᵢ=zᵢ𝟙+eᵢ    (i≠p),            zᵢ≥1.

Here 𝟙 is the all-ones row. Require paths giving all individual scalar units on each label from p to every later vertex and from every earlier vertex to t. As usual paths include linear combinations. Use c=1 on the line, so z_c≥24 and p<c<t. Here z_t=1.

Fix an old label a. Over all physical vertices other than p there are n=∑_{i≠p}zᵢ common coordinates and one more if a≠p. Choose the latter, called extra, at c. Do this by exchanging the original extra coordinate at a with the common coordinate at one fixed index at c. At a=p use the original common coordinates. Thus the same index set I names the common coordinates at every label, but one index may refer to different physical vertices. For y∈I let g_{y,a} be a path giving the scalar unit from p just at that coordinate on label a. Put g_y=∑ₐ g_{y,a}, using tuples when the targets differ. Let E:p→c give just the scalar units on the new extra coordinates. In particular its image on label p is zero.

Set aside seven indices of I. Two are the original t index and the exchanged index, so all coordinates physically at t are included. The other five are at c on all labels and are denoted

    x, s_L, s_R, b_L, b_R.

Choose sixteen more such common indices at c, forming a set D. Let I′ be the remaining indices, assumed nonempty. Write f[y] for the old path f:p→i placed at the output coordinate y at old label i, with input just old p. Use this also on tuples by linearity.

Here are the only further path requirements.

1. For each arrow α of a generating set there is q_α:p→c with F(q_α) having just the entry α at x on its own input and output labels.
2. Given a scalar a and paths f_y in the linear span of the g_{z,i}, q_α and E, for y∈D, there are paths l,r:p→c with

       F(l) = l[b_L] + a (1ₚ[s_L] − E[b_R]) + ∑_{y∈D} f_y[y],
       F(r) = r[b_R] + a (1ₚ[s_R] − E[b_L]) + ∑_{y∈D} f_y[y].

   The two choices are independent. It suffices to supply the case a=1 with all f zero and the cases a=0 with a single path in a single position. The path itself occurs with coefficient one on the right, so linear combinations give all required choices.

These are the path requirements used in Part 3. We now realize them using the extra definitions.

#### Providing the paths

Choose the common coordinates required at c=1, reserving another for the exchange with the extra coordinate. Every scalar unit required from p and to t is already in K. The following definitions are included before setting the tables.

For the family A_{0,h} directly from p on label i a defined letter Y gives paths

    Y₁ A_{0,h} : p→c.

Their images read precisely the h columns of Y on input i. The row of **these old paths**, with output at the first coordinate, is itself given by

    g₁(Y) B₀

using the same input family. This expression only uses the tag of Y.

Every family of old arrows can be arranged in a row with first-coordinate output and zeros in unused columns. Use a scalar letter times P★ for d,a°,bₐ, use Bₐ for incoming families, transpose Cₐ for outgoing families and transpose Gₐ P★ for all step arrows at a. Move a row output to any specified coordinate by a product of position units.

For the paths q_α use one Y per family with its row moved to position x of the path hypotheses. For the paths l take one Y on input p for each required family and each chosen position y. Give it the family row at y and its own old path row at b_L by the formula above. For families of q_α the same formula with the tag defining q_α gives the family row. All the scalar unit paths g and E in those hypotheses are sums of individual incoming units from p. The pair of prescribed entries involving 1ₚ and −E is obtained in a single column in exactly this way, using P★ Z_p for the identity and moving entries by position units. Repeat with the prescribed positions for r. These constructions suffice by linearity.

#### Size and embedding

Choose b first, then m. For fixed b the number of position-unit names is linear in m and all other names before adding unused tags are bounded independently of m. The number of row families, special coordinates and extra definitions is bounded because each whole H family uses one row. Thus m² tags suffice.

In either list the number of equations is at most

    n m² + n_b (m+1)

for n independent of b. The laws indexed by a pair of position indices are position products and commutations. The laws indexed by a tag are slides, zero laws for unused tags, commutations of scalar letters or label projections with uniform constants and tests (2). The numbers of positions, scalar letters, label projections and incoming families are fixed before b. Each added block, mask or intermediate name contributes at most a fixed number of laws and commutations indexed by a **single** position index. Block products in (3) cost only a function of b. Large sums, including transposes and (4), are single equations. Hence b>n and then sufficiently large m give at most b m² rows. This proves the names and rows can all be assigned before the numerical choices.

A representation of A′ comes from F′ precisely when its restriction to K is a matrix diagram. In such coordinates (1) imposes common support and fixes every constant on all columns. Slides identify the placements. The position commutations force the scalar letters and Gₐ to act by the identity on the required factors. The supports, rows, columns and definitions now give exactly the arbitrary old arrows. A map of K diagrams is a map on the labels. Intertwining the operators is exactly intertwining the old arrows. This works in arbitrary dimensions. Exactness follows on vertex spaces and extension closure from the K calculation. Thus F′ is fully faithful and induces isomorphisms on first extensions.

The tests are arrays of the old relations, so they single out exactly the A-modules among the inputs. In particular F has image precisely the A-modules whose K diagrams are matrix diagrams. For substitution on relation symbols use zero on structural equations and the same arrays of old symbols on tests. This is compatible with the differential in the free path algebra and injective on raw assignments since every symbol has a separate coordinate, even for repeated equations.

### Identities

Use the following list, always comparing expressions for the same polynomial by multiples of displayed relations.

1. Use associativity on triples in K and **all** dependencies internal to the line.
2. In (1) compare acting on an incoming unit before or after precomposition with one more outside unit. Use the reverse comparison for outgoing extra rows. Include zero products.
3. Compare the two reductions of bₐ yₐ (a−1)° and of bₐ κₐ A_{a−1,h}. In the latter use (1) on the column and then the product in K.
4. Compare any line equation on an incoming extra column or with an outgoing extra row with killing at the first or last step. For each short law on constants, including their slides, also compare acting on an incoming common column with applying (1) twice.

The last comparisons exist because the short constant laws hold separately at every label.

### Removing structural values

Take assignments at FX,FY respecting the list. Kill the K product values by varying its units. Item 2 now says that the values for a step on incoming columns restrict a single variation of that step on the indicated inputs. Indeed precompose any unit from o by the units p→o. The values vanish on the unused inputs and their selected components agree with the values from p. A value from p itself vanishes off the specified label by factoring its unit this way. This covers every extra input, and every common input for a constant. The dual argument at q→t works for the outgoing extra rows. The two prescriptions agree on overlaps by item 3, so we can kill all (1).

Every line value now has zero extra blocks by item 4. Short constant laws have zero value by the incoming common columns. For each variable letter vary successive copies on their common blocks to kill the slide values. These are successive differences because u acts as identity there. The values on any remaining law agree across placements by sliding u from one end to the other.

We use the following rule with u=1. Two expansions of the same polynomial by relation multiples have the same value if each relation has cost at most 12, counting its padded length plus the number of letters in its two contexts. Indeed pad terms to the same length and slide u to one end. This gives an internal dependency with the same values. Thus a law of value zero may be used for rewriting with zero error. In particular long laws allow six surrounding letters. We give details of the lengths below.

* For the commutations of a scalar letter or Gₐ with the indicated position units, the values extend to a derivation of the matrix algebra generated by those units. Commute the letter through each defining product, diagonal sum and commutation. This gives the product rule and zero on the defining relations. A derivation δ of a full matrix algebra into any bimodule is inner. With full units e_{ij}, use N=∑ e_{i1}δ(e_{1i}) to obtain δ(x)=xN−Nx. Vary the letter accordingly. Commutations with projection products then have zero value by one binary definition at a time.
* For each support y=P y R, the value V satisfies P V R=0 by applying the projections and their idempotences. Here P,R are products of at most two named projections. Vary y by V to remove the value, using the sign for y−P y R. This preserves the preceding commutations since V intertwines the same units, by commuting through the support equation. This step includes Bₐ,Cₐ.
* Kill split values in order of increasing interval length. Any two splits have equal values by factoring into the three consecutive parts at their two cuts and using shorter splits. Vary G_J by that common value. The endpoint, input and commutation laws for nonsingletons now have zero values by a split, moving an input projector past the disjoint part when needed.
* For commutation with a diagonal mask Z, commute the letter through Z²=Z and the diagonal commutations of Z. The commutator value V commutes with the diagonal units there and V=Z V+V Z. On each resulting block Z acts by the same scalar 0 or 1 on both sides, so V=0. This works for scalar letters and for G_J disjoint from the mask positions. Binary definitions propagate this conclusion to Q_I and its intermediate names. For scalar commutation with M in (3), the row V of values satisfies V=R₀ V P and V C₀=0 by the product rule. Hence V=V C₀ M=0. Treat intermediate products by their definitions. Commutations with unused zero constants follow from their zero laws.
* Write T for the sum on the right of (4). It commutes with all diagonal units and T²=T by reducing products of diagonal units. Commuting through (4) and using Z²−T²=Z(Z−T)+(Z−T)T gives the same diagonal and idempotence argument for the value on (4), as Z=T at both representations. In this check T² has length 12, reduced using only short products and commutations of two letters. A use of (4) next to T costs 6+6.
* Remove the values on the extra definitions successively by varying the left-hand letter. Selecting that letter's tag does not use its operator.

All other steps here compare a defining law against a single letter, a binary split or a pair of projections on each side. The longest support has four letters and no such comparison needs more than six surrounding letters. In the derivation argument only the defining laws of the positions are checked as polynomial identities. The formula for N is then ordinary linear algebra on actual operators. Long products defining projections never have to be expanded at once.

### Reading the tests

The remaining values have the shapes of the arrays. Here and below a projection or intertwining valid on a polynomial by structural laws of zero value holds on the value assigned to that polynomial. This follows by comparing applying the projection or intertwining with the reduction.

For K products use the scalar, row and column supports. In particular Cₐ Bₐ is a full matrix. In the first two tests of (2) the value has first input tag on Wₐ and commutes with the other positions. In the third the value is a row. On the left the extractor gives first output tag on Wₐ and the other first diagonal units pass through it and Gₐ to B_{a−1}. On the right Bₐ is already a row. All endpoints follow from the Z_v supports and commutations. These calculations apply one position unit or one label projection to words of at most four letters.

For a line test in a fixed block let Λ_I be the value on Q_I G_I. It has the first active input tags on I and the indicated old endpoints. On W′ it has first-vector support on both sides. It commutes with the position units at active slots outside I.

In the stack for J write J₋,J₊ for the earlier and later remainders of J outside I. By splitting G_J at the two ends of I and commuting past disjoint operators the value on Q_I G_J is

      G_{J₊} Λ_I G_{J₋},                                           (5)

with 1 for empty parts. Stack these values over I and r in a column V. By (3) on G_J we have V=Q M V. Indeed one expands the final Q G_J on either side by (5). The expression giving (5) uses at most four letters, plus the two possible left factors from Q M. Hence every row dependency of Q kills V. At J=I this kills all unused output rows. We have recovered one old map per old relation.

Reading on first auxiliary vectors and first active inputs on J gives **all internal dependencies** of item 1 for these assignments. The row with first auxiliary output is supported only at the first auxiliary input. With unused slots fixed, a row of Q then gives precisely an equation on I multiplied by specified earlier and later words. Its row in (5) evaluates those two contexts on X and Y. Every dependency in the old path space occurs among such rows by fixing the unused positions.

The K triples of item 1 are the two reductions of products of three scalar, row or column operators. A chain has at most one line vertex. If internal, the adjacent pair is C B, C a°, b B or b a°, with respectively two, one, one or zero H indices. If at an end there is at most one free H index. Thus reading the entries gives all triples, including the zero products.

For items 2 and 3 use the same reductions on the operators in (2). For example an outside unit d on the right of the last test commutes through the uniform κ with zero error, and B d is the composite row or zero by the product test. The two zero reductions for extras use Gₐ (a−1)° and bₐ Gₐ. A particular tag is selected by T_{a y}, which commutes with the scalar letter bₐ. Thus bₐ gₐ(κ) B_{a−1} gives the two reductions through bₐ Bₐ κ and zero. The indicated specialization applies for Z_v.

For item 4 on extra coordinates compare Q_I G_I times the incoming scalar letter with splitting off the first G and applying (2). For an outgoing extra row commute b through Q_I, split off the last G and apply (2). In these calculations Q_I acts as a coefficient on the latter reduction. The words for the triple and extra comparisons have at most five letters before applying the indicated laws.

#### The short rows

It remains to compare a short constant law on an incoming common column. For a short I starting at step a use S_y=T_{a y}, the two f's selecting the output tag. Write T_x for the product of the four f's selecting the input word x. Multiply the test Q_I G_I on the left by S_y and on the right by B at the initial vertex. We can use with zero error

    S_y Q_I = ∑_x (Q_I)_{yx} T_x Π,                               (6)

where (Q_I)_{yx} refers to the active slots. Here is the complete length check.

For either sign expand the block to obtain S_y U L Z R G_I B. Expand U into two factors and move the two selectors to their pairs, using f_i U_j=d₁ f′_i. Collect the two d₁ next to L, which absorbs them. This gives L S′_y Z R G_I B, with primed selectors on the auxiliary positions. The two selectors plus L,R,G_I,B leave exactly six places for (4). Move the primed selectors through the diagonal units and multiply at each position. Only the row y survives. The words are now

    L D_x S′_y R G_I B.

Peel one factor L_j off L at a time, bring its diagonal unit next to it and use L_j d_i=f_i. Expand R and use f′_i R_j=d′₁. This proves (6) in the required context. Using (4) gives length 12. After selection the length is 10, and peeling a factor raises it to 11 until the next product reduces it again. The two factors of R also fit. All reductions at length 12 use short products or commutations of two named operators. No such calculation is needed for a long row.

Move Π through G_I to B, where it acts as identity by the row support. Split G_I. By inactive commutations each T_x G_I gives the product of the two g's at the indicated tags. Move these across B successively by (2). The result is the row at the last vertex times the short constant law on the specified label. It has value zero since Z_v specializes to a scalar and every other law is unchanged. After (6) the word T_x Π G_I B has length seven. In removing Π expand the support of B, absorb Π against P★ and contract the support again, using at most six letters of context for a long law. The two applications of (2) then have at most three surrounding letters. Reading each column gives exactly the last comparisons of item 4.

All variations after the slides were uniform over the placements. This proves the pullback modulo variations.

### Conclusions used below

* C is free on a finite directed quiver. F′ is exact, fully faithful and induces an isomorphism on Ext¹ into A′-modules. Among its values the ones satisfying the tests are exactly the images of A-modules. The resulting F on A-modules has positive multiplicities as in the path requirements. Its image is characterized by its restriction to K, including for modules of arbitrary dimension.
* The relation substitution, zero on structural symbols and arrays on tests, takes a differential to the substituted equation in the free path algebra. It is injective on raw assignments. At X=A,Y=DA every assignment on FX,FY respecting the four groups of identities comes, modulo arrow variations, from one on X,Y respecting those same groups.
* The individual paths specified above exist independently of the number of copies used in Part 3.

## Part 2. Comparison after reduction to degree zero

The multiplicity matrix of Part 1 will be written T₀. We use T here for a dg algebra and R₁ for the first dg algebra obtained by adjoining relation symbols. Equation numbers start again in each part.

Use left modules, writing products in composition order. For a connective dg algebra T write HᵢT=H^(−i)T and A=H₀T. There are two useful facts.

* The reduction Δ_T=A⊗ᴸ_T A has H₀=A, H₁=0 and H₂=H₁T as bimodules.
* A map of bounded-above T-bimodules is a quasi-isomorphism if it becomes one after derived tensoring on both sides with A.

Indeed tensor the triangle fib(T→A)→T→A with A. The fibre is concentrated in cohomology degrees ≤−1 and H₁ of it is H₁T. Tensoring a bounded-above complex with A preserves its highest possible cohomology group. This follows by truncation, since tensor is right t-exact over a connective algebra and in degree zero on the heart is ordinary tensor over A. Equivalently, on two degree-zero modules the relative bar complex has cohomology only in nonpositive degrees and its top cokernel imposes precisely the A-balancing relations. This proves the first assertion by the connecting map, with the actions induced from T. Applying the same observation to a nonzero cone proves the second.

### The comparison on cells

Take T a free graded path algebra on finitely many generators over the product S of vertex fields, in nonpositive degrees, with triangular differential. It has a finite diagonal resolution. Take the cone of the multiplication kernel in T⊗_S T mapping into T⊗_S T. The kernel is free as graded bimodule on symbols δx, one for each generator, via δx=x⊗1−1⊗x. Indeed along each word the consecutive differences of cuts form a basis of the kernel. The differential of δx is δ(dx) by the product rule. This is a finite cell resolution by triangularity. It proves smoothness and computes Δ_T by reducing all coefficients to A. Use homological degrees on the resulting complex. There is a vertex term Q₀ and a term in degree i+1 for the generators of degree −i, all sums of projective symbols

    [a,b] = A e_b ⊗ₖ e_a A

for a generator from a to b. Use the sign convention on each term making the first differential the endpoint difference and subsequent differentials the derivatives of the generator differentials. This amounts to alternating signs on successive generator terms of the cone.

A dg matrix substitution on unshifted vertex sums gives a T-bimodule P_T, a finite sum of vertex projectives as a right module. Its functor P_T⊗_T− has left adjoint with bimodule P_T^∨, the dual as right module. Write P for the reduction on the right to A. Its left action factors through A. For a projective A-bimodule B write

    ΓB=P^∨ ⊗_A B ⊗_A P.

This operation on projectives replaces symbols by their arrays of entries and acts by the ordinary substitution on path coefficients. It sends a count matrix E with input rows and output columns to T₀ᵗ E T₀ for T₀ the matrix of vertex multiplicities. We use the same ordinary tensor formula for Γ on submodules, taking images in the ambient substituted projectives.

The adjunction counit and its reduction on both outer sides are

    P_T^∨ ⊗ᴸ_T P_T → T,                  ΓΔ_T → Δ_T.                 (1)

The second formula uses Γ termwise on the cell complex. Indeed the source after reduction is P^∨⊗ᴸ_T P, computed with the middle diagonal resolution. Its comparison sends vertex entries by contraction on matching copies and generator entries by differentiating the substituted words. To verify this before reduction, apply the vertex contraction on the two free outer factors and send each δx to the derivative of its matrix entries, with the two outer copy indices selected. This respects the endpoint difference by telescoping and the differential by the product rule. It lifts evaluation on multiplication, proving the formula. The first map of (1) is between bounded-above objects by connectivity. Thus the **second** comparison being a quasi-isomorphism already proves full faithfulness on the entire derived category.

### Free quiver and relations

Let C be a free finite directed path algebra. Impose structural equations and tests, using A′ for the first quotient and A for the final quotient. Suppose a matrix substitution into C gives an exact fully faithful F′:mod C→mod A′ preserving first extensions, whose restriction to mod A gives F:mod A→mod A. Require that satisfying the tests in the image of F′ be equivalent to coming from mod A. Then F has extension-closed image too. Read an extension first in mod A′ and use the image condition on its middle term. The corresponding sequence of old modules is exact since an exact fully faithful functor reflects exactness.

Adjoin to C a degree −1 symbol r for each displayed relation f_r, with d r=f_r. Call this dg algebra R₁. Lift the substitution to R₁ using zero on the structural symbols and arrays of old symbols on the tests. We assume these formulas commute with d and give an injection on raw assignments to the relations at X=A,Y=DA, before dividing by variations. In the matrix presentation every symbol has an individual coordinate.

Now Δ_{R₁} has terms Q₂→Q₁→Q₀ for relations, arrows and vertices. Put

    V=ker(Q₂→Q₁)=H₁R₁,         V′=ker(ΓQ₂→ΓQ₁),         m:V′→V

using (1) for m. The identification H₁R₁→V just reduces on both sides of a symbol r. Indeed, for a cycle z=∑ a r b its derivative δz reduced to A gives ∑ ā (δr) b̄. The terms differentiating a or b vanish. In the connecting isomorphism for Δ_{R₁} this is the class of z. With one side reduced, the endpoint difference of δz is z⊗1 or −1⊗z, according to the side, which gives the lift computing the connecting map. Use the corresponding common sign. In particular every formal identity among the relations gives a class in V. Substitution of such a cycle gives exactly its entries in ΓQ₂ followed by the comparison (1).

The comparison for R₁ is an isomorphism on H₀,H₁ and onto on H₂. Apply bimodule Hom into Homₖ(X,Y) for X=A,Y=DA. This is ordinary vector space duality. Indeed h↦(a⊗bᵒᵖ↦h(b)(a)) identifies the coefficient module with the dual regular module of Aᵉ=A⊗Aᵒᵖ. On ΓQ the cochains are the same as on Q with FX,FY, by the matrix interpretation. In more detail a map from [a,b] into Homₖ(X,Y) is just a map Xₐ→Y_b. Each substituted symbol splits into symbols indexed by pairs of summand copies at its two endpoints. Evaluating all of them is exactly a block map (FX)ₐ→(FY)_b. The vertex comparison contracts copies and the arrow comparison differentiates the substituted arrows, so dualizing gives respectively F on vertex maps and the product rule on variations.

In degree zero cocycles are module maps, and in degree one the cocycles are the off-diagonal blocks of extensions, modulo vertex changes for the coboundaries. The comparison is induced by F, giving the first two isomorphisms. Degree-two cohomology is the raw assignments modulo arrow variations.

If a substituted raw assignment is an arrow variation, that variation vanishes on all structural equations. Hence it gives an extension over A′. By the property of F′ it comes from old free arrow variations up to changes of splittings at vertices. Such changes do not affect values on any relation since both representations satisfy it. Differentiate the substitution to see that the original assignment is an old variation, by raw injectivity. This proves the degree-two injection on cochains modulo variations, hence surjectivity of m.

The cone of the comparison is therefore exact except in its highest homological degree three. Splitting from the bottom up, U=ker m is projective and its inclusion into the top term ΓQ₂ is split, hence so is its inclusion into V′. We obtain

    V′=U⊕V,         m=pr_V,        counts(U)=T₀ᵗ E₁ T₀−E₁,

where E₁ is the count matrix of Q₀−Q₁+Q₂.

### Closing the identities

Let J₀⊂V be generated by a list of identities. Require that at X=A,Y=DA every assignment at FX,FY respecting the list agree modulo variations with the substitution of an assignment at X,Y respecting the same list. Put K(J)=image(ΓJ→V′). The requirement gives

    m⁻¹(J₀) ⊂ K(J₀).

Indeed the allowed assignments modulo variations are the duals of V/J₀ and V′/K(J₀). The identity values are the pairings with the indicated submodules, and the annihilators of variations are the kernels V,V′. To see the assertion for K(J₀), present J₀ by a surjection from a sum of projective symbols, one for each generating identity. Ordinary Γ preserves surjections. Thus K(J₀) is generated by the individual matrix entries of those identities after substituting the path coefficients, leaving the relation symbols as independent entries. These are exactly the components tested by the identities at FX,FY. An element of m⁻¹(J₀) therefore annihilates every allowed assignment at FX,FY.

Iterate Jₙ₊₁=m K(Jₙ). These submodules increase by surjectivity of m and monotonicity. Since every K(Jₙ) contains ker m, we have m⁻¹(Jₙ₊₁)=K(Jₙ). At stabilization

    K(J) = U ⊕ J.                                                    (2)

The iteration terminates by finite dimension of V. No injectivity of ΓJ→V′ has been assumed. We use the projective U, the projection m and (2) in the next part.

## Part 3. Removing the discrepancy by two extra degrees

Here H,W are sums of projective A-bimodules, replacing the earlier notation for coordinate spaces. Write T=T₀ for the matrix of Part 1. Use V′=U⊕V and the submodule J from Part 2. B in the elimination is an integer counting copies.

### The required chain map

We seek projective sums W,H with maps D₀:W→H and θ:W→J and a quasi-isomorphism between the following two-term complexes, shown vertically under one another.

    ΓW ───(ΓD₀,Γθ)──→ ΓH ⊕ U ⊕ V
     ↓                     ↓
     W ─────(D₀,θ)──→  H ⊕ V

Use the maps ΓJ→U⊕J↪U⊕V and J↪V. The right vertical map must restrict on U⊕V to (0,m). The construction uses the paths of Part 1.

### Projectives

Use domain rows, codomain columns for substitution matrices. Write [i,j] for the projective bimodule symbol from i to j. Start with W₀,H₀ of count difference E₁=counts(Q₀−Q₁+Q₂), using for instance its positive and negative parts entrywise. Adjoin B copies of

    W₊ = ⊕_{i≠p} [p,i],                H₊ = ⊕_{j≠p} [j,p],

using the same notation W₊,H₊ for the repeated sums. Take B a sufficiently large multiple of 16 and |I′|. Write γ⊗δ in position (u,v) of a map W₊→H₊ for sending the symbol of copy u at [p,i] to γᵢ h_{j,v} δⱼ, summed over j. Here h_{j,v} is the target symbol, and the two paths out of p are read at the indicated endpoints.

Construct the map W₀⊕W₊→H₀⊕J⊕H₊ in the form

              H₀⊕J      H₊
    W₀          0        A₀
    W₊          B₀       D₊.

Choose A₀ and B₀ exactly by the scalar units. For W₀ at [i,j] use products γ h_{t,v} δ with the units from p to j and i to t, taking a fresh copy v per choice. For each generator z of H₀ or of the bimodule J at [i,j] use γ z δ with the units from j to t and p to i, in fresh domain copies at [p,t]. At equal endpoints take the identity. After Γ these maps give respectively

    A₁: ΓW₀ ↪ common H₊ columns at t,
    B₁: common W₊ rows at t ↠ ΓH₀ ⊕ U ⊕ J.

The first is split by scalar matrices, and the second uses image(ΓJ)=U⊕J. Indeed all entries are selected individually, with any coordinates carried by an identity at t remaining distinct. The lists use boundedly many copies independently of B and are disjoint from one another.

### The desired elimination

For the moment consider matrices C on the B copies with entries sums of γ⊗δ, where the paths are in the span of g_{y,a} and q_α. Thus ΓC acts just on the common positions. Put

    D₊ = C + diag(E⊗E) + (E⊗l_{uv}) + (r_{uv}⊗E),                  (1)

where l_{uv},r_{uv} have the second prescription with a=δ_{uv} and arrays of paths still to be chosen.

After Γ the extra-to-extra entries at label pairs both different from p give isolated identities, since the other ends of l and r have input only at p. Remove these identities. The surviving extra rows and columns are exactly W₊ and H₊, respectively, on the original labels. For clarity, a common row has a label pair (a,b) and indices (copy,position). Here a is the input label at p and b the output label at the position. For common columns the position is at the input and the output is at p. A term γ⊗δ uses the appropriate entry of F(γ) from the new output label to b on the left and the entry of F(δ) from a to the new input label on the right. Thus g_y⊗g_z takes position y to z with unchanged labels. The surviving extra rows have label pairs (p,b) and the surviving extra columns have pairs (a,p).

The matrix is now

                       ΓH₀ ⊕ U ⊕ V     H₊       common
    ΓW₀                      0           0          A₁
    W₊                       0           0          L
    common                   B₁          R          P

where P is ΓC on common positions. L and R come from l and r respectively. When P is invertible, its elimination gives

                  −A₁ P⁻¹ B₁        −A₁ P⁻¹ R
                  −L  P⁻¹ B₁        −L  P⁻¹ R.                      (2)

For a matrix in these row conventions, eliminating an invertible bottom-right block sends an element (y,z) in the target to y−zP⁻¹(B₁,R) and projects the domain off the common rows. This gives the displayed differential and keeps every element of the untouched target summands fixed.

We want the upper left entry to identify the complements of W₀,H₀ in ΓW₀,ΓH₀, including U in the target complement. This is possible by positivity and by

    counts(U) = Tᵗ E₁ T − E₁.

Indeed each of ΓW₀ and ΓH₀ contains a chosen copy of W₀ and H₀ respectively by the positive diagonal of T. The counts of the remaining projectives on the two sides agree after adding U to the target. Equal counts give an isomorphism by the decomposition into the symbols [i,j]. Prescribe zero on the other components of the upper left. We want the upper right to be A₀ on W₀ alone and the lower left to be B₀ into H₀⊕J. The lower right must equal (1).

### Choosing C

Start C with identity entries g_y⊗g_y on the seven set-aside indices, in each copy. On each of D and I′ do the following separately. For a set of size h, partition the copies into groups of h. Number the set and each group in the same way. In the group put

    C_{uv}  +=  g_v ⊗ g_u,

where u,v on the right denote the associated positions of the set. Thus ΓC exchanges copy and position indices. Its inverse is the same exchange. The two partitions are independent.

Add terms Δ to C using only the seven set-aside indices. They can prescribe the first three entries of (2) arbitrarily as above. Indeed we only need entries of P⁻¹

* from the columns of A₁ to the rows of B₁,
* from the columns of A₁ to s_R,
* from s_L to the rows of B₁.

The first block can be set by splitting A₁ and lifting along B₁ from a projective. For the other two use that L at s_L and R at s_R are the indicated identity maps on the surviving symbols. Only finitely many copies of s_L,s_R occur since A₀,B₀ are already fixed.

For precision, for each term in these prescribed entries draw a separate finite chain from its start to its end, using fresh intermediate copies at x. Read the two path coefficients one arrow at a time, in product order for the left coefficient and reverse product order for the right. An arrow step at x uses q_α in that factor and g_{x,i} for the unchanged old label in the other factor. A scalar step from y to z at old labels i,j uses g_{y,j}⊗g_{z,i}. Include scalar steps at both ends so all arrows occur at x. The added matrix on these positions is strictly triangular in a suitable order, since starts, ends and intermediate positions are disjoint. Its finite inverse series gives the desired products, adjusting the initial scalar for the sign. There is no chain from s_L to s_R. Neither b index is used.

In particular Δ is a sum of a fixed finite number of single terms, independently of B. All choices made to this point can be fixed first in a finite initial segment of the copies, since the exchanges on D and I′ never meet the seven indices.

### One factorization for the last entry

It remains to choose the f_y for all l_{uv} and r_{uv}. On the two b positions, the lower right entry of (2) already reproduces exactly

    (E⊗l_{uv}) + (r_{uv}⊗E).

Indeed the entry l_{uv} on one side pairs with −E on the other, and likewise for r_{uv}. There is no contribution from the s positions. The remaining product through D can reproduce any sum of at most 16B terms of the form

    matrix entry (u,v) = γ_v ⊗ δ_u,                                 (3)

where the entries of the path vectors are in the specified span of g, q and E and zero padding is allowed. In fact every copy-position pair in D is matched by P⁻¹ to one other such pair. For one term put δ_u at the first pair in row u of L and −γ_v at the matched pair in column v of R, for all u,v. The path prescription realizes this. The order of the factors is important. Through an intermediate label pair (j,i), L retains i via E and contributes the right path from p to j, while R retains j and gives the left path from p to i.

Now C+diag(E⊗E) is such a sum. The seven identity positions and E use at most 8B terms, one per position per copy. The two exchanges use just

    B/16 + B/|I′|

terms because each **entire group** is a single term of (3). Finally use a separate term per summand of Δ. The total is at most 16B for large B. Using this single decomposition gives the lower right entry of (2) exactly. The inputs for (3) are all among the prescribed paths. The choices on D affect none of the other entries of (2).

Cancel the isomorphism of complements in the upper left. The projection of this elimination on U⊕V kills U and keeps V, and the earlier eliminations act by the identity on these untouched columns. This gives the required quasi-isomorphism.

### The dg algebra L and its functor

Adjoin to R₁ the symbols of H in degree −1 with zero differential. Its H₁ becomes V⊕H, since words with one new symbol simply have their path coefficients reduced to A. Adjoin W in degree −2 with differential representatives for D₀,θ in this group. Call the result L.

More explicitly the differential of a new generator from a to b can be chosen in its (b,a) corner by multiplying cycle representatives by the two vertex idempotents. The new degree −2 generators do not change H⁰.

For the dg substitution choose cycles on H representing the given projection on ΓH. On W first realize the projection ΓW→W by expressions linear in the W symbols, lifting the path coefficients arbitrarily. The discrepancy in commuting with the differential is a cycle of degree −1 before adjoining W. Its class is zero by the commuting square of the two-term projection, using the cycle interpretation of m. Correct by a primitive. The primitive has two degree −1 occurrences, so its derivative vanishes on reduction to A.

For L the complex Δ_L is simply

    W → Q₂ ⊕ H → Q₁ → Q₀.

Its top differential is (θ,D₀), since coefficients differentiated next to a negative symbol vanish on reduction. The comparison (1) of Part 2 on the two top terms, restricting the second to cycles for the next map, is precisely the two-term projection. It induces isomorphisms in degrees three and two. The lower comparisons are unchanged. Thus the counit calculation in Part 2 proves full faithfulness.

The resulting dg algebra is smooth, connective and degreewise finite by the finite cell resolution and directedness of the ordinary quiver. Its action on cohomology is the original F by the unshifted vertex sums. For the positive multiplicity matrix with at least two vertices in the application it misses every simple, including as an image from an unbounded object.

## Part 4. A compactification on three layers

Write L for the resulting connective dg algebra with A=H⁰L. Its underlying graded quiver is free on degrees 0,−1,−2 with directed degree-zero arrows. Let f on left dg modules be its matrix action and g its left adjoint. We know that f is fully faithful, acts on cohomology by the ordinary F and misses every simple. We use these features of the ordinary presentation.

* The vertices are p, o, the line vertices, q and t. Every vertex v has label spaces V_{v,i} with z_v common coordinates for every i, and one extra coordinate at label v for v≠p. Here z_p=z_o=z_q=z_t=1 and every z_v is positive.
* The matrix category K has all units on matching labels between strictly increasing levels, with the line forming one level between o and q. The unit products reduce to matrix products. A module belongs to the image of F exactly when its K diagram is the prescribed matrix diagram on a family of label spaces. This holds in arbitrary dimensions.

The goal is an adjunction G ⊣ F₀ on a finite window B, with F₀ j ≃ j f on repeated modules and invertible counit G F₀ j → j. The following two elementary facts will be used to obtain it.

### Getting roofs from tests

Let ℓ ⊣ r have fully faithful right adjoint with image 𝔈^⊥, where 𝔈 is a set of compact objects. Orthogonality includes all shifts. Then the compact kernel of ℓ is thick(𝔈). Moreover every map ℓX→ℓY with X compact is represented by a roof

    X ← X′ → Y

with X′ compact and cone of the back arrow in thick(𝔈).

Start with Y₀=Y and form triangles

    Aₙ → Yₙ → Yₙ₊₁ → Aₙ[1]

where the first arrow evaluates one copy of each shifted test per map into Yₙ. Let Y∞ be the sequential homotopy colimit. Mapping out of a compact into Y∞ gives the colimit of maps, by the direct-sum triangle for that homotopy colimit. Thus Y∞ lies in 𝔈^⊥. Each test is killed by ℓ by adjunction, so Y→Y∞ becomes invertible under ℓ. Hence the given map comes from X→Y∞, which factors through some Yₙ.

To step back from a map X→Yₙ₊₁, factor its composite to Aₙ[1] through a finite subsum. Replace X by the fibre of that map to the finite subsum. The resulting composite to Aₙ[1] vanishes, giving the lift to Yₙ. The new source is compact and the back arrow has cone in thick(𝔈). Repeat. The composite back arrow has the same cone property by the octahedral axiom.

If X is compact and ℓX=0, run the construction at Y=X. The map X→Y∞ is zero, so X→Yₙ is zero for some n. Then X→Yₙ₋₁ factors through Aₙ₋₁, hence through a finite subsum. Precompose by the fibre of this factorization to make the composite zero already at stage n−1. Repeat to obtain a zero map to X with cone in thick(𝔈). Thus X belongs to that thick subcategory. For arbitrary X killed by ℓ the same tower exhibits X in the localizing closure of 𝔈, by taking the homotopy colimit of the fibres of X→Yₙ.

### Removing retracts

Let Q have finite-dimensional endomorphism algebra and no positive self-maps in an idempotent-complete triangulated k-category. Every object of thick(Q) is a finite successive extension of shifts of indecomposable summands of Q.

Indeed let 𝒯[a,b] consist of successive extensions with factors in add(Q)[a], …, add(Q)[b] in that order, the earlier factor mapping into the extension. Here add denotes finite sums and summands. Any finite extension can be put in that order since an inverted adjacent pair splits by the positive vanishing. One uses associativity of extension by the octahedral axiom.

These classes are closed under summands by induction on b−a, the case a=b being clear. For X in the class take its triangle A→X→X′ with A in add(Q)[a] and X′ in 𝒯[a+1,b]. Since Hom(Q[a],X′)=0, the first map is a right approximation. The induced surjection from Hom(Q[a],A) onto Hom(Q[a],X) splits as the projective cover plus a zero map on an extra projective. This description lifts back to the approximating objects by Yoneda on add(Q)[a]. For X=Y⊕Z the projective cover is the sum of the two covers. Thus the cone of the minimal approximation to Y is a summand of X′, so belongs to 𝒯[a+1,b] by induction. This gives Y∈𝒯[a,b]. The union therefore is thick, and splitting each factor into its indecomposables proves the assertion.

### The window and its first localization

Give a word weight minus its degree. Use the dg category B on vertices (a,i), i=0,1,2, with

    B((a,i),(b,j)) = L_{≤j−i}(a,b),

the words of weight at most j−i. Differential decreases weight. This is finite and directed, ordering first by layer and then by the ordinary quiver order. Thus it is proper, smooth by the finite relative bar, and its regular module is silting. Write π ⊣ j for extension and restriction along folding to L. In particular j repeats the module at all layers with identity links.

Here is a direct resolution of jM for any dg module M. Take the word resolution from Part 2 applied to M, with its two terms

    ⊕ₓ L ⊗ x ⊗ M   →   L ⊗ M,      a ⊗ x ⊗ m ↦ ax ⊗ m − a ⊗ xm,

using the vertex ring for tensors and one summand per generator x. At layer h keep words of weight ≤h in the right term, and weight(a)+weight(x)≤h on the left. The differentiated generator differential respects the filtration, since differentiation of dx splits a word of smaller weight and its right suffix acts on M. The resulting sequence augmented to M is exact at each layer. One can move the last letter of any nonempty word onto M, and the leading terms ax ⊗ m are independent by unique last letters. The terms are filtered by free B cells generated at layers 0 and weight(x), respectively, with complexes over k as coefficients. The finite filtration gives a derived resolution even for unbounded M. Folding these cells gives back the full resolution over L. Thus the counit π j→1 is invertible.

Write P_{a,i} for left representables. We claim that the first kernel is generated by the link cones

    K_{a,i} = cone(P_{a,i+1} → P_{a,i}),           i=0,1.

In fact their joint right orthogonal consists of objects on which all links act by quasi-isomorphisms. On the heart, identifying the layers via the links recovers an A-module since the ordinary arrows agree by the link relations and the boundaries on a layer difference of one impose all the relations of A. Hence these are exactly the heart objects coming from j. This implies the assertion in all degrees by the following observation, used also for jf.

The image of either fully faithful functor is closed under triangles, sums and products by its vertex formula. Consequently it contains all objects whose cohomology objects it contains. First use finite truncation triangles, then take the homotopy limit of lower truncations of a bounded-above object, then the homotopy colimit of upper truncations. These recover the indicated objects since cohomology stabilizes degreewise and sums and products are exact on complexes over k. Identifying a right orthogonal with the image of the right adjoint identifies the localization kernel with the localizing closure of the tests, by the evaluation argument above.

On compacts denote the first kernel by 𝒦. Its generator P=⊕ K_{a,i}[i] is tilting. Indeed Hom(P_{b,h},K_{a,i}) is represented by the successive quotient of word spaces of weight h−i, concentrated in degree i−h or zero. In the fibre computing Hom(K_{b,h},K_{a,i}) the two contributions, from h and from h+1 shifted by −1, are both in degree i−h.

### Recognizing the second image

For a K diagram X write J_i:X_p→X_t for the first coordinate unit at label i and J=∑ J_i. Let J′ use the extra coordinate at label t. For a middle vertex v, meaning any vertex strictly between p and t, use

* c_{v,h}:X_p→X_v, the sum over labels of the units entering common coordinate h, and c_{v,★} entering the extra coordinate,
* d_{v,h}:X_v→X_t, the sum of units reading that coordinate to first coordinates, and d_{v,★} reading the extra to the first coordinate on its label.

The following conditions characterize a matrix diagram.

1. The row (J,J′) is surjective to X_t and each row of the c's is surjective to X_v.
2. Each column of the d's is injective from X_v. We also require injectivity of the map

       X_p² → X_t²,          (x,y) ↦ (Jx+J′y, (J−J_t)y).               (1)

Necessity holds label by label. For sufficiency J is injective. For each i lift the individual incoming unit p→o on label i at its common coordinate into the row of c's at o, using a linear splitting. Denote the common component of this lift by π_i on X_p. Reading the common coordinate at o to the first positions at t gives Jπ_i=J_i. Reading just one label l gives J_l π_i=δ_{li}J_l, and reading to the extra at t gives J′π_i=δ_{ti}J′. Thus the π_i are orthogonal idempotents of sum one by injectivity of J. Put U_i=im π_i. The row at t identifies X_t with X_p⊕U_t by surjectivity and (1). At v the products d_h c_l are δ_{hl}J on common coordinates, the mixed products are zero and d★ c★=J_v. Thus c★ vanishes off U_v by column injectivity. Reading the columns again shows that the row gives an isomorphism from X_p^{z_v}⊕U_v to X_v. All individual units now have their prescribed matrices, by composing with the spanning columns from p and the separating rows to t. This proves sufficiency.

### Completion to three terms

We show that the second localization gπ ⊣ jf also has compactly generated kernel. Include the link tests. For each injection or surjection above, place its source in the middle for an injection and its target in the middle for a surjection. We will make this a condition on the middle cohomology of a three-term diagram

    D₀ → D₁ → D₂

of vertex sums acting on modules. The diagram is to be short exact on every matrix diagram. In D₀ use 15m copies of p and 3m copies of each of o,q. In D₂ use 10m copies of t and 3m copies of each of o,q. Use in D₁ the sum of these two vertex lists. For a test at a line vertex add that vertex once in D₁ and D₀. Here m is independently sufficiently large.

In a fixed label let U,W be the dimensions supplied by p and t, respectively, and C,D the total middle-vertex dimensions in D₀ and D₂. Thus U=15m, W is 10m or 20m and C,D lie between 6m and 9m up to a bounded term. Match every coordinate at the two ends to a distinct middle coordinate using the following numbers.

    positions                         first map       second map
    middle vertex → t                      C             D−U+W
    p → middle vertex                   C+U−W              D
    p → t                                W−C              U−D

All counts tend to infinity and exhaust the three lists. Choose bases adapted to the requested injection or surjection, reserving its matches first and allowing no other arrows into or out of its reserved middle summands. The remaining matches exist by the counts. Returning to the original bases realizes the requested block exactly. We can do this in each label separately since K contains all the required units. The product is zero in K because the matches are disjoint and composition through a middle vertex agrees with actual matrix multiplication.

Use layers 0,1,2 respectively for this diagram. Its product is zero in H⁰B because it is zero in A and the weight-one relation symbols fit across the two layers. Thus the corresponding representable modules, in reverse order, give a compact three-term twisted complex by choosing a null homotopy of the product. Mapping out of it into a B-module gives these three columns and the homotopy. On cohomology of each column the first differential is the displayed diagram. The middle column of the second page survives, as every later differential changes column by at least two. Consequently vanishing of the mapping complex forces the required injection or surjection on cohomology, by the isolation of the middle summands. Conversely for jf-images every row is short exact by construction. This finite filtration works on unbounded modules. For link-local objects the layers of cohomology are already identified. The recognition argument and truncations now identify the joint right orthogonal with the image of jf.

### A graph on the window

Write U,V for the L–B bimodules of π,gπ respectively and U⁎,V⁎ for their duals on the L side. Products are derived. The two counits give UU⁎≃L and VV⁎≃L. For the functor Φ(R)=R V⁎ on perfect right modules, every map Φ(R)→Φ(S) is represented by R←R′→S with Φ of the back arrow invertible. Indeed projective duality carries gπ on perfect left modules to Φ on perfect right modules. This follows first on representables by the definition of V⁎ and then on all perfect modules. Dualizing the roofs for gπ gives diagrams R→Z←S with Φ of the second arrow invertible. Their homotopy pullbacks give the asserted roofs, still in perfect modules.

Every e_i L is in the image of Φ. Its image is closed under cones by the roof property, since one can form the cone of the forward arrow of a roof. Layer zero gives ⊕ e_i L from p and z_v copies of that object plus e_v L from each v≠p. Remove the known summands by taking cones of split inclusions, obtaining e_v L first for v≠p and then for p.

The dg matrix substitution respects weight since all words of the same degree have the same weight. It therefore acts on the window at the same layer positions. If F₁ is this initial substitution on B-modules then F₁ j=j f on the nose, since the links act as identities. Its left adjoint has bimodule X with UX≃V by taking left adjoints. It is perfect since B is finite directed and the values on projectives are finite sums of projectives. For any such X consider the triangle

    N → X V⁎ ─α→ U⁎ → N[1],

where α is adjoint to UXV⁎ ≃ VV⁎ → L. Composition of Uα with UU⁎→L gives the specified isomorphism UXV⁎→L. Hence Uα is invertible and UN=0. All terms are perfect over B–L by vertexwise right L-perfection and the finite B bar. Here ⊠ denotes exterior product over k. Apply the evaluation argument to U acting on B–L bimodules. The unit is detected on underlying B-modules, so the local objects are exactly the right orthogonal to P⊠L_L. The compact kernel is therefore thick(P⊠L_L).

The object P⊠L_L has no positive self-maps and has endomorphism algebra End(P)⊗H⁰L, since P is tilting in the kernel and L is connective. Its indecomposable summands are P_a⊠e_i L for indecomposable summands P_a of P and the vertices i. Indeed their endomorphism algebras are local, since quotienting by the nilpotent radical of the second factor leaves End(P_a), and the listed objects sum to P⊠L_L with multiplicities. The argument for removing retracts gives a finite filtration of N by these objects with shifts.

Take the first term P_a ⊠ Φ(R) mapping into N, absorbing shifts into R. Its composite into X V⁎ is a map

    Φ(R) → Φ(RHom_B(P_a,X))

by adjunction and perfection of P_a. The module on the right before Φ is perfect over right B. Take a roof. This gives R′ with Φ(R′)≃Φ(R) and a map P_a ⊠ R′→X inducing the desired composite after tensor with V⁎. Replace X by its cone. This leaves UX≃V unchanged, since UP_a=0. The new error is the cone of the first term mapping to N by the octahedral axiom. The new map to U⁎ is uniquely determined by restriction to the old X V⁎, since the removed term is left orthogonal to U⁎ in every degree. It is therefore the map adjoint to the prescribed evaluation.

After finitely many steps α is invertible. For G=X⊗_B− with right adjoint F₀ the chosen isomorphism πG≃gπ gives F₀ j≃jf by adjunction. Under this identification the adjunct along π ⊣ j of the counit G F₀ j→j is the counit of the composite πG ⊣ F₀ j. The latter is UXV⁎≃VV⁎→L, so the original counit is α, as required. The functors preserve perfect objects since B is smooth proper. In particular the counit statement holds for every local perfect object.

## Part 5. From one omitted object to an ordinary algebra

In this part A denotes a silting generator, K a thick subcategory and F the right adjoint on the window. D is field duality.

### A criterion

Let 𝒟 be a smooth proper enhanced category with silting generator A and Serre functor S. Let K=thick(P) for a presilting P and put ℛ=K^⊥. Suppose

    K = ⊥ℛ,        G ⊣ F,        Fℛ ⊊ ℛ,         GFY → Y invertible for every Y∈ℛ,

where ⊥ on the left denotes left orthogonality, the inclusion is of essential images and the displayed map is the counit. Use enhanced functors with perfect graphs. These data give an ordinary finite-dimensional algebra R with finite left and infinite right regular injective dimensions.

For Part 4 take 𝒟=per B, A the left regular B-module, P the sum of the shifted link cones and F=F₀. By the first localization, ℛ consists exactly of the local perfect objects. If X is perfect and πX≠0 then πX is a nonzero perfect L-module. Its highest nonzero cohomology is finite dimensional by connectivity and degreewise finiteness, so has a quotient onto a simple S_i. Truncating and using the quotient gives a nonzero map to a shift of S_i, hence X maps nontrivially to a shift of jS_i. Each jS_i is local and perfect by finite dimensionality and smoothness of B. Thus K=⊥ℛ. We have Fℛ⊂ℛ by F₀ j≃j f, and Y=jS_p lies outside Fℛ because f misses S_p even in the unbounded derived category. The required counit is the last assertion of Part 4.

Here we use two facts about smooth proper dg categories with a generator. For an algebra presenting such a category, any module of finite total cohomology is perfect, by tensoring the perfect diagonal with the module. On perfect left modules the functor X↦D RHom(X,B) over the presenting algebra B gives the Serre pairing, first on the free module and then by cones and summands. It is an equivalence by projective duality followed by field duality, using the same perfection statement on the other side. Also an upper triangular gluing of two such categories along a perfect bimodule is smooth proper. In the diagonal resolution group words at the unique crossing of the two components. Equivalently for the triangular algebra T with diagonal subalgebra E and crossing bimodule M, the two-term relative resolution is T⊗ᴸ_E M⊗ᴸ_E T → T⊗ᴸ_E T, with the difference of the two products. Its cone is T since M⊗ᴸ_E M=0, and both terms are perfect. Properness follows from that of the components and the perfect crossing.

### A single gluing

We may replace G,F by G[t],F[−t] without affecting any hypothesis. Let H be left adjoint to G, which exists by Serre duality. We have

    GK ⊂ K,              cone(X → GHX) ∈ K  for every X.

To see the first, test GK against Y∈ℛ and use FY∈ℛ. For the second, apply Hom(−,Y) for Y∈ℛ. The comparison becomes Hom(X,GFY)→Hom(X,Y) induced by the counit.

Form the smooth proper category 𝒞 of arrows

    Z=(U,V, (u,b): S⁻¹U ⊕ GU → V).

This is the triangular gluing of two copies of 𝒟 along a perfect bimodule. Use the objects

    sX=(X,0),     tX=(0,X),     iX=(X,S⁻¹X ⊕ GX,id),
    L_X=(X,S⁻¹X,(1,0)).

The letter t as a functor denotes the target inclusion. The source and target evaluations are represented covariantly by i and t respectively. For two arrows the mapping complex is the fibre of the difference of the two composites. For a source (U,V,h) and target (U′,V′,h′), writing M=S⁻¹⊕G, this is the map

    Hom(U,U′) ⊕ Hom(V,V′) → Hom(MU,V′),
                 (a,c) ↦ h′ M(a) − c h.

This follows by writing the source as the cone of t(MU)→iU⊕tV with components the standard inclusion and −h. Eliminating identity components gives

    Hom(L_X,Z) = fib[Hom(X,U) → Hom(GX,V)],
    Hom(Z,L_X) = fib[Hom(V,S⁻¹X) → Hom(GU,S⁻¹X)].

The first map applies G and then b, the second precomposes with b.

Set 𝒰=thick(L_A,s(SP)). It contains all L_X and tK by the triangle t(S⁻¹X)→L_X→sX. It has a silting generator L_A ⊕ s(SP)[r]. Indeed the term Hom(A,SP)[r] is connective for large r. With r fixed, shift G sufficiently far in the negative direction to make both Hom(GA,S⁻¹A)[−1] and Hom(G((SP)[r]),S⁻¹A)[−1] connective. These are the extra self term and the reverse crossing. The remaining self terms are those of A,P. A shift of G by t here shifts the two mapping complexes just displayed by −t, so one takes t sufficiently negative. The shifted right adjoint still misses Y since ℛ is closed under shifts.

Write Λ for inverse Serre on 𝒞, so Hom(ΛW,Z)=D Hom(Z,W). We claim Λ𝒰⊂𝒰. First Λ s(SP)=iP by adjunction. This object belongs to 𝒰 by the triangle t(GP)→iP→L_P. Next put X′=S⁻²X. Dualizing the second mapping formula gives

    Λ L_X = fib[tX′ → i(HX′)],

where the map is the unit X′→GHX′ in the second target component. Indeed applying Hom(−,Z) to this fibre gives the cone of Hom(HX′,U)→Hom(X′,V), with map induced by the unit and b. It is the required dual. The map of the fibre formula factors through t(GHX′). The cone of the first factor is in tK and the cone of the second is L_{HX′}. This proves the claim.

Now choose Y∈ℛ outside Fℛ. The witness is

    Z=(Y,GY,(0,1)).

It belongs to ⊥𝒰 by the second mapping formula and Hom(Y,SP)=D Hom(P,Y)=0. If it belonged to 𝒰^⊥, testing tK would give GY∈ℛ. Testing every L_X in the first formula would give Hom(X,Y)≃Hom(GX,GY) via G, hence Y≃FGY by the unit. This contradicts the choice of Y. Thus

    Z ∈ ⊥𝒰,            Z ∉ 𝒰^⊥.                                      (1)

In particular Λ𝒰 is properly contained in 𝒰. Indeed Hom(ΛX,Z)=D Hom(Z,X) for X∈𝒰, so equality would force both orthogonals to agree.

### Reaching an ordinary algebra with the same witness

Suppose now that 𝒰=thick(u) in a smooth proper ambient category 𝒞 with inverse Serre Λ. Assume u has no positive self-maps, Λ𝒰⊂𝒰 and (1) holds. Put (x,y)ⁱ=Hom(x,y[i]) in the homotopy category. We will reduce the depth d of (u,u)⁎, the largest d with (u,u)^(−d) nonzero, preserving these conditions.

For d>0 adjoin one exceptional object v to 𝒞 with

    Hom(X,v)=0,            Hom(v,X)=Hom(Λu,X)=D Hom(X,u)

for X old. This gluing is smooth proper since the displayed module is representable. Enlarge 𝒰 by v. The witness Z is unchanged, since both new crossings with Z vanish by (1). For inverse Serre stability in the enlarged ambient, put v′=fib(v→Λu), using the identity. Then Hom(v′,X)=0 for X old and Hom(v′,v)=k. In particular v′ is exceptional and together with the old category generates the enlarged one. For any Y left orthogonal to the old category the map Y→D Hom(Y,v′)⊗v′ corresponding to the identity on Hom(Y,v′) has cone left orthogonal to both v′ and all old objects. Its cone is zero. Hence the left orthogonal of the old category is thick(v′). The new inverse Serre of an old X∈𝒰 represents on old arguments the same functor as ΛX. The map to ΛX given by this identification has cone left orthogonal to the old category by Yoneda. The new inverse Serre of v is itself left orthogonal to the old category. Hence the enlarged subcategory is again inverse Serre stable, since it contains v′.

To see the degree change take w=v[1−d], m=dim (u,u)^(−d) and the triangle

    u → W → wᵐ → u[1]

with the last map a basis of (w,u)¹=D(u,u)^(−d). This is the left-hand version of the shifted universal extension, extending [Tang, §6](https://hexagonmath.org/2610.00397v3) from depth one. The pair W,w generates the enlarged subcategory. We have

    (u,W)⁎=(u,u)⁎,       (W,w)⁎=kᵐ in degree zero,
    (w,W)ⁱ=(w,u)ⁱ=D(u,u)^(1−d−i) for i≤0,       (w,W)ⁱ=0 for i>0.

For the last calculation the connecting map kᵐ→(w,u)¹ is the chosen basis isomorphism. In the exact sequence

    (w,W)ⁱᵐ → (W,W)ⁱ → (u,u)ⁱ → (w,W)^(i+1)ᵐ

the rightmost map at i=−d is injective. Under the displayed identifications its entries are precomposition with the basis elements. Evaluation on 1ᵤ gives their pairings with (u,u)^(−d), up to the common shift sign. The leftmost group vanishes there. These formulas put the self-maps of W⊕w in [1−d,0], as required.

After at most d steps let T be the resulting generator with self-maps only in degree zero. Put R=End(T)ᵒᵖ. It is ordinary and finite-dimensional. The dg endomorphism algebra of T has cohomology only in degree zero, hence is quasi-isomorphic to End(T) by truncation. Yoneda on the thick category generated by T gives perfect **left** R-modules with this choice of opposite. Restriction of the ambient inverse Serre is a left Serre functor. Its image is proper by (1), so there is no right Serre functor, since both would be inverse equivalences.

On perfect left modules a right Serre functor exists exactly when the left module DR is perfect, as the dual of Hom(R,−) is represented in the derived category by DR. A perfect representative must agree with it by testing the Yoneda comparison at shifts of R, and conversely representability extends from R by triangles and summands. Taking opposites by projective duality gives the left Serre test with the right module DR. Thus

    id(_R R) = pd(DR_R) < ∞,           id(R_R) = pd(_R DR) = ∞.

Indeed dualizing finite projective resolutions gives injective resolutions on the other side, and conversely for finite injective dimension one may use the finite-dimensional terms of a minimal injective resolution. This proves the target.

## Sources of the argument

This handoff assembles the proof in the local research records dated 12 December 2026. The arguments above use the stated background in dg categories. No result specific to a different conjecture or a choice of characteristic is assumed. The following source pointers are for provenance. The file can be read independently of them.

* The [17-vertex construction](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-12-191727-one-auxiliary-slot-for-all-intervals-of-a-17-vertex-presentation.md) uses a single auxiliary slot in the [matrix presentation](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-12-185252-a-presentation-with-21-vertices-and-relations-of-lengths-at-most-eight.md). The [reduced diagonal](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-12-182446-a-single-reduced-diagonal-proves-the-transfer.md) and the [elimination with prescribed paths](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-12-175722-one-coordinate-paths-suffice-for-the-two-extra-degrees.md) supply the endofunctor of the smooth dg algebra.
* The [two localizations](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-12-182911-two-localizations-of-the-same-three-layers.md) and the [two arguments by triangles](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-12-185953-two-finite-arguments-for-the-graph-on-the-three-layers.md) give the finite adjunction including its counit.
* The [strictness and realization argument](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-12-181653-one-omitted-object-gives-strictness-through-passage-to-an-ordinary-algebra.md) uses the arrow construction of Codex subagent graded_source from [the earlier signed example](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-08-144409-one-perfect-dual-of-a-proper-dg-algebra-from-the-signed-localization.md#arrow-category-and-its-four-tests) and the [amplitude reduction](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-04-233749-preserving-both-dual-perfection-tests-from-a-proper-connective-dg-algebra.md) extending Tang’s construction. The computations needed here are given in Part 5.
