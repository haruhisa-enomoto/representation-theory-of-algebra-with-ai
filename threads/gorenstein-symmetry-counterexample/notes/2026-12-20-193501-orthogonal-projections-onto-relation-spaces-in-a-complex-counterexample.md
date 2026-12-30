# Orthogonal projections onto relation spaces in a complex counterexample

Date: 2026-12-20T19:35:01+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

Use finite left modules over ℂ, arrows acting covariantly and paths in
composition order. I give a different presentation for the ordinary
input of the Gorenstein symmetry construction. It uses large vector
spaces. The simplification concerns the proof.

In a line with arrow space W at each step the relations on an interval
I span a subspace R_I of the tensor product W^I of the arrow spaces.
Include the relations obtained by multiplication on either side. Use
the standard orthonormal word basis. Let P_I be orthogonal projection
onto R_I. The two rules we need are

    P_I²=P_I,          P_I P_J=P_I     (I⊂J),

where an operator acts by the identity on the remaining positions.
The first rule makes a value assigned to a matrix equation into a
functional on the space of relations. The second makes these functionals
compatible with multiplication. This will handle all dependencies among
line relations without computing them. The issue is that these rules
are themselves among the relations.

**Result.** There is a split directed finite-dimensional ℂ-algebra A
and a proper fully faithful exact self-embedding F of A-mod preserving
first extensions, with positive unimodular multiplicities. For every
pair X,Y the numbers

    dim Ext²_A(F^j X,F^j Y),     j≥0,

are bounded. The embedding admits the finite recognition tests and the
path prescriptions of the [simplified proof](2026-12-12-gorenstein-symmetry-simplified-proof.md).
Thus the [second-extension criterion](2026-12-16-194933-what-the-identities-among-relations-have-to-prove.md)
and finite realization give a complex counterexample. In particular the
projection argument only works with consistent assignments to old line
relations. It does not assume that the projection is injective on raw
lists of values, which can include redundant equations.

## 1. The spaces

Take a sufficiently large s, set W=(ℂ²)^{⊗s}, L=10s and D=s⁴. Use the
five levels

    p < o < {0,...,D} < q < t.

The middle vertices form the line. Write H for the tensor product of
D copies of W and two more copies used as workspace. Call a single
ℂ² a factor and a W a slot. Write 0 for the first basis vector index
in a factor or group of factors. For a family of spaces X_i put X=⊕ X_i.
At each vertex v take

    (F X)_v = (H_v ⊗ X) ⊕ X_v,         H_v=H on the line and ℂ elsewhere,

omitting the second summand at p. Call these the common and extra
summands. The dimension matrix is positive of determinant one by
subtracting multiples of the first row.

Between any two strictly increasing levels take all matrix units
preserving the input label i, with the relations for composition of
every two, including zero products. They act as indicated. Write K
for this category. A K-diagram of this form has as maps to another
such diagram exactly the families of maps of label spaces. First and
second extensions between them vanish. Indeed, write S for the product
of the label fields and V_v for the right S-space in the formula
V_v⊗_S X=(F X)_v. In the relative bar calculation for K the augmented
complex, before pairing against the label spaces, is the tensor product
over S of the five complexes

    ⊕_{v in one level} V_v* ⊗ℂ V_v → S.

Each map is contraction at equal labels, hence onto. A chain of h
vertices gives the h selected factors, in bar degree h−1, with faces
given by contraction. The reduced complex therefore has homology
only in bar degree four. This calculation also applies to arbitrary
label spaces.

The other arrows, one for each basis index of W at every step of the
line, are called letters. One of them is u. Only polynomially many in s
will need names. All unnamed letters are zero constants. A named constant
is a prescribed real matrix on H, with the option of the projections Z_i
onto the labels X_i. Take u=1 on H. Use the following incidence relations.
Every letter kills every incoming extra column and is killed by every
outgoing extra row. For an incoming common column A_h on label i and
a constant c impose

    c A_h = A_{c(i)h},

where the right side is at the next vertex, and c(i) is c on label i.
Use linearity in h. Incoming columns are taken from both earlier
levels, and outgoing rows to both later ones.

