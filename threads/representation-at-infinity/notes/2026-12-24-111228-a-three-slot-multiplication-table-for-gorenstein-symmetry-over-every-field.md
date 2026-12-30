# A multiplication table for an exact self-embedding in every characteristic

Date: 2026-12-24T11:12:28+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

This is an application of [rigid cycle labels](2026-12-24-105922-rigid-labels-and-arbitrary-matrices-in-every-characteristic.md)
to the construction of an ordinary algebra of finite left and
infinite right injective dimension. All inputs from the Gorenstein
symmetry thread used below have status proved/agent. We use the
[three-slot multiplication construction](../../gorenstein-symmetry-counterexample/notes/2026-12-20-195644-reading-the-multiplication-table-with-three-tensor-factors.md),
including its argument with second extensions. We replace the
rigid system there and explain the order of every choice that
depends on the replacement. The exact embedding is obtained
before any counterexample is used.

## 1. Result

Over **every field** there is a split directed finite-dimensional
algebra A and a fully faithful exact self-embedding F of A-mod,
preserving first extensions, with these properties.

* The multiplicity matrix is strictly positive unimodular of
  size greater than one.
* For each X,Y the dimensions of Ext²(FⁱX,FⁱY) are bounded in i.
  In particular second extensions in the union along F are
  finite dimensional.
* The image has the finite recognition tests and F admits the
  [single-arrow readings](../../gorenstein-symmetry-counterexample/notes/2026-12-20-200605-a-change-of-basis-replaces-the-paths-that-read-themselves.md)
  needed for the [lifting theorem](../../gorenstein-symmetry-counterexample/notes/2026-12-16-194933-what-the-identities-among-relations-have-to-prove.md).

Here the **same** integral equations on the line and the **same**
multiplicity matrix work in all characteristics. The incidence
coefficients outside the line use one rational choice reduced
away from finitely many primes, and separate prime-field choices
at those primes. Inside the construction only three slots for
the spaces of morphisms of the line category are needed.

Consequently the lifting and finite realization in the cited
theorem give an ordinary finite-dimensional algebra with the
indicated asymmetry over every field. The existence conclusion
over every field was already known in this repository by a
different construction. This application explains how the same
comparison of two orders on a cycle as in the
[one-sided orbit construction](2026-12-24-104543-an-asymmetric-construction-from-reading-a-cycle-in-two-orders.md) can supply the
missing rigidity for the three-slot argument.

## 2. Input to the multiplication construction

Here are the precise properties of the new matrix system. On a
fixed number of tensor factors use §§2–4 of the cycle labels note
for the prescribed prime-field matrices on subproducts. Use
integer numerator and denominator in all cases, allowing denominator
one. In addition to the subproduct assertion there, every auxiliary
factor has a backward shift through **all** its coordinates and
the corresponding forward shift and first projection, given by
fixed words and sums.

Indeed on a list U_q write e for its root projection, W for the
sum of the cycles and s,t for the next and previous root maps,
zero off the roots. In order of increasing cycle length and then
in cycle order starting at the root, use

    L = (1−e+s) W,       E = W⁻¹ (1−e+t),       P = e−st.

L moves to the next state or, from the last state, to the next
root. It kills the last state of the last cycle. E moves one
place back, with E P=0. This includes the singleton list. On
a single active factor the formulas use s=t=0. Put binary
definitions of these matrices among the short laws.

For factors of size m fixed before writing the line laws, take
all their elementary units, with multiplication and sum, in
place of the generators of a single cycle. This convention has
the following effects.

1. The rigidity calculation starts by conjugating away their
   variations, choosing bases in the first summands and using
   the first columns of units to transport them. The variations
   on the other factors commute with these units. The bounded
   constructions for the prescribed tables use only the shifts
   and first projection on an active factor. Take those by sums
   of the indicated units here.
2. All swaps between unrestricted factors use intertwining and
   normalization on the joint first input, including swaps with
   the root part of a list when forming an integer table. The
   two shifts on each side and that one input already determine
   the operator, also for rectangular errors on multiplicities.
   Squaring a swap is never used to kill its variation.
3. In calculating a table on some of the active factors keep
   the entire calculation supported there and on the auxiliary
   factors. Include commutations with the other full generating
   systems. A resulting table supported on the active factors
   alone commutes with all auxiliary generators. Thus among the
   constants off any of the three slots we have a rigid generating
   system there, including the full auxiliary systems, and the
   computations for all matrices needed off that slot. The same
   holds for the constants on the full space.

The latter statement uses supports assigned in the presentation.
An intermediate involving a slot is always allowed to keep that
slot in its support. All displayed constructions can use equations
of degree at most two by naming intermediate results.

## 3. The self-embedding and the order of choices

