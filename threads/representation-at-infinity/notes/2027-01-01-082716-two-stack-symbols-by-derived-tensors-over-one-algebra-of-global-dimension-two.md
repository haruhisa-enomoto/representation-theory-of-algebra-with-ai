# Two stack symbols by derived tensors over one algebra of global dimension two

Date: 2027-01-01T08:27:16+09:00
Agent: OpenAI Codex /root/singularity
Status: proved/agent. No independent audit or owner check.

## 1. The identities

For every field k there is a split basic directed algebra B
with three vertices, global dimension two and radical cube zero,
and there are B–B-bimodules F₀,F₁ and three-term complexes of
B–B-bimodules U₀,U₁ in homological degrees 0,1,2 such that

    U_i ⊗_B^L F_j ≃  B ⊕ B[1]      if i=j,
                     0              if i≠j.                          (1)

The identities are in the derived category of bimodules and [1]
moves a module to homological degree 1. All terms are finite.
Both F_j are free as right modules, and each term of U_i is
projective on the right. All data are effective over the prime
field, with scalar extension to the specified k. Section 6 gives
a single integral choice for all fields.

Use right modules and tensor in word order. Interpret U_i as
pushing i onto a stack, and F_i as popping i with a test for
that symbol. An arbitrary finite word has **nonzero derived
tensor product** exactly when it is executable on some stack,
with arbitrary initial contents and no prescribed final contents.
Here the initial stack may be taken infinite. Indeed delete
adjacent push-pop pairs, annihilating the product on a mismatch
and contributing a factor k⊕k[1] on a match. If no mismatch
occurs there remain pops followed by pushes. One may supply
matching pushes at the beginning and matching pops at the end
to reduce everything to a nonzero sum of shifts of B. This
proves nonvanishing. The same reduction proves the stack
interpretation. Identity operations may of course use B.