On the line use slides yu=uy for every letter and two lists of laws
with u treated as 1. Pad each monomial on the right by u to the stated
length, 2 for short laws and L for long ones. Repeat a law in every
possible position. A slot index in a law refers to H and is independent
of the position at which the law is imposed. Below all short laws apart
from slides involve constants only.

## 2. The variables and what they test

Use the matrix units on the individual factors of H as constants, with
their multiplication, sum and commutation laws. Use also products of
first-coordinate projections on sets of factors as needed, including
the projection e on the first coordinate of H and e_J on the first
coordinates of slots J. Form these by successive binary definitions.
Include idempotence, absorption by the individual factors, and
e_J=e_{J₂} e_{J₁} at every split, so we need never expand a
projection on a long interval. The Z_i
are orthogonal idempotents summing to 1 and commuting with uniform
constants. These are short laws. Uniform constants have specified
supports in the factors. Include commutation on disjoint supports.

The variables will encode the arrows of a representation on the
original X_i, called the old arrows. Use these long laws.

* Each K arrow between outside vertices, or using the extra coordinate
  at a line vertex,
  is encoded by a variable on the old spaces
  acting identically on H. In general for an arrow from v to w this
  means Y=Z_w Y Z_v and commutation with all uniform constants. Here
  v,w are the vertices of the old arrow, regardless of the label of
  the K matrix unit.
* An incoming family A_h from v to a line vertex w uses one row B
  with B=e Z_w B Z_v. Dually an outgoing family uses one column C with
  C=Z_w C Z_v e. One family fixes the outside coordinate and label.
* For a line step a use G_a=Z_a G_a Z_{a−1} e_a
  and commutation with all uniform constants supported off that slot.
  Its column at 0 on the slot therefore consists of the old arrows
  indexed by W. For every nonempty interval J also use G_J, with the
  same endpoint, first-input and commutation rules for its slots.
  Impose G_J=G_{J₂}G_{J₁} for every split into an earlier and later
  part. On the first input the entries are all old words on J.
* We allow additional names defined in order by sums and products of
  these operators. This includes the path construction in §5. A name's
  index as an old arrow can occur in its own defining expression.

Besides these shape and definition laws use the following long tests.

1. Test the K compositions on the encoded arrows. This is ordinary
   matrix multiplication with row or column indices h left free.
   In particular CB tests the whole array of compositions indexed by
   two common coordinates. The identity matrix on H accounts for a
   Kronecker delta.
2. Test the incidence relations. For the extra column and row a°,b
   these are G_a a°=0 and b G_a=0, with the appropriate endpoints.
   Write g_a(y)=|0⟩⟨y|_a G_a, the matrix unit on slot a being a word
   of s factor units. For constant c the test on a common column is

       g_a(c) B_prev = B_next c(i).

   Here i is the label of the K family. Use 0 or 1 for a label
   projection as appropriate.
3. For each interval I of length at least two impose

       P_I G_I=0.

   Take P_I as one constant letter. We describe its short laws next.

On the indicated K-diagrams the incidence equations fix constants and
isolate the common parts. Slides identify all placements of a variable.
The remaining data before the tests are exactly the old arrow matrices,
since commuting with all matrix units on a set of factors forces the
identity on those factors. Test 3 is exactly the old line relations,
since all coefficients are real and P_I has row space R_I. All old
arrows can be read from the variables and the maps intertwining them
are precisely old representation maps. This proves full faithfulness
and characterizes the image by restriction to K, also on infinite
modules. It gives exactness and preservation of Ext¹ since the K
diagrams are closed under extensions. It remains to construct the
constants and control Ext².

## 3. Defining the projections

For h=2,L write Q_h for the matrix with the line laws of that length
as rows, one per row of W², zero elsewhere. Slides count as short.
Regard Q_h as a square matrix on h slots using only the first output
coordinates on slots after the first two. At every interval I of h
slots use copies Q_I and Q_Iᵗ. At every interval J of length ≥2 form

    D_J = ∑_{I⊆J, |I|=2,L} Q_Iᵗ Q_I.