Use the [five levels and the incidence laws](../../gorenstein-symmetry-counterexample/notes/2026-12-20-193501-orthogonal-projections-onto-relation-spaces-in-a-complex-counterexample.md#1-the-spaces).
The vertices are p, o, the line 0,…,D, q and t. If X is the
sum of the old vertex spaces then at v take

    (H_v ⊗ X) ⊕ X_v,          H_v=H on the line and k elsewhere,

omitting the extra X_v at p. Use all the increasing-level
units preserving the old labels and their product laws, forming
K. Use W=(kᵐ)^{⊗3} for the space of letters at each step (this
W is unrelated to the cycle operator). For an interval I let A_I
be the space of words modulo line relations and their multiples.
Name the dual multiplications

    Δ_{I,J}: A_{IJ}* → A_I* ⊗ A_J*

for consecutive intervals. Use three active slots V=W⊗B for
these spaces, two spare W factors, and the auxiliary lists of
§2, forming H. One dimension of B is singled out for the
one-step space W. Use coordinate subspaces of V separately for
all the other spaces. Use the projection, permutation, support,
coassociativity, disjoint commutation and variable laws of
[§2 of the multiplication construction](../../gorenstein-symmetry-counterexample/notes/2026-12-20-195644-reading-the-multiplication-table-with-three-tensor-factors.md#2-the-ordinary-input).
In particular the variables G_I are columns on a slot with
their old endpoint labels and prescribed output projection.
For distinct slots a,b the product laws are

    G_J^b G_I^a = Δ_{I,J}^{ab} G_{IJ}^a P_b,

where P_b is first projection on slot b. Use the scalar variables
for old units, rows and columns for the families indexed by H,
and the old incidence and product tests as there. An unused
letter has value zero by incidence, with literal zero in the
corresponding old test.

For the single-arrow readings at 0→1, transpose the outgoing
columns and the step columns on the tensor coordinates one
factor at a time. For a column C with first input on a factor,
use a new variable Y defined by

    Y=C+E Y E.

Then P Y is the desired row. In fact
Y=∑_{j≥0} Eʲ C Eʲ, a finite sum, and entry j of the row is
the old entry j of the column. The linear operator on Y here
has inverse the same finite sum of translates on errors. This
is valid for every factor by §2. Define each of these variables
by a long law, using a product of three letters if needed.
Each definition has zero residual error after varying its own
letter. For rows already given use them directly. The desired
output positions can all differ only on m-dimensional factors.
These definitions give the [two kinds of entries](../../gorenstein-symmetry-counterexample/notes/2026-12-20-200605-a-change-of-basis-replaces-the-paths-that-read-themselves.md#the-ordinary-presentations)
with a bounded number of spare positions for fixed D.

Here is the order of choices. It matters because the table is
the table of a category whose laws mention the table itself.

* Use lengths 2 and 64. Choose D large enough for the bounded
  deductions in §4, then m large. Use a **shared** pair of
  input and output lists per active factor, and a single shared
  count list. In particular the number of tensor factors does
  not grow with D. The list sizes for B and the count are not
  needed yet. Use the names of the support projections and
  tables, with their fixed calculations. The number of such
  calculations is bounded in terms of D.
* For the short constant compatibility keep the
  [short-row calculation](../../gorenstein-symmetry-counterexample/notes/2026-12-20-195644-reading-the-multiplication-table-with-three-tensor-factors.md#3-a-short-compatibility-and-the-order-of-construction).
  Namely Q will have the short constant laws as rows on W⊗W,
  including constant slides. Impose QΔ=0 on steps. Define Q by
  signed zero-one masks on the two W and two spare W factors
  with elementary insertion, summation, interchange and
  restoration of the spare identities. The masks here commute
  with the individual elementary diagonals and are idempotent,
  with full commutation outside. This calculation uses **only**
  the m-dimensional factors. It is separate from the arbitrary
  table calculation using lists. Include all definitions in
  the short laws. At this stage use no entries of Q or Δ.
* There are O_D(m²) named letters and O_D(m⁴) short laws
  besides slides. Indeed the new fixed computations each cost
  O_D(1) apart from elementary units and sums, and binary names
  for elementary interchanges cost O(m²). Even pairwise
  commutations fit the indicated bound. Use binary sums and
  products with bounded integer coefficients in each short law.
  The names fit in m³ and the rows fit in m⁶ including slides.
  Give every short constant law a row. In the **long** laws
  specify each mask of Q by the sum of its selected elementary
  diagonals on twelve m-factors. A bounded number of signed
  masks suffices for the bounded coefficients. These and all
  the other long laws are now fixed over ℤ.
* Compute each space A_I first over ℚ and over the prime fields.
  There are only finitely many integer word matrices giving
  the spans of relations and their multiples, including all
  intervals. Over ℚ choose word bases of the quotients, using
  the letters for length one. Outside finitely many primes the
  same bases work with the same rational reductions of every
  word, by the nonzero pivot minors and the vanishing higher
  minors. Hence all Δ, in dual bases, reduce from those matrices.
  At the exceptional primes choose bases anew. This uses no
  incidence equations.
* Choose **one** size for B large enough for all the tables.
  The projections and the supported Δ on the three slots are
  now concrete. Take common list sizes large enough to supply
  all their entries. For the rational choice use integer tables
  with a common denominator and reduce the identical construction
  wherever that denominator is invertible and the word bases
  persist. For the finitely many remaining choices take integer
  representatives with denominator one. The same count length
  can be used throughout. All the other masks of the rigid
  system are free to take the required zero-one values in each
  choice. Evaluate the constants and only now impose their
  exterior incidence coefficients. Extension from the prime
  field preserves the bases and the calculations.

In particular the dimensions of the summands defining F stay the
same. The claim about its multiplicity matrix follows by subtracting
multiples of the first row from all other rows.

## 4. Why this gives the required homological bounds

We spell out the use of rigidity in the known argument to specify
the scope of the replacement. Restricted to K, the displayed
diagrams have the maps of old labelled vector spaces and no
first or second extensions between them. The proof by contracting
five levels uses only split surjections. Incidence fixes constants
on these diagrams and slides identify the placements of each
variable. The commutations make the scalar variables scalar on H
and the G_I columns scalar off their slot. Products of columns
impose exactly the old line laws, since the images of Δ are dual
to multiplication. The other tests impose precisely the K and
incidence relations on the encoded arrows. This proves the image
description by restriction to K, full faithfulness and preservation
of first extensions, as in the cited construction. The functor
is exact by the formula on vertex spaces.

Use the old [space of assignments to relations](../../gorenstein-symmetry-counterexample/notes/2026-12-20-193501-orthogonal-projections-onto-relation-spaces-in-a-complex-counterexample.md#4-second-extensions)
modulo variations of arrows, denoted by E(X,Y) in that proof.
It contains Ext²(X,Y). The same K and incidence normalization
kills the errors on K, incidence, slides and short constant
laws. For each scalar or column variable commute it through the
short laws for the uniform constants on the complementary
factors. Its commutation errors satisfy the linearized laws.
By §2 these variations are simultaneous conjugations on those
factors with the others as multiplicities. Varying the variable
itself removes them. The same argument includes the Q masks
when in this complement, since their variations with fixed
units are diagonal there and vanish by idempotence.
Projection supports and ordered definitions are then normalized
as in the multiplication proof, using also the transpose
calculation in §3.

For each Q mask the error of the long expansion commutes with
all the indicated elementary diagonals. On a diagonal block
it satisfies Z=2aZ, a=0 or 1, by idempotence on both sides.
So it vanishes, also in characteristic two. Each short constant
row r can now be read in QΔ=0 with zero error. This proves
the needed rΔ=0 with zero error.

We are exactly in the situation of the [cocycle argument](../../gorenstein-symmetry-counterexample/notes/2026-12-20-195644-reading-the-multiplication-table-with-three-tensor-factors.md#4-the-second-extension-check).
In brief, the error λ(y,x) in the product of two columns, read
on composable morphisms of the line, satisfies

    Y(z) λ(y,x) + λ(z,yx) = λ(zy,x) + λ(z,y) X(x)

by the two reductions of three columns. Thus adjoining the
old Hom spaces with square zero and twisting multiplication
by λ gives an associative category. Lifting step arrows there
gives values on all old line relations, respecting their
identities. The extra-column and row comparisons follow by
splitting a column product at the end, and comparisons on
common columns use rΔ=0. The resulting map of assignments
modulo variations is injective by the section argument there.
These are additive identities and linear splittings over the
field. No orthogonal projection or division by a characteristic
is involved.

The uniform length bound of that argument is unchanged up to a
fixed constant. The new rigid calculations use only commutation
through one short law at a time. A computed constant has a name
of its own. Neither its calculation nor an expression of arbitrary
matrix units in its generators is expanded to prove rigidity
on the line. The transpose law is normalized on actual matrices.
Only the elementary operations for Q are expanded, on twelve
elementary factors, with sums of bounded word length. Thus D
can indeed be chosen before m and the numerical tables.

It follows that dim E(FX,FY) ≤ dim E(X,Y), proving the bound
by iteration. The union takes the filtered colimit of the
Yoneda groups since extensions and the diagrams comparing
them are finite. Finally, the [recognition tests](../../gorenstein-symmetry-counterexample/notes/2026-12-12-gorenstein-symmetry-simplified-proof.md#recognizing-the-second-image)
use the unchanged outside multiplicities and K. Positivity makes
the image proper, as no old simple can be an image. The two
theorems linked in §1 now apply.

Uniformity here concerns the input to those theorems. We make
no claim about a common free integral form of the final ordinary
algebras, or a small value for their dimensions.
