# Reading the multiplication table with three tensor factors

Date: 2026-12-20T19:56:44+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

This gives another complex example of the ordinary embedding of the
[Gorenstein symmetry construction](2026-12-12-gorenstein-symmetry-simplified-proof.md).
In the [projection construction](2026-12-20-193501-orthogonal-projections-onto-relation-spaces-in-a-complex-counterexample.md) we put a copy of the
alphabet at every step and used a projection for every interval of
words. Here we use the ordinary multiplication table of the category
on the line. Three active copies of a space containing its morphisms suffice.
The only compatibility of different products needed is associativity.
The new ingredient is a way to specify rational matrices of arbitrary
size by a bounded number of equations over ℂ, with no infinitesimal
freedom for a change in the entries.

More precisely use the same conventions and assertion as the
projection construction, with finite left modules, composition
order and covariant arrows. We give replacements for the tensor
space, the tests on line relations and their consistency proof.
We keep the five levels, the external matrix units K, the incidence
relations and the two path prescriptions. All sizes can be chosen
finite. There is no claim of smaller dimension.

## 1. A rigid system of matrices

Here is a useful matrix construction independent of the example.
Consider a tensor product of a fixed number of based spaces. There
is a fixed finite list of matrix letters and equations of degree
at most two with these properties.

* The list works in every choice of dimensions. Its indicated
  representation generates the full matrix algebra.
* After adjoining auxiliary factors, we can include among the
  letters any fixed number of rational matrices on given subsets
  of the factors, extended by identities. Their sizes and entries
  are arbitrary, even chosen **after** writing the equations.
  The list does not prescribe a unique representation.
* Every infinitesimal variation of the indicated representation
  respecting the equations is an infinitesimal conjugation.
  This holds with multiplicities, including errors between
  different multiplicity spaces. It holds also using only the
  original factors in a subset, the auxiliary factors and the
  constructions supported there.

Give each factor the irreducible representation of sl₂ of its
dimension, in a weight basis in which the raising operator E
sends vector j to j−1 and kills vector 0. Use the Lie brackets
and mutual commutations. The weight spaces are distinct and
both shifts between consecutive weights are nonzero, proving
generation. Infinitesimal rigidity here is Whitehead's first
lemma for a direct sum of copies of sl₂. For an elementary check
on one factor conjugate away the off-diagonal blocks of the
variation of the weight operator. Its remaining variation is
constant along the weights by the bracket with E, and zero by
taking the partial trace of the bracket of the two shifts.
The variation of E is supported on its own superdiagonal and
is removed by a block diagonal conjugation. The remaining
variation of the lowering operator is on the opposite diagonal
and commutes with E, hence is zero. The other factors now
vary in the commutant. This proves the assertion successively.
Rectangular errors can be put in the upper right corner on a
direct sum.

From now on the initial letters have zero variation. Add the
first projection P with P²=P, EP=0 and commutation with the
weight operator. Its variation is diagonal in the weights and
idempotence kills it on every block. The same argument works
for **any** diagonal zero-one mask on any set of factors using
all their weight operators, with commutation off the set.
The last projection Q works likewise. The reverse shift S
with ones satisfies ES=1−Q, PS=0. These determine it.
Thus we have insertion of the sum vector from the first
coordinate and summation back to that coordinate by

    (1−S)⁻¹ P,             P (1−E)⁻¹.

All formulas, including inverses, can use binary definitions.
Swapping two identical factors is rigid too. Require intertwining
their generators, commuting with the others and squaring to one.
An error must be the swap times an operator on multiplicities,
and the square equation kills it.

For a rational matrix M take duplicate factors for its output
indices and one arbitrarily large counting factor. On first
auxiliary input insert the sum of all outputs and all counts.
Take the difference of two diagonal masks, and sum out the
input and the count. Swap the output into the original factors.
This gives an arbitrary integer matrix tensored with the first
projection on the auxiliary factors. Indeed one can count
separately for each input and output pair. Demand this equality
on the first auxiliary input of a new letter and require that
it commute with the auxiliary generators. This fixes its variation
on the whole space. For rational entries do this also for a common
positive denominator times the identity and divide. The auxiliaries
may be shared. Require commutation with generators on unused
factors throughout. This proves all the assertions.