Its image is R_J by positive definiteness. Introduce P_J and an inverse
letter for D_J+1−P_J. Impose as short laws

    P_J²=P_J,   P_J D_J=D_J P_J=D_J,   (D_J+1−P_J) invertible,

using both inverse equations. These equations specify the orthogonal
projection. Include P_I P_J=P_I for nested intervals and Q_I P_I=Q_I.
Every operation can use fresh intermediate names and binary definitions.

Here are details ensuring these instructions are finite and consistent.
No entry of a matrix Q is needed to write any of the preceding laws.
To supply Q use two diagonal zero-one matrices on its h input slots
and the two workspace slots, the positive and negative masks of its
entries. Require of each mask only idempotence, commutation with
individual diagonal units and commutation off its support, besides
the general constant rules. Recover Q by the following binary
operations on constants.

* On a first workspace vector insert the sum of all row indices and
  apply the difference of the two masks.
* Sum away the h input indices to the first vector and swap the first
  two input slots with the workspace. This gives Q tensored with the
  first-coordinate projection on the workspace.
* Change that projection to the identity one factor at a time, by
  Z ↦ ∑ᵢ E_{i0} Z E_{0i} on the factor.

Insertion, summation and interchange are products of the corresponding
one-factor operations (a swap uses a pair). Use the transposed
expressions for Qᵗ. All operations take polynomially many names in s.
Their definitions use only the elementary units, the masks and
previous names, in sums of words of length at most two. No numerical
entry of the masks occurs in these short definitions.

Fix all names and all short laws first. For the masks used for h=2
only, add the following **long** law per mask. Express it as the sum
of the diagonal matrix units at its selected indices. Each such unit
is a word of length 4s on the four slots. This fixes all long laws.
Now read off the masks for h=L. Finally evaluate all constants and
insert their values in the outside incidence equations. Those entries
are never needed as numbers in a line law.

For size, the named letters, their supports, the constant operations,
the auxiliary paths in §5 and all lists except the tests on individual
letters use polynomially many names and equations in s. The slides,
tests on constants and commutations even with unnamed zero constants
use at most 2^s times a polynomial in s, less than 2^{2s} for large s.
Use yu=0 for each unused tag y. All line coefficients can be kept
in {0,1,−1}, with distinct names in binary definitions and no repeated
word in a diagonal expansion. One can equally use a fixed number of
signed masks for bounded integer coefficients. Thus the choice of s
precedes all numerical tables.

## 4. Second extensions

Here is the calculation with relations. For two modules X,Y assign
to each displayed relation r:v→w a map X_v→Y_w. The value on arb
is Y(a) times the assignment times X(b). Impose consistency on a
list of identities among these expressions in the **free** path
category and divide out the variations obtained by varying the arrows
by maps from X to Y, using the product rule. Call the result E(X,Y).
Ordinary Ext² injects into it, since imposing all identities gives
Ext² by the conormal sequence for a free path algebra. In detail,
for relation ideal I in the free algebra B the first diagonal terms
after the arrows use I/I². A consistent assignment gives a B-bimodule
map I→Homℂ(X,Y), automatically zero on I². Applying Hom to the
conormal sequence gives the stated description.

Use the following list.

* Take all line identities, and associativity for products of three
  K units.
* Compare the incidence laws after extending the outside end by one
  K unit, with first composing the units. Include zero products. At
  an outgoing extra row followed backwards by a letter and an incoming
  column, compare the two reductions if the input is extra or the
  letter constant.
* Compare each line law on an incoming extra column or under an
  outgoing extra row with killing the end letter. For a short law
  on constants compare it also on each incoming common column with
  acting twice on that column.

We show dim E(FX,FY) ≤ dim E(X,Y). Fix an assignment upstairs.

**Normalization.** Kill values on K by the bar calculation. Kill
values on incidence by varying each letter. Indeed precomposing a
column at o by the units p→o shows its value is zero on unselected
inputs and agrees on its chosen input with the value at p. This
also forces unwanted inputs at p to vanish. Thus the prescribed
values specify one variation on the indicated columns. Dually the
same holds for the rows by q→t. The overlap identities give agreement.
Values on line laws now have only common parts and the short constant
laws have zero value. Vary successive copies of every variable to kill
the remaining slides. These variations on common parts are successive
differences and preserve incidence.

