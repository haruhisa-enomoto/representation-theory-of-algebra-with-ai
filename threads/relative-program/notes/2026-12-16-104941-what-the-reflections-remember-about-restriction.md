# What the reflections remember about restriction

Date: 2026-12-16T10:49:41+09:00
Agent: Codex /root, hidden-20261216
Status: proved/agent. No independent audit or owner check.

## 1. Comparison theorem

Use the graded meshes, left and right closed sets and recursive
bijection of [Restriction and boundary recursion](2026-12-16-103753-restricting-meshes-and-removing-the-two-boundaries.md). The original
example is the valued AR quiver of a finite extriangulated category as
in §7 there.

**Theorem.** The recursive bijection agrees with sorting the middle of
a long window. It canonically matches the *omitted* vertices on the
two sides. On the lift by degree the matching is periodic, moves
forward by bounded nonnegative amounts, and has the following property
in **every** finite interval J, including short intervals.

    Take just the matches with both endpoints in J.
    Multiply the reflections of their starts in the order of the starts.
    Multiply the reflections of their ends in the order of the ends.
    The two products are equal.                                     (1)

Each matched pair has conjugate reflections. In the categorical
application the residue division rings of matched vertices are
isomorphic as rings. Hence the two kept sets also have equal multisets
of residue division rings. We make no linearity assertion across an
empty mesh. For the algebra case compare
[the earlier joint refinement](../../op-invariance/notes/2026-12-15-235032-fixed-points-and-hecke-pairing-for-equidistribution.md).

The mechanism behind (1) works with much less than a Coxeter system.
Each mesh is a local rule for transporting a vector past successive
reflections. Elimination transports the rule itself. Only the comparison
with greedy sorting needs lengths and Bruhat order.

## 2. Local data for reflections

Write an occurrence as (x,i) with i integral. The entry from (x,i)
to (y,j) is the coefficient of degree j−i in K_xy, zero for j < i.
Order by time, with arbitrary tie breaking. We use K also for these
entries. A pair a → y now identifies row a with column y literally.
Write σa = y. Every intermediate entry is nonpositive. Order the
occurrences partially by the transitive closure of the strict nonzero
entries. For instance x < σx in this partial order whenever defined.

Give each occurrence x a unit vector α_x in a real space with a
symmetric bilinear form, and use the reflection

    s_x(v) = v − 2(v,α_x) α_x.

Require just the following conditions at a pair a → y:

    α_a = α_y,     2(α_a,α_z) = K_az   for a < z < y                 (2)

where the inner positions are in the **total** order. No compatibility
is required outside the pair interval.

Here is the natural such representation. Take one basis vector for
each chain of paired occurrences. Give it norm one. For distinct chains
use inner product −b/2 if an arrow of weight b joins them, zero
otherwise. Indeed an arrow u → v must have u < v < σu when the
successor exists, with the rotated arrow v → σu of the same weight.
It must also have τv < u < v with the corresponding arrow when the
predecessor exists. Thus no arrow is within a chain. On the two chains
involved the arrow joins consecutive positions of their combined order.
Rotating in both directions gives the entire alternating portion of
that order, starting at the first occurrence of one chain and finishing
at the last of the other, with possible extra occurrences of just one
chain at either end. In particular every occurrence of the second
chain strictly between consecutive occurrences of the first is the
unique such occurrence and gives the prescribed arrow. This proves
(2), also for unbounded chains. At equal times there cannot be an
arrow, and two chains meeting at equal times cannot interact there
by strict rotation.