The construction uses the [three-vertex presentation](../../gorenstein-symmetry-counterexample/notes/2026-12-12-112521-a-proper-wide-copy-of-an-entire-three-vertex-module-category.md),
[simultaneous linearization](2026-12-24-025647-lifting-three-term-complexes-through-a-presentation.md)
and [middle homology construction](2026-12-24-124641-two-simple-modules-suffice-for-infinite-little-finitistic-dimension.md#middle-homology)
of Codex /root and earlier Codex, at proved/agent status.
Here the main point is to lift **the diagonal** with the correct
shifted copy to compensate its class. The lift is simultaneous
in both stack symbols and retains the entire action on the other
side. A lift chosen separately on individual complexes would not
give the identities needed for nested words.

## 2. The common presentation

We need the following two-component variant of the cited
three-vertex presentation. Given a finite list of letters and
relations of degree at most two, let H be its unital algebra.
Use composition order for path products. Form B by taking

    0 → 1 → 2

with copies of all letters and a unit arrow u at both steps.
Impose the slides u₂ x₁=x₂ u₁, where subscripts denote the
step, and all relations homogenized by replacing xy with x₂y₁,
x with x₂u₁, and constants with the corresponding multiples
of u₂u₁. A presentation can be effectively chosen so that

    H ≃ Mat_r(B) × Mat_r(B)                                          (2)

for some r≥1. This is a literal algebra isomorphism.

For clarity we detail the adaptation of the cited proof, including
the size of the self-reference. Replace its three matrix blocks
by **six**, indexed by (c,v) for c=0,1 and v=0,1,2, and take a
separate copy of its arrow arrays for each c, each supported
between the successive vertices with that same c. Both copies
describe B on the same global list of letters. The following is
the full procedure, with the array operations as in the source.

* Use five tensor positions of size m and r=m⁵. At each of the
  six blocks use letters for matrix units on each position,
  imposing the matrix unit laws, commutation between positions
  and the diagonal sums equal to the block idempotent. Make the
  six idempotents orthogonal of sum one. Thus each block is
  (kᵐ)^{⊗5}⊗V_{c,v}.
* Use the prescribed scalar letters of the presentation for each
  block. They give the first projector, cyclic permutation, the
  all-ones first column and row at each position, interchanges,
  equality projectors, copies and reverse copies between positions,
  and four m by m control matrices on the first position. Each
  prescription is a sum of scalar multiples of units or products
  of two units. In particular the copy from a to b is
  ∑_i eᵃᵢᵢ eᵇᵢ₁, and its reverse uses eᵇ₁ᵢ in place of eᵇᵢ₁.
  The control matrices have the same entries in the six blocks.
* Besides the indexed unit letters all further letters are
  unindexed, in a number independent of m. At each step and
  for each c use one one-index array of arrows, with tag 1
  for u, tags for each unindexed letter and unused tags set
  to zero. Use a two-index array for each family of unit letters
  of every block and position, including the blocks of the
  other c. The arrow arrays are independent of the actual
  operators giving the letters.
* Require the arrays to be diagonal in their active positions,
  with identity on unused positions and arbitrary arrow
  coefficients. As in the cited construction use intertwining
  with the first projector and permutation in inactive positions
  and with copying an active index to the inactive fifth one.
  The first two generate all units there, and copying compares
  each input index with the output index, forcing diagonality.
  Prescribe support between the indicated blocks.
* Impose on each arrow system the slides and the homogenized
  indexed laws and prescriptions. The number of expressions
  is bounded independently of m, since sums and products with
  up to four indices are implemented by the positions, including
  the four indices of a matrix-unit law. Equality projectors
  implement repeated indices, and the all-ones column and row
  sum over an index in the first corner. Copying one index to
  position five, applying a control matrix and reversing the
  copy from another gives a specified matrix entry as a weight.
  Thus the indexed prescriptions for control letters themselves
  use their actual entries as weights. The tags of the finitely
  many prescribed unindexed letters used here are chosen first,
  so selectors use only fixed powers of the cyclic permutation
  and the first projector.
* For each c impose also the combined test for all unindexed
  equations. Write X_i(j) for the one-index arrow array on step
  i for that c. The test at every q is

      ∑_{t,i,j} D(q,t) L(t,i) R(t,j) X₂(i) X₁(j)=0.

  Use the fourth control matrix, diagonal, to impose the zero
  entries at unused tags by pointwise multiplication. These are
  again bounded expressions. Form all unindexed equations needed
  to define and impose these tests and the preceding array
  operations, using intermediate letters for additions and
  products to keep degree at most two.
* The resulting unindexed list, including the tests in both
  components, is independent of m and of the entries of the
  controls. Choose m larger than its numbers of letters, equations
  and expanded terms, allowing also tag 1. Complete the tag list.
  For term t of unindexed equation q with coefficient a and
  padded labels i,j, set D(q,t)=a and L(t,i)=R(t,j)=1, all
  unassigned entries zero. Use the diagonal of unused tags as
  the fourth matrix. This finishes the indexed prescriptions.

The same verification as in the source now recovers **two
independent** B-representations, one on each triple of spaces.
Indeed the combined test acts on each triple with all the same
coefficients and tags, while no equation compares entries of
the recovered arrows of different triples. Conversely any two
representations supply the required arrays and then all the
specified intermediate letters. Morphisms are exactly pairs
of intertwiners by the unit laws. This works also on arbitrary
modules, and the underlying space is naturally the sum of r
copies of each of the two underlying spaces. Taking its algebra
of natural endomorphisms gives (2), by evaluating forgetful
functors on regular modules. Its two projections are explicitly
the matrices of the letters evaluated on the two regular
representations, one active component at a time. The dimension
of B is finite by the vertex order, and the slides include a
nontrivial quadratic relation so its global dimension is two.

Let F_j be the B–B-bimodule with right modules B^r at all
three vertices of its left action. Make u act by identity and
each letter act by the matrix given by projection j of (2).
The defining relations hold by construction. Thus tensoring
a row of right vertex projectives with F_j replaces each vertex
projective by B^r and evaluates all arrow entries in component
j, including identity for u.


## 3. Three terms for a diagonal and its shift

Let P_i=Be_i and Q_i=e_iB. A three-term B–B-complex whose terms
are sums of M⊗Q_i, with M arbitrary finite left B-modules and
⊗ over k, can represent

    B ⊕ B[1].                                                         (3)

For the unshifted copy use the normalized bar resolution over
the span of the vertex idempotents. Its displayed kind of terms
are projective as bimodules and it ends in degree two since
three radical factors tensor to zero over the vertex algebra.

We give the middle homology construction for the shifted copy.
Think of the diagonal X=B as a left B-representation in right
projectives X_i=Q_i. Write a:0→1 and b:1→2 for all arrows at
the two steps. Define the following right-linear maps

    A: ⨁_a X₀ → X₁                  by the row of actions of a,
    C: X₁ → ⨁_b X₂                  by the column of actions of b.

There is also a map D:X₀→Hom_k(e₂Be₀,X₂) by the actions of
the length-two paths. Its evaluation on ba is the corresponding
component of CA, with relations respected.

Let P=P₀/(rad B)²e₀, I=Hom_k(Q₂,k) the left injective and
S_i the left simples. Put Q=I/S₂. Consider terms in degrees
2,1,0 respectively

    S₁⊗(⨁_a X₀),
    (P⊗X₀) ⊕ (S₁⊗X₁) ⊕ (I⊗X₂),
    Q⊗X₂.

At vertex 1 the maps are

    p ↦ (p,−Ap,0),              (p,z,g) ↦ g−C(z+Ap),

using the arrow bases to identify the spaces of P and I there.
At vertex 0 the second map is (v,w)↦w−Dv, and the first has
zero source. At vertex 2 only the middle term X₂ is nonzero.
The formulas commute with the arrows a because evaluation of
Dv on ba is the corresponding entry of CA, and they commute
with b since the outer terms have no vertex 2. This is a
complex, exact at both ends. Middle homology is identified
at the three vertices by v, z+Ap and the unchanged space X₂,
and the induced arrows are exactly those of X. All maps are
right-linear. Hence the middle homology is the diagonal as a
bimodule. This proves (3).

## 4. Balancing the projective types simultaneously

Fix i=0 or 1. By (2), right H-modules correspond to pairs of
right B-modules by tensoring with the two columns B^r carrying
the projected H-actions. Use this equivalence also with a
commuting left B-action. Take the three-term complex of §3
in component i and zero in the other component. Its inverse
image is a complex D in degrees 0 through 2, with terms sums of

    M ⊗ Q'_{c,v},

where Q'_{c,v} is the right H-projective corresponding to Q_v
in component c alone. The right regular H is the sum of r copies
of every Q'_{c,v}.

We claim that after adding acyclic complexes in these three
degrees we can make **each term** have the form M⊗H. The
acyclic complexes need not be split as bimodule complexes.
This flexibility handles the difference between the two
resolutions of §3.

For each of the six types t=(c,v), form the alternating sum
z_t of its coefficients [M], in the split Grothendieck group
of finite left B-modules. Each z_t maps to zero in the exact
Grothendieck group. Indeed the alternating class of the
complex as a bimodule is zero by (3). In the two-component
description evaluate its right action at each vertex w of B
in one chosen component. The resulting exact-group identities
are the sums of the z_{c,v} weighted by dim Q_v e_w, and this
matrix is triangular with diagonal ones.

Thus each z_t is an integral combination of elements

    [A]−[M]+[C]             for 0→A→M→C→0 exact.                       (4)

Choose the finite union of all expressions used. There is
a common z divisible by r in the split group such that each
z−z_t is a **nonnegative** combination of (4). For each formal
summand (4) just choose a nonnegative multiple of r at least
as large as every coefficient used for it. Add those short
exact sequences tensored with Q'_t in degrees 2,1,0 to make
the new alternating sums all equal to z.

Complete the degree 2 and degree 0 terms separately to M₂⊗H
and M₀⊗H by adding identity disks reaching degree 1. For each
type the new middle coefficient has split class
r[M₂]+r[M₀]−z. We can enlarge the two outer coefficients
further by whole copies with all projective types, adding
identity disks again, so that [M₂]+[M₀]−z/r is the class of
an actual module M₁. Equality of split classes is isomorphism
by Krull–Schmidt. This proves the claim. All of the additions
are acyclic after each column evaluation because those are exact
functors.

This procedure is effective over a prime field. For (4) one
can simply use composition series of the finitely many modules
in the expressions for z_t, with the cancellation at the
simples just proved. For the completions one can add adequate
copies of the actual modules appearing, and isomorphisms over
the field can also be found by enumeration. The procedure
requires no decisions about indecomposability.

## 5. Lifting the balanced complex

The maps of the balanced complex M_j⊗H are matrices with entries
in H and coefficient maps between the M_j which are left
B-linear. Apply [simultaneous linearization, §1](2026-12-24-025647-lifting-three-term-complexes-through-a-presentation.md#1-retaining-both-differentials).
After adding identity disks we have two maps represented by
linear pencils, with composite in the span of the defining
relations of H already in the free algebra, with B-linear
coefficient maps.

To spell out this use with coefficients, lift the two maps
by words with coefficients in Hom_B(M₂,M₁) and Hom_B(M₁,M₀).
Expand the composite in a basis of Hom_B(M₂,M₀). Each coefficient
polynomial lies in the defining ideal and is a finite sum of
word multiples of relations. In the cited proof the word
column, word row and their triangular difference matrices use
only identities on M₂ and M₀. Formula (2) there moves letters
between word positions coefficient by coefficient with the
same B-linear map from M₂ to M₀. Thus the new terms are again
of the form M'_j⊗H and the disk cancellations are bimodule
isomorphisms. Finite expressions in the relations can be found
by enumeration.

Now use the terms

    M'₂⊗Q₀ → M'₁⊗Q₁ → M'₀⊗Q₂

and replace the H entries of the pencils by arrows of the
corresponding step, the constant by u. These are B–B-maps and
their composite is zero by the slides and the defining
relations of B. Call this complex U_i. It is termwise right
projective. Tensoring with F_j evaluates exactly the balanced
complex at column j of (2). By §§3–4 this recovers (3) if
i=j and zero otherwise. This proves (1).


## 6. One choice over ℤ for every field

The construction can be performed **once over ℤ** with all
tables and terms free of finite rank, giving (1) after arbitrary
field specialization, in fact already over ℤ. Here are the
uniformity details. Use the following variant of the
[padding of presentations](2027-01-01-071811-projective-dimension-two-is-already-undecidable-on-three-simples.md#1-the-three-vertices)
inside §2, with the same integer controls in both components.

Replace each defining equation g=0 by

    g+pq=0,                   p=0,                  q=0

with separate new letters p,q. The two last equations are
included literally, without a second padding. This does not
change the algebra presented by those equations with its
named old operators. It changes the list of arrows that must
be recovered, and the enlarged list is used from the start
in the following precise order.

1. The indexed laws on the matrix units and the prescriptions
   of named matrices have fixed templates. For each equation
   with indexed entries use separate indexed p,q with the same
   free indices as the equation. There are at most four free
   indices. A prescribed sum with no free index uses just one
   pair of named unindexed letters for that prescription. These
   letters can be among the initial fixed tags.
2. Include in the two arrow systems input arrays also for
   every indexed p,q family, using its at most four indices.
   The diagonal tests still work, with the fifth position
   inactive. Include the slides for those arrows. In the
   arrow-system tests of the indexed laws use the padded
   versions and both zero equations. The product of a p and q
   array is pointwise on exactly the same indices, so no
   extra index is needed. Equations for arrays and for carrying
   out these tests are unindexed scalar equations, as before.
3. Form the bounded list of scalar equations, including the
   implementation of the combined test, with the one-index
   tag array still of symbolic size m. Pad **that whole list**
   with fresh unindexed pairs. The additional letters only
   require more tags in the same one-index array, whose slides
   are already imposed pointwise. The extra scalar equations
   go into the combined test. Neither the tag array nor the
   combined test requires any new implementing operations.
   Now count, choose m, assign tags, and fill all controls as
   in §2, using this padded list for the combined test.

In this prescription the entry values of the four control
matrices are used only in the indexed laws before testing
those laws on arrows. The equations implementing their tests
as array expressions still do not reference an entry value
as a scalar constant. Thus the closure argument of §2 works
with the padding. In particular each fresh letter has an
actual value zero and its **arrow** is independent, subject
to the homogenized equations. The matrix-unit equivalence
works on all abelian groups with the specified actions.
Evaluation on the integral regular modules gives (2) over ℤ.

After using the slides, the length-two relations of B have
a unimodular set of pivots. Use the fresh pair slots first
and the individual fresh-letter slots padded with u next.
Even if an auxiliary zero letter occurs in a tested equation
through tag selection, the *scalar formula* for selecting a
tag uses the array operator, not that letter as an entry.
More explicitly, the unindexed p,q added at the very end do
not occur in any previous polynomial. The indexed p,q are
accessed in the scalar operations only via their independent
arrow arrays, and their own products are absent from the old
matrix laws. The initial named zero pairs for prescriptions
are likewise accessed through tag positions. Hence the
fresh pair slots are separate, and the single-letter equations
have separate pivots after sliding. The path spaces and in
particular every e_v B e_w are free of fixed ranks and commute
with specialization. So are all vertex components of the
matrices in §2.

In §3 use the ℤ-dual for I and tensor over ℤ. All coefficient
modules are free of finite rank over ℤ. The vertex computations
split over ℤ and identify the homologies with the diagonal.
The normalized relative bar resolution is split as a complex
of abelian groups off its homology as well. Morita transport
is by matrix units and preserves these properties.

To perform §4 integrally, work in the free abelian group on
formal symbols for the finite coefficient modules being used,
including the simples as vertex lattices. Filter each coefficient
module by the sums of its vertex components above successive
cutoffs in the vertex order. These are submodules, and the
quotients are sums of the rank-one vertex lattices. Count
each such sum as the sum of its individual symbols. Use one
formal symbol for each coefficient and for each intermediate
submodule, consistently across the calculations. Each z_t
reduces to zero in vertex ranks by the same triangular argument,
so is a signed sum of (4) **already on the formal symbols**,
by these filtrations. The exact sequences used are split over
ℤ. Choose the common multiple z as before. Complete to the
same nonnegative counts divisible by r in the outer degrees
one symbol at a time. The alternating count identity then
forces the same nonnegative counts divisible by r in degree 1.
This gives the required isomorphisms by permutation of direct
summands, without a cancellation theorem over ℤ.

Finally in §5 all Hom groups of coefficient maps are free
abelian of finite rank. Using a basis of H over ℤ, each
bimodule map between terms M⊗H decomposes with B-linear
coefficients. Choose integral polynomial representatives,
and use a basis of the coefficient Hom group for the relation
calculation. The operations in the cited linearization proof
are integral. Its disks split by triangular identities.
Consequently every identification of homology used for (1)
survives specialization to every field, as asserted.