Henceforth write u=1. A law has the same value at all placements by
sliding u past it. Two deductions of the same polynomial give the same
value if the largest word length, charging each law its padded length
plus both contexts, is at most D. Indeed pad on the right, slide u,
and use the line identities. In particular laws of zero value can be
used for rewriting with zero error.

We detail why all shape and definition laws can be normalized to zero.
For a variable Y commuting with the constants on some unused factors
the errors in these commutations are a derivation on the elementary
matrix algebra there. Commute Y through each of its defining laws to
obtain the Leibniz rule and the relations. Every derivation on a full
matrix algebra into a bimodule is inner (use the matrix units, or
average over the unitary group). Thus one variation of Y removes
these errors. They vanish on all other required constants as well.

* For a mask Z the error commutes with the diagonal units on its
  support and equals Z times the error plus the error times Z.
  On any diagonal block this gives V=2εV for ε=0 or 1.
* Binary definitions propagate vanishing. For P=P_J the error V
  satisfies D_J V=V D_J=0 and V=PV+VP. Since D_J is invertible on
  the image of P, this gives V=0. The inverse equations dispose of
  the inverse letter.

In these arguments the variable commutes with every intermediate
constant needed on those factors. The slot supports used for Q_I
can include the workspace throughout, as G_J always commutes with
workspace operators. Label projections just select the same endpoint
on both sides, by the support laws below. Equivalently first normalize
the endpoint laws and work within the selected input and output
labels, using only uniform constants for this derivation.

For clarity, a support equation Y=P Y R for projections has error V
with P V R=0, by applying the projections again. Subtract the variation
V. If a commutation has already been normalized, the error commutes
with the same units whenever the supports commute with them. One
can use a single pair of projections for each support, multiplying
label and first-input projections in the equation itself. This argument
first sets the support and commutations of the individual variables.
For G_J of length >1 kill the value on one split by varying G_J.
All splits then have zero value by refining two cuts to three parts
and induction. The support and commutations follow from the splits.
Kill errors in all remaining ordered definitions successively.

Finally the long expansion of a short mask Z as a diagonal sum T has
zero error. The error commutes with every diagonal unit there. Both
Z and T are idempotent by short laws, so Z²−T²=Z(Z−T)+(Z−T)T
gives the same diagonal calculation. This needs no expansion of a
long mask.

**Restriction to old relations.** Write Λ_J for the remaining error
on P_J G_J. It has the endpoint and first-input supports of G_J,
is unchanged by P_J on the left, and is scalar on unused factors.
For the workspace in this last assertion include short commutations
of P_J with its factor units, valid because P_J acts on J alone.
These assertions follow by applying the projections or commuting
one unit through the expression. Read its first input. It defines a
linear map from R_J to maps between the old endpoint spaces, using
the word basis and ordinary transpose. For I⊆J, with earlier and
later remainders J₋,J₊, the two reductions of P_I P_J G_J give

    P_I Λ_J = G_{J₊} Λ_I G_{J₋}.

This says exactly that extending an old relation by words on the two
sides extends its value by the actions of those words. Thus **all**
old line identities hold. Conversely all Λ_J are determined by the
values read on the old displayed relations, since their multiples
span R_J.

Read the K and incidence tests entry by entry. The errors have the
same free indices as the old relations, by their supports and the
commutations just normalized. In particular the three possible
K products with a common index have one free row, one free column
or the full array CB. For the incidence g_a(c) B_prev use the first
slot output of g_a(c) and move all other first projections to B_prev.
For the extra tests, the value has first input on slot a and
commutes off that slot. Its single column records one value per letter.
Here are the checks on the remaining old identities.

* K triples and incidences next to units are the two reductions of
  the corresponding products of encoded matrices. A scalar passes
  through each constant with zero error. In particular in a product
  b g_a(c) B_prev the factor |0⟩⟨c| can pass b. The reductions are
  then the extra-row test and the test on B_prev followed by b B_next.
* On an incoming extra column, P_J G_J vanishes also by splitting
  off the first step and using the extra-column test. Reading a row
  from R_J gives exactly the required comparison. On an outgoing
  extra row commute the row past P_J and split off the last step.