Two useful conventions are harmless. Intermediates can have the
support of the whole computation. Identity and zero may be used
as constants. On factors of size m known before the equations
are chosen one may instead use all individual matrix units with
their multiplication and sum laws. Their rigidity is the usual
innerness of derivations on a matrix algebra. It also follows
by choosing a basis of the deformed first summand and moving
it by the first column of units.

## 2. The ordinary input

Use the five levels p, o, the line 0,…,D, q, t and the common
and extra summands of [§1 of the projection construction](2026-12-20-193501-orthogonal-projections-onto-relation-spaces-in-a-complex-counterexample.md#1-the-spaces).
The dimension of the common space H on the line will be specified
below. The K laws and incidence are unchanged. Take the short
length 2, long length 64, D sufficiently large and then m
sufficiently large. The space of letters is W=(ℂᵐ)^{⊗3}. As before
u acts as the identity, the slides yu=uy are short and we pad
laws on the right by u. Give unused letters the zero matrix by
incidence only, with slides and the usual tests on all constants.
Use literal zero on the right of the incidence test for an
unused letter. Use only the named uniform operators for the
commutation laws on variables.
In particular there is **no linear relation** on the old arrows.

For each nonempty interval I let A_I be the vector space of words
on I modulo line relations and their multiples. For I followed by
J, write IJ for the combined interval. The multiplication and
its dual are

    A_J ⊗ A_I ↠ A_IJ,              Δ_{I,J}: A_IJ* ↪ A_I* ⊗ A_J*,

putting the earlier index first on the right. All these spaces
have rational bases since the internal line laws will have
integer coefficients. Use the dual letter basis for length one.

Choose a common space V=W⊗B large enough to contain each A_I*
as a coordinate subspace separately, with W⊗0 for length one.
Use three copies of V and add the auxiliary factors of §1 and
two more copies of W to form H. Use elementary units on each
m-dimensional factor. Give names to the following constants by
§1. Include the corresponding projection and support identities
as short laws, using binary definitions for longer products.

* The projections onto A_I* on any slot, the first projections
  on slots and all their products required below.
* The permutations of the three slots, intertwining the single
  factor generators.
* Each Δ_{I,J} on any two distinct slots a,b. Use the first
  coordinate of b for its input, extending by zero on the
  complementary inputs. Include its indicated input and output
  supports as equations.

Use the product of the first elementary projections and the first
projection on B for the first vector of a slot. For a
singleton use the projection on the first coordinate of B alone
for the output space. Impose the permutation, relabelling and disjoint commutation
equations and the coassociativity equations as short laws.
For instance on distinct slots a,b,c require

    Δ_{I,J}^{ab} Δ_{IJ,K}^{ac} = Δ_{J,K}^{bc} Δ_{I,JK}^{ab}.

All instructions so far require just the *names* of the
multiplications. The same is true of the following long laws.
Keep the label projections, the scalar, row and column variables
encoding K and the K and incidence tests of the projection
construction. Use these new line variables.

* Use a column G_I on a slot for each nonempty interval I. Its
  input on that slot is the first coordinate and its output
  belongs to A_I*. Its label endpoints are those of I. Impose
  these supports for slot one and commutation with the uniform
  constants built off this slot, including the auxiliary
  generators. Define the other two columns by chosen swaps.
  Thus transport to any slot and commutation past a multiplication
  on disjoint slots follow by relabelling. No equivariance of
  intermediate letters in the construction of a matrix is needed.
* For every consecutive I,J and distinct slots a,b use the law

      G_J^b G_I^a = Δ_{I,J}^{ab} G_IJ^a P_b,                         (1)

  where P_b is first projection on b. For each I require G_I
  to kill every encoded incoming extra column at its start,
  and similarly for encoded outgoing extra rows at its end.

Thus a column at the first input is a linear map from A_I into
maps between the old endpoint spaces. The lifts of the individual
letters for incidence use the corresponding coordinates on W.
For example the selector for an individual letter on slot one
uses three elementary units sending its indices to zero, then
the first projection on B. The variables for a step give
arbitrary old arrows before (1). By (1) the
others are forced to give their products. They exist precisely
when the old line laws hold. This proves the same description
of the image on restriction to K, including full faithfulness
and preservation of first extensions.

For the path definitions in [§5](2026-12-20-193501-orthogonal-projections-onto-relation-spaces-in-a-complex-counterexample.md#5-finishing-with-the-existing-lifting-theorem)
the only change needed is transposition on a factor of arbitrary
dimension. For a column C on this factor take the unique solution

    Y = C + E Y E.

The row P Y is the transpose of the column on its vector index.
Indeed its j-th column is P E^j C applied to the first vector.
The linear operator 1−E(−)E is invertible, so this definition
has the same normalization property for errors as an ordered
polynomial definition. Apply this one factor at a time.
All prescribed fixed output positions can use coordinates
differing only on the m-dimensional factors. For transposition
on those factors one can use the sum of elementary-unit products
as in the projection construction.

## 3. A short compatibility and the order of construction

We need one short compatibility with the actual letter names.
On two successive steps a short constant law r, including any
constant slide, must satisfy

    r Δ_{I,J} = 0                                                    (2)

as a row on the two output indices, where I,J are singletons.
We need the deduction of (2) on the line with zero error.
Here is the same two-length device as for short rows in the
projection construction.

Give all short constant laws distinct row numbers in W⊗W.
Use one constant Q on two W factors with these rows and
zero elsewhere. Impose Q Δ_{I,J}^{12}=0 for the indicated
singletons. Supply Q by a bounded number of signed diagonal
masks on the two factors and the two spare W factors of H.
Use insertion, summation and interchange as in §1. Here every
operation other than the masks themselves can use explicit
elementary units. To restore an identity from a first projection
on a spare m-factor use Z ↦ ∑ᵢ E_{i0} Z E_{0i}. Use binary
definitions, introducing letters for partial products as needed.
No counting factor is needed for Q. The coefficients of all
short laws are bounded integers, with a bound independent of
D and m. For example use coefficients of absolute value at
most two, splitting repeated summands if necessary.

There are O_D(m²) names, counting all intermediate letters,
the scalar and row families and the path definitions. Among
the short laws there are O_D(m⁴) besides slides, so m⁶ rows
suffice. In this count each entire family indexed by H is a
single row or column, the number of its outside choices being
bounded in terms of D. The individual m-dimensional elementary
units and their product laws cost O(m²) names and O(m⁴) laws
per pair of factors. A swap of two such factors can be written
as a sum of m² products of two units. Use first the short laws
including all these definitions and the mask commutations and
idempotences, without using any entries of Q. Then in the long
laws express each of its masks as the sum of the indicated
diagonal units, each a word of length twelve. All other long
tests also precede the numerical multiplication table. In
particular they use the **symbols** of its entries as operators,
never individual numbers. Now the line category is fixed.
Take its rational multiplication table, assign the matrices of
§1 and only then write the exterior incidence using their values.

## 4. The second-extension check

Use the same space E(X,Y) of assignments to relations as in
[§4 of the projection construction](2026-12-20-193501-orthogonal-projections-onto-relation-spaces-in-a-complex-counterexample.md#4-second-extensions),
with the same list of identities. This includes all identities
on the line, and the comparisons on common incoming columns for
the short constant laws. We show

    dim E(FX,FY) ≤ dim E(X,Y).

Normalize K, incidence and slides as there. Short constant laws
now have zero error. We may use u=1 within the available length.
Commutation errors of a variable with the disjoint constant
algebra satisfy its infinitesimal equations by commuting the
variable through those equations. By §1 a variation kills them
simultaneously. Apply this to the scalar variables and the G_I,
then normalize projection supports by the identity for applying
a projection twice. The permutation copies are defined using
the chosen swaps. Any two such choices agree with zero error
since their difference is controlled by a permutation on the
unused slots. The long mask expansions have zero error as
well. The difference commutes with the elementary diagonals.
Both the mask and its expansion are idempotents by the short
laws. Thus the error V on a diagonal block satisfies V=2εV
for ε equal to zero or one. Consequently we may expand Q
in elementary units when selecting any one short row, giving
(2) with zero error. Kill the ordered definitions for the
path prescriptions by varying their letters.

The remaining error in (1) is supported on the two output
spaces and both first inputs, and is scalar on all other
factors. This follows by applying the support projections
and by commuting the other generators through (1). Relabelling
gives the same entries in every pair of slots. Write the entries
as λ(y,x):X_i→Y_j for x,y composable old line morphisms
from i to j in total. Write the error in the order product
minus encoded composite. Reducing G_K³ G_J² G_I¹ in the
two orders, coassociativity gives precisely

    Y(z) λ(y,x) + λ(z,yx) = λ(zy,x) + λ(z,y) X(x).                    (3)

Indeed a multiplication on two slots commutes past a column on
the third, and both final terms are the same constant times
the column for IJK. Reading an output coordinate pulls back
a linear functional by the dual multiplication.

For clarity, (3) is exactly what is needed to read **all**
line identities. Adjoin to the old line category the square-zero
spaces Homℂ(X_i,Y_j), with composition

    (y,v)(x,u) = (yx, Y(y)u + v X(x) + λ(y,x)).

Set λ to zero on identities. This category is associative by
(3). Lift the old step arrows with second coordinate zero.
Evaluation of any relation in this category assigns its second
coordinate, with automatic consistency on all identities.

For the incidence with extra columns a°, let η(x) be the
entry of the error in G_I a°=0. Splitting a product and
reducing in either order gives

    Y(y) η(x) = η(yx) + λ(y,x) X(a°).

By induction this identifies reduction on the first letter
of a word with evaluation of its square-zero lift followed
by the column, including the error at its composite. On a
line relation the composite is zero. This proves the required
comparison. For an extra row b the equation is
η(y) X(x) = η(yx) + Y(b) λ(y,x), with the row error in place of
the column error. For a short constant law on a common column,
apply the row r to (1) and use (2). The result has value rλ.
Splitting instead and acting on the column with the two
individual letters gives the comparison with the incidence
values. The remaining K products, triples and incidence
comparisons only use individual arrows, exactly as in the
projection construction. Thus we have an assignment in the
same list downstairs.

If the result is a variation, vary the encoded arrows by its
negative, extending to the longer G_I by any choice of maps
on bases and making the induced changes on defined variables.
This changes the values on old line relations by the variation
on the step arrows alone. Indeed in a product the variations
on intermediate composites cancel, and the one on the total
composite is zero for a relation. Now every relation has zero
value downstairs. The square-zero lifts of the arrows therefore
give a section on the line category itself. Write it (x,h(x)).
Varying the columns by h kills λ by the formula for composition
and leaves all step arrows unchanged. The two extra comparisons
then kill all longer η by induction. No error is left upstairs.
Using linear choices proves the dimension inequality.

All the deductions have a uniform length bound before choosing
D. They use the fixed number of factors, commutations through
one short equation, at most three column factors, and expansions
on a fixed number of elementary factors for selecting r. In
these expansions each sum has bounded *word length* regardless
of the number of terms, using the displayed formulas for a
swap and for restoring an identity. The rigidity arguments and
the solution of the transpose equation operate on actual error
matrices. They do not use words of the dimensions of the large
factors. The induction and the square-zero category are applied
only after the coordinate values have been read.

As before, E bounds ordinary second extensions, so the union
under F has finite second extensions. The path prescriptions
and the recognition tests give the ordinary counterexample
over ℂ by the [lifting criterion](2026-12-16-194933-what-the-identities-among-relations-have-to-prove.md).
The new construction uses the Lie algebra and the bar cocycle
in the ordinary input. It retains the two-term elimination
and the subsequent realization.