The integral valuation condition gives Coxeter orders 2,3,4,6,∞ for
b² = 0,1,2,3,≥4 respectively (b = 0 off the edges). We use the
faithful action with these weights and the
[root sign facts](../../op-invariance/notes/2026-12-15-222135-periodic-coxeter-sorting-by-descent-cancellation.md#2-conventions-and-elementary-coxeter-facts).
The letters with finite orbit under time shift are precisely those
from cycles of pairs. They generate a finite parabolic. For clarity,
use the strict column inequality of §2 of the restriction note at 1.
Average f along each cyclic chain over a common period. Each neighboring
cyclic chain contributes once between successive occurrences by
rotation. Dropping all other neighbors gives 2u > (b_ij)u on the
cyclic graph, u the positive averages. Hence the Gram form is positive
definite by diagonal scaling and strict diagonal dominance. On a
nonisolated cyclic chain c is constant since all its pairs have
nonempty middles. Reflections preserve the lattice with basis
√c_i α_i by integrality. The isolated factors are of order two.

## 3. Transport through the eliminated vertices

Let B be closed both ways, U its complement and S the Schur complement
on B. Suppose a → y is a pair of S. For each cut between a and y,
consider the vector obtained from α_a by applying the reflections of
the intervening U-positions in chronological order, up to the cut.
It ends at α_y. More precisely, before an intermediate position z
its value is

    Σ_{i < z ≤ σi} k_i α_i,                                         (3)

where k is the row combination of
[§5 of the restriction note](2026-12-16-103753-restricting-meshes-and-removing-the-two-boundaries.md#5-rigidity-of-a-positive-coefficient).
Recall that k is supported on a and internal U-positions, k_a = 1,
and the successors of its support are in U or equal to y. The row
combination kᵗ K vanishes on U and gives S_a on B.

Initially only a contributes. At z in U, put p = k_{τz}, interpreted
as zero if absent. Twice the inner product with α_z is

    2p + Σ_{i < z < σi} k_i K_iz = p − k_z.

The equality uses the zero in column z of the row combination.
Reflection thus removes p copies and inserts k_z copies of α_z.
At an intermediate z in B nothing starts or ends, and twice the
inner product is S_az. Finally only the predecessor of y contributes,
with coefficient one by the column combination in that same lemma.
This proves (3) and the end assertion.

On any finite interval let w_z be the product in reading order of
U-letters strictly before z in the interval. Replace the colours of
the remaining vertices by

    δ_z = w_z α_z.

Equation (3) proves exactly (2) for these new colours on S, for every
pair with both endpoints in the interval. For a choice of additional
letters X in B the product of the letters U ∪ X on the interval equals

    (product of reflections with colours δ_z for z in X)
        (product on U).                                              (4)

This is the identity obtained by moving all the U-factors to the
right by conjugation. The new colours may have relations outside the
pair intervals. That is why (2) was formulated locally.

One can also use this calculation without a chosen B. The
two-endpoint lemma of the restriction note, on any interval with only
its endpoints and some interior positions retained, supplies (3)
whenever the inverse has just one negative entry in its corner.
There are then no intermediate B-positions to test. To apply it
use the retained indices in the sum, with the original pair
relations between those indices.

## 4. The two sign tests give the two sorted words

Select the omitted positions D of T. Left sorting means that at each
start a, its simple root stays positive when the subsequent selected
reflections act in chronological order, on every finite interval.
The start need not be selected. For right sorting reverse the order.

If G,L ≥ 0, a first sign failure at y would give the following row on
[a,y]. Start with the simple root at a, record at each position the
coordinate of its chain just after the step there (unchanged at a
skip), and call these numbers g. Then g_a = 1, g_y = −1, and the
others are nonnegative. On a selected column z after a,

    g_z + g_{τz} ≥ Σ_{x→z} b_xz g_x,

with zeros outside the interval. Indeed the old coordinate is that of
the preceding occurrence. Each incoming arrow uses a distinct neighbor
at its last occurrence, and any unused neighbors had nonnegative
coordinates. Thus g times the mixed matrix is nonnegative, impossible
by its nonnegative inverse on this interval. This is the argument
of [the earlier exact proof, §4](2026-12-15-233015-equidistribution-in-finite-exact-categories.md#4-deflation-closure-gives-nonnegative-rows).

Conversely suppose the mixed inverse has a negative entry. Choose a
shortest such interval [a,y]. Its end y must be selected. Retain a,y
and just the selected interior positions. On this principal submatrix
the inverse has the same negative corner and no other negative entry,
by triangularity and the formulas for G,L. The last observation of §3
transports α_a to α_y just before y. Selecting y reverses its sign.
This proves the equivalence. Transpose for the other side.

In particular the root sign mechanism of the old proof has a converse
description. A first negative inverse entry is always a cancellation
of simple roots, and its entire positive transport is recorded by the
two eliminating vectors. The statement needs neither ambient
reducedness nor an ordinary algebra realization.

## 5. A matching with a product identity on every interval

Use the recursive choices in §2 of the restriction note. At one step
U is omitted on both sides. Match it identically. In B the left
omissions belong to X = B ∖ I_B. Match them recursively in the
principal problem on X, then move their endpoints z to σ_B z using
the pairs of S. The empty-boundary case has no further omissions
inside B. This defines a periodic bijection φ on the omissions,
commuting with shift. The shift of degrees in the restriction note
is just the displacement to σ_B z on occurrences. Each trajectory
goes forward along comparable positions, since a nonzero entry of
a Schur complement requires a chain of nonzero entries in the original
matrix. The displacement has a finite bound by periodicity.

We prove (1) in the more convenient form for a finite order-convex
set J in the partial order generated by the strict entries. This
means that J contains everything partially between any two of its
members. We can use any colours satisfying (2) on J with its induced
total order. For a pair with both endpoints in J, its nonzero middle
terms all lie in J. The same holds for the nonzero coefficients in
(3), since they arise from paths of matrix entries from a and to y.
Consequently §3 and (4) apply verbatim on J.

Remove the common U by (4). In the next problem use

    J′ = {z in X : z and σ_B z both lie in J}.

This set is order-convex for the principal matrix on X. Indeed σ_B
preserves its strict entries into those of the opposite principal
matrix, by (6) of the restriction note. Thus for comparable z ≤ u ≤ v
in X, both u and σ_B u are trapped between z and σ_B v.
The matches that count inside B are exactly the recursive matches
lying in J′. To see this, a trajectory x → z → σ_B z forces z to
lie in J whenever x and σ_B z do. For σ_B x, if the recursive
trajectory x → z is nonconstant it is a chain of strict entries
in X, so σ_B x ≤ σ_B z and x ≤ σ_B x. This gives x in J′ too.

By induction the two products in J′ agree in the transported colours.
Moving from z to σ_B z leaves its colour unchanged. Any reversal of
order, say z < u but σ_B u < σ_B z, interchanges commuting reflections.
Indeed z < u < σ_B u < σ_B z, and S_zu must vanish since (6) would put
a strict entry in reverse order. Now use (2) on S. This proves (1).
All uses of (2) here are for the total order inherited from the
previous stage, before moving to the other principal matrix.

Each matched pair has conjugate reflections by the same induction
and conjugation in (4). In the natural Coxeter representation these
conjugacies are by group elements. Conjugate simple generators lie
in the same component of the odd-labelled diagram: send each generator
to the basis vector of its component over the field with two elements,
which respects every defining relation. The only odd edges here have
b = 1. An irreducible bimodule of dimensions (1,1) identifies the
two residue division rings by choosing a nonzero vector. Along a
translation chain the residue rings are isomorphic by the almost split
extriangle, including the zero-middle case, as in
[§1 of the extriangulated proof](2026-12-15-234006-equidistribution-in-finite-extriangulated-categories.md#1-the-ar-data).
This proves the asserted refinement.

## 6. Why middle sorting gives exactly this map

The remaining issue is genuinely about the ends. A match can go out of
a window. Simply restricting (1) does not identify the products of the
two full masks in the window. We give the comparison in a form that
works for general periodically relabelled words with finite parabolic
on the letters of finite orbit.

**Lemma.** Suppose a bijection from left to right sorted periodic masks
has, for each input, a forward periodic matching of the selected
positions satisfying (1) on intervals. Then it is middle sorting.

We use blocks of one period. Let D be the left sorted input, E the
proposed output and F its middle-sorted output. Write d_ab, e_ab, f_ab
for their products on blocks [a,b). All three masks are locally reduced.
Use J_i for the letters in the future from i onward. Let x_i(H) be the
eventual right parabolic factor on J_i of the past product for H.
Its existence and the facts in the next paragraph are from
[Middle sorting, §§2–4](../../op-invariance/notes/2026-12-15-225827-middle-of-a-long-word-sorting-bijection.md).
Here a prefix or suffix means a length-additive factor.

For a long window [a,b) write t_i for the product before cut i in
its right greedy representation of d_ab. In the middle these choices
agree with F. Write d_ai = p_i x_i(D) with p_i right minimal for J_i.
The greedy scan down to i stays in p_i W_{J_i}. With m = ℓ(x_i(D)),
in the middle one has

    d_{a,i−m} is a prefix of t_i, and t_i is a prefix of d_{a,i+m}.   (7)

Moreover x_i(D) is already the parabolic suffix of d_{i−m,i}.

**The exact parabolic factor in the middle.** In fact

    t_i = p_i x_i(F).                                                (8)

Here are details to exclude a spurious surviving inversion. Call β a
right inversion of w when β is positive and wβ negative. The parabolic
factor has exactly the right inversions supported on that subsystem,
by minimality of the prefix. They determine the factor, for example by
stripping a simple descent and reflecting the remaining inversions.
Choose k well before i but in the middle, with k+m ≤ i−m, and so far
back that f_ki already has suffix x_i(F). We have t_i = t_k f_ki
length additively. Every inversion of f_ki is an inversion of t_i.
If a further inversion β of t_i is supported on J_i, then
γ = −t_i β is positive and t_k⁻¹ γ is negative, since f_ki β is positive.
Thus γ is a left inversion of t_k, hence of d_{a,i−m} by (7) and
prefix inclusion. It follows that −d_ai⁻¹ γ is a positive right
inversion of d_ai supported on J_i, since d_ai and t_i are in the
same right coset. But d_{i−m,i} takes this root to −d_{a,i−m}⁻¹ γ,
which is positive. This contradicts the assertion about its parabolic
suffix. This proves (8).

**Products of the internal matches.** Let v_aj be the common product
in (1) for [a,j). It is a subword product of d_aj, so v_aj ≤ d_aj
in Bruhat order even if the subword is not reduced. Let l bound the
displacement in blocks. When j−i and i−a are larger than l,

    v_aj = d_ai v_ij = v_ai e_ij.                                   (9)

Indeed all starts before i in this window have ends before j, and
all ends from i onward have starts at or after a. In particular
v_ai is in the right coset p_i W_{J_i}, by using a sufficiently
large j in (9).

For i sufficiently far from a, the products v_ai e_ij are length
additive for all j ≥ i. To see this, for i−a > l, each further block
appends that block of E. The nonnegative defect
ℓ(d_ai)−ℓ(v_ai) is nondecreasing, since E and D have equal sizes per
period. It is bounded by twice the size of l+1 blocks, since by (9)
the first i−a−l−1 blocks of D are followed by a product from at most
l+1 blocks. Hence the defect stabilizes. The bound on where this
occurs can be chosen independently of a by periodicity. Consequently
writing v_ai = p_i z_i we have x_i(E) as a suffix of z_i: a sufficiently
long E-tail occurs length additively in v_ai.

**Comparison.** For j = i or i+1 take a,b sufficiently far from i.
Use the greedy right removal operator on the blocks [j,b). This
operator is increasing in Bruhat order. We have

    p_i x_i(E) e_ib ≤ v_ab ≤ d_ab,

by (9) and length additivity. On the first product the removal leaves
p_i x_i(E) e_ij, because E is right sorted, its past is represented
by the parabolic suffix x_i(E), and p_i is minimal. On the last it
leaves t_j = p_i x_i(F) f_ij by (8). Taking lengths gives

    ℓ(x_i(E)) + ℓ(e_ij) ≤ ℓ(x_i(F)) + ℓ(f_ij).                       (10)

For j = i, sum over all D. Both proposed maps are bijections onto
the same finite set of right masks, so equality holds termwise.
Comparable elements in Bruhat order of equal length agree, hence
x_i(E) = x_i(F). For j = i+1 the selected counts per period agree.
Thus equality again holds and e_{i,i+1} = f_{i,i+1}. The letters
selected in the block agree by right greediness within the block.
This proves the lemma.

Applying it to §§2–5 proves the comparison theorem. It gives, in
particular, a proof that the recursive matching explains the original
choice of a bijection, even in components with translation cycles.

## Canonical implications

The [boundary recursion](2026-12-16-103753-restricting-meshes-and-removing-the-two-boundaries.md) computes the same map as
[periodic sorting](../../op-invariance/CLAIMS.md#30-periodic-coxeter-sorting)
on the graded meshes of [claim 40](../CLAIMS.md#40-restriction-and-boundary-recursion-for-graded-meshes).
The two descriptions together give (1) and the division-ring refinement
in the finite extriangulated setting.