* Let r be any short constant law at two steps I, regarded as a row.
  We can use r P_I=r with zero error, where the row means the map
  to the first coordinate. Indeed select this row in Q_I P_I=Q_I
  and expand Q_I by the binary definitions and the **short** mask
  expansions. Matrix-unit multiplication gives the stated row.
  Apply it on G_I B_prev. The other reduction splits G_I and applies
  the two incidence tests on B successively. It gives B_next times
  the actual short law on that label, hence zero. This compares the
  two old assignments including the terms coming from the two
  incidences.

All the deductions are within the line. To specify the length
margin, each use of an equation for a named constant costs two,
each variable law costs L. Only a single commutation, two cuts,
or the end tests on at most two successive steps are used at once.
The split induction uses the already normalized laws, without
expanding a long interval. In selecting r the only full expansions
are on 4s factors. One can write the insertion, projection and
swap as products of at most 4s one- or two-factor operations each,
and the workspace trace adds 4s unit letters in each monomial.
Expanding the diagonal sum uses 4s more. Reordering units does
not increase length. Thus all costs are O(s), less than D for
large s. The derivation argument checks only the defining laws
of the units. Its implementer uses actual matrices, not line words.

We have read an old assignment satisfying the same list. If this
assignment is a variation, vary the encoded old arrows by precisely
that variation, differentiating all definitions. This changes no
normalized law, and changes the remaining values by the encoded
ones, including P_J times the variations of the words on J. Thus
the upstairs class is zero. Using linear choices of normalization
gives the dimension inequality. Iteration proves the bound.

## 5. Finishing with the existing lifting theorem

For specificity here are the auxiliary definitions used in §2. They
implement [the two path prescriptions](2026-12-12-gorenstein-symmetry-simplified-proof.md#the-paths-needed-in-part-3).
Use c=1 on the line. For a newly defined letter Y the paths Y₁ A_h
using the step 0→1 and columns from p have images the columns h
of Y on the specified input label. The row of these same **old**
paths is g₁(Y) B, using just the index of Y. This is the reason
there is no recursion in defining the variables.

Each family of old arrows can be read as a row of width dim H,
with unused entries zero. Use e times a scalar letter, B, the
transpose of C on the H coordinates, or the transpose of G_a e.
Transpose one factor at a time by Z ↦ ∑ᵢⱼ Eᵢⱼ Z Eᵢⱼ. The entries
on the old spaces are unchanged. Move the row output from 0 to
any one fixed coordinate by a product of factor units. Thus:

* For any old arrow α we have a path q_α from p to c whose image
  has just α at a designated common position.
* For any such row of paths out of p (either incoming units or the
  new q's), put the row in one of sixteen designated positions, and
  in a separate position put g₁(Y)B for the defining letter Y itself
  on old input p. The paths Y₁ A_h now reproduce themselves in the
  separate position and have the prescribed paths in the designated
  one. Use this twice with the two separate positions of the cited
  prescriptions. The fixed pair consisting of the identity at p
  and minus a sum of incoming units is supplied the same way in one
  column. For the identity use e Z_p.

This suffices by linearity, since the coordinate exchange there only
changes which incoming unit is read. Each of the polynomially many
families, including each whole family indexed by H, uses polynomially
many operations in s. The sums in a transpose can be implemented
using binary definitions. The largest selector word has s factors
and all the definitions can use length L.

The [recognition tests](2026-12-12-gorenstein-symmetry-simplified-proof.md#recognizing-the-second-image)
use only K and the outside multiplicities 1,1+δ on labels, which
are unchanged. The extra capacity required at c is available. In the
union under F every Yoneda two-extension is realized at a finite
stage and equivalence is tested there after passing far enough,
since all diagrams involved are finite. Thus §4 gives finiteness of
all second extensions in the union, as required by the criterion.

The resulting R is ordinary and finite-dimensional over ℂ, with
finite left and infinite right regular injective dimension. This
argument replaces the control matrices and the identity verification
in the first part of the simplified proof. It retains the subsequent
lifting and realization steps. It gives no smaller numerical bound
on dim R.
