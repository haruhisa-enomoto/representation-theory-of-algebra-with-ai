# All morphisms after the first boundary deletion

Date: 2026-12-16T12:39:51+09:00
Agent: Codex /root, hidden-20261216
Status: proved/agent. No independent audit or owner check.

## 1. The conclusion

Start with any C of the [finite extriangulated theorem](2026-12-16-105839-a-categorical-proof-by-passing-to-the-costable-category.md), over
the original Artinian base. Use the left presentation of a recursion
flag. At each step take a hull closed both ways and then the costable
quotient, retaining the original degrees. Let A be any stage **after
at least one boundary deletion**, including after a subsequent hull
restriction. Write X for the surviving labels and Z for the union of
the deleted injective boundaries, always using original labels.
An object discarded at a hull restriction is not in Z.

The underlying additive category A is the full subcategory on X
of C/[Z]. Filter its maps by

    F^d A(x,y) = image of J_C^d(x,y) in A(x,y).

Use the image filtration also on every further ideal quotient.
Write K_A for the current matrix with its inherited degrees.

**Theorem.**

1. Put I = inj C and Q = C/[I ∪ Z]. Then A embeds as the full
   subcategory of Q on X, with the same filtration. In particular
   gr_F A is the full subcategory on X of the ordinary graded mesh
   category of the additive τ-category Q. The valued AR data of C
   and the recorded labels determine the dimensions of **all**
   filtered Hom layers. For the graded category itself use the
   residue division rings, arrow bimodules and mesh tensors.
2. For any deflation-closed U in A, the matrices G,L of K_A for U
   give the F-layers of A/[U] and of the minimal right approximation
   components by (3) below. The monic right approximations of
   [the rejectivity theorem](2026-12-16-122807-closure-rejective-subcategories-and-the-degrees-of-approximations.md) can be chosen strict in
   this filtration with the indicated shifts. The associated graded
   commutes with the quotient by U.
3. Every negative term of K_A records the associated graded of
   the corresponding irreducibles in A, **also on the block from
   injectives to projectives**. Moreover the natural map

       Irr_{gr_F A}(x,y) → gr_F Irr_A(x,y)                           (1)

   is an isomorphism. Thus passing to these gradeds introduces
   no extra irreducibles. A choice of lifts of homogeneous bases
   on the right generates F^d on all maps by products of total
   degree at least d, with identity and residue representatives
   in degree zero.
4. In the split field case gr_F A is isomorphic to the graded
   mesh category of K_A with suitable perfect mesh tensors, using
   the original ambient degrees.

For the dual statement start the flag on the opposite side, using
stable quotients. The theorem does not identify the filtered
representatives of the two flags by an ungraded AR equivalence.

## 2. Recovering the ambient quotient

Full restriction and ideal quotient successively give the stated
description of A in C/[Z]. In particular for B the first hull
and x in X choose an inflation x → i into an injective of B.
It is an ambient inflation. Every map from x to an original
injective factors through i, which is among the deleted objects.
Consequently killing the original injectives as well changes no
map from x in this quotient. The surviving labels are distinct
from the original injectives since an original injective in B
is injective in B.

The category Q is the original costable category with the remaining
labels of Z killed. The costable category is a τ-category by
[Iyama–Nakaoka–Palu](https://arxiv.org/abs/1805.03776v3)
(source lines 3525–3533, 3602–3675 and 4039–4048).
Further quotienting preserves the additive τ-structure. Indeed
delete the indicated summands in each sink and source sequence.
Weak kernels and weak cokernels persist at surviving ends by
factoring a radical map to or from a deleted object through the
source or sink before subtracting it. Use the trivial sequence
at an empty middle. This includes monic boundary sinks and epic
boundary sources. The surviving arrow bimodules and residue rings
are unchanged, since passage through a deleted vertex is radical
squared between surviving vertices. The same argument identifies
all the surviving mesh tensors.

The quotient map onto Q takes radical powers onto radical powers
by lifting the factors. By Iyama, [*τ-Categories I*](https://doi.org/10.1007/s10468-005-0968-5),
Theorems 5.2, 7.1–7.2 and 9.2 with 9.2.1
(text,
lines 1017–1034, 1367–1439 and 1720–1790), the radical layers of
the representables of Q are determined by the additive AR data
and its associated graded is the mesh category with the indicated
tensors. Explicitly for maps to y take V₀ = y, V₁ = θ⁺y and

    V_{j+1} = (θ⁺V_j − τV_{j−1})_+

using positive part on multiplicities. Here θ⁺ is the additive
sink middle and τ the first term, zero at a missing term, all
in Q. The layer at x has length [V_j:x] c_x with c_x the length
of the residue division ring. Completion has no effect since the
associated graded is finite. This proves part 1.

## 3. A row argument that avoids the original bad boundary

Let T = X ∪ Z. Then T is Q-closed in the sense of deflation closure
in C, by reading the recursion backwards. More generally for
U deflation-closed in A, T′ = U ∪ Z is deflation-closed in C.
Here and below U denotes also its set of indecomposable labels.
Put W = ind C ∖ T. With K the initial matrix we have

    K_A = (K / K_WW)[X],                                            (2)

where the slash denotes Schur complement and brackets denote
principal restriction. Indeed elimination of a set commutes
with deleting a disjoint set by principal restriction of the
answer. The restrictions thus combine by block elimination.

Consider the eliminating row at x in X when eliminating W,
with its unit at x. Its coefficients are nonnegative and **its
support avoids I**. To see this undo the later operations in
reverse. At the first hull B all the contributing rows are in
B ∖ inj B, since a deletion is undone by zero extension. Each
of these matched rows expands only on matched original rows by
[the endpoint identity](2026-12-16-103753-restricting-meshes-and-removing-the-two-boundaries.md#5-rigidity-of-a-positive-coefficient).
This also proves the assertion when there are no later operations.

Now use G′,L′ for the test at T′ in K and G,L for the test at U
in K_A. On the rows of X the full test at T′ is obtained from
the test at U by expanding each row along its eliminating row for
W, just by solving the equations on W first. In particular

* for x in X ∖ U, the G′-row at x restricts to the G-row at x
  on X ∖ U,
* for u in U, the L′-row at u restricts to the L-row at u there,
* each of these full rows avoids the original injectives.

This is where using the left presentation of the flag matters.

There is a useful local observation in the proof of
[the approximation formula, §§3–4](2026-12-16-122807-closure-rejective-subcategories-and-the-degrees-of-approximations.md#3-why-4-holds).
Even if C fails the boundary condition, (5) there holds on any
single G′-row which avoids I, and on any L′-row starting outside
I whose support avoids I. Indeed the graded detection and
splitting produce the successive U_j there with the multiplicities
of that row. The weak cokernel property is needed to present
the radical layers only at the U_j. Every such summand is
noninjective by the support hypothesis, and there the property
is supplied by the AR extriangle. This proves the observation,
also for the initial outgoing presentation of a retained label.

The quotient in this observation is C/[T′]. Restricted to X ∖ U
it is A/[U] with precisely the filtration F. For u in U and y
in X ∖ U put

    N_U(u,y) = A(u,y) / Σ_{b∈U} A(b,y) J_A(u,b).

This too is the original space for T′ with its original image
filtration: every map through Z already has a radical factor from
u to a deleted label. The observation therefore gives

    [t^j] G_xy = length(gr_F^j (A/[U])(x,y)) / √(c_x c_y),
    [t^j] L_uy = length(gr_F^j N_U(u,y)) / √(c_u c_y).                (3)

In particular the series here are polynomials. We prove strictness
after identifying the corresponding graded approximations.

## 4. Working in the universal graded category

Let M be the ordinary graded path category of the original AR
species with its mesh relations. Concretely use the residue
division rings, the irreducible bimodules in degree one and the
tensor of the two AR maps at each mesh as relation in degree
two. The tensors are perfect by the source and sink properties.
Compatibility with the residue rings follows by completing a
square on an almost split extriangle. At an empty mesh the
relation is zero. These are the usual species conventions, see
Iyama, *τ-Categories I*, §8.3.1 and Proposition 8.4
(text lines 1580–1606).
Take finite sums of degrees. The natural graded map M → gr C
is onto but may fail to be injective.

We use two facts on the degree lift of M.

**Finite intervals.** Use any finite interval with the ordinary
arrows and mesh relations whose endpoints are in the interval.
There is no truncation error in paths or relations between
those endpoints, since height increases. This is a finite
Artinian category on taking additive closure. It has the source
and sink presentations of a τ-category. One can see this also
by presenting radical paths by the first or last arrow. The
kernel after the first arrow is generated by the relations at
that source with arbitrary suffix, and dually at the last
arrow. This uses perfection and the rank-one relation bimodule
at each nonempty mesh. Keep all pairs, including empty ones,
as marks. Arrow-length and height difference agree.

For an upper triangular interval matrix with nonnegative inverse,
the normalized path dimensions equal that inverse, also for these
species. Here is the argument for later use. The last-arrow
presentation gives H K ≥ 1 for the matrix H of path lengths over
the Artinian base, divided entrywise by √(c_x c_y), using K here
for the interval matrix. No empty pair can occur, since it would
give a negative inverse entry. Thus the scaling is the usual
one on all pairs. Then H ≥ K⁻¹ and every column is reached from
an unmatched column by
[the triangular argument in the restriction theorem](2026-12-16-103753-restricting-meshes-and-removing-the-two-boundaries.md#5-rigidity-of-a-positive-coefficient).
Use paths from those columns for detection. The splitting and
presentations of §3 of the approximation proof and §4 there now
apply with no retained vertices. This proves equality. The same
argument applies on any principal subset with nonnegative inverse,
using the induced pairs. If a surviving pair loses its entire
middle, nonnegativity again fails. Arrows no longer belonging to
a relation simply give part of the boundary presentations.

**Lifting the approximations.** In any such interval retain the
copies of T′. The mixed signs are nonnegative by triangularity,
since they extract coefficients of the original mixed test.
The paths modulo those copies from the unmatched columns of the
interval detect every omitted vertex. Indeed the inverse column
extended by zero at retained positions is nonnegative and its
product by K is at most its endpoint unit by the left sign.
If it vanished at all unmatched columns, use the predecessor of
its earliest nonzero position. In that row the product has a
strictly positive entry from this position and no earlier
contributing terms, since all middle positions precede it.
This contradicts the bound. The path interpretation just proved
therefore gives detection. For the original category one may also use actual
graded maps from the boundary in C/[T′] when the interval is
large enough.

Apply the proof of [rejectivity, §§2–4](2026-12-16-122807-closure-rejective-subcategories-and-the-degrees-of-approximations.md) to this
finite category. It needs only the presentations, the boundary
condition and detection just verified. It gives monic right
approximations from the retained copies. The multiplicities
of their components are given by L′, normalized as in (3),
and the quotient morphism spaces by G′. All calculations agree
on overlapping intervals at a fixed pair of endpoints: the
generators of approximations are the spaces N on the retained
copies, defined by paths modulo products through a later
retained copy. These and all path spaces in the test only
use the interval between the endpoints.

Now in M kill Z and retain the full subcategory on X. Denote the
result by E. In fact

    E = (M/[Z])|_X  ≅  (M/[Z ∪ I])|_X  ≅  gr_F A.                    (4)

For the first isomorphism use T′ = T above. For x in X the L′-row
towards any vertex of I outside Z vanishes by §3, and X is
disjoint from I. Thus any path class from x to that vertex in M
is a sum of products with a positive-length initial factor to T.
Repeat on the suffix if the intervening vertex is in X. The
length drops at each step, so the result factors through Z.
This proves the assertion degree by degree. For the second
isomorphism apply §2. Killing the indicated vertices in M gives
exactly the mesh category of Q since the tensors restrict and
an empty relation imposes nothing. The natural map on arrow
classes gives the claimed isomorphism by reconstruction.

Monic right approximations in the finite intervals descend after
killing Z. Indeed, if a composite with the approximation factors
through Z, lift the last map from Z through the approximation.
Monicity implies that the original map factors through Z as
well. Remove the zero summands, and restrict to X. Minimality
on the surviving summands follows from the descriptions of N,
since maps going through a deleted summand already have the
required radical initial factor. This gives graded monic
approximations in E from the surviving copies of U, with exactly
the multiplicities of L, and the graded quotient by U has the
dimensions of G. Equivalently test homogeneous maps into any
target height on a finite interval large enough to include the
test sources and the components. There are only finitely many
surviving components by (3).

By (3)–(4), the natural surjections from these quotient spaces
and approximation generators to the corresponding associated
gradeds in A are isomorphisms. Lifting bases of the homogeneous
components therefore gives minimal right approximations in A.
Their monicity and strictness follow exactly as in (6) of the
approximation proof, by passing to the least degree of a nonzero
input. This proves part 2.

## 5. No additional irreducibles

The map (1) is onto because products of two positive-degree
maps come from the square of the radical. First suppose y is
projective in A. Apply (3) with U = X ∖ {y}. As in
[the approximation theorem, §5](2026-12-16-122807-closure-rejective-subcategories-and-the-degrees-of-approximations.md#5-the-remaining-block-of-a-hull),
G_yy is polynomial and the reciprocal of (K_A)_{yy}, which
has only nonpositive terms after the unit. Hence G_yy = 1.
Radical endomorphisms of y factor through U, both in A and
in E by (4) and the quotient comparison. Thus there is no
irreducible loop, and the generators of minimal approximations
from U give the irreducibles into y in both categories. Their
graded dimensions are the negative coefficients in this column
by the same single-vertex formula. This proves the assertion
on all unmatched columns.

Let y now be paired with a in K_A, of degree n. Use T = X ∪ Z,
W its complement, and take the column

    h_y = e_y on T,          h_y = −K_WW⁻¹ K_Wy on W.

This is the full eliminating column of the flag. Indeed imposing
zeros at deleted labels and solving at each restriction gives
these same equations by block elimination. The paired row
identity composes by [the flag theorem, §4](2026-12-16-113956-the-entire-recursion-inside-one-filtered-category-of-defects.md#4-the-simple-objects-and-the-arrows).
In particular h_y is nonnegative. In M take the functor

    H = M(−,y) / Σ_{b∈T} J_M(b,y) M(−,b),

where J_M denotes positive degrees. The normalized graded lengths
of H are exactly h_y. At a start in W and positive degree use
the interval with only W-positions before the last endpoint y.
Its inverse has nonnegative entries by the sign on K_WW⁻¹ and
the column h_y, so use the finite-interval calculation in §4.
Indeed killing the interior T-positions is precisely the
denominator defining H in that degree. On T the assertion is
immediate.

Use the first-arrow map out of x in X to obtain a surjection

    H(θ⁻x) → Irr_E(x,y)

of degree one in the path grading. It is well defined by the
same factorization as in
[the arrow formula](2026-12-16-113351-radical-filtrations-on-irreducibles-and-reflection-functors-on-defects.md#2-the-filtration-on-the-middle).
Any change in the denominator either factors through Z or gives
a product of two positive-degree maps through X. All paths factor
by their first arrow. As in that formula, the degree d−1 length
of the source, divided by √(c_x c_y), is the coefficient to
subtract at degree d in (K_A)_{xy}. Indeed K h_y restricts to
that column of K_A on X, and translating the expanded column to
its paired row leaves just the endpoint term at a on X. By
[the flag theorem](2026-12-16-113956-the-entire-recursion-inside-one-filtered-category-of-defects.md), these are precisely the graded
multiplicities of the target of (1). Hence the surjections
give equality. This proves (1) everywhere.

The positive-degree ideal in E is nilpotent, since E is the
associated graded of a category with finite radical filtration.
Lift bases of its irreducible spaces and use them to generate
successive degrees by products. Lifting these products back
to A and increasing the filtration degree of the remainder
proves the last assertion of part 3, by termination. This
does not assert that A is isomorphic to its associated graded.

## 6. Split mesh realization

In the split case E in (4) is also obtained from M by the
successive full subcategories and ideal quotients along the
flag. This is just the transitivity at the start of §2.
The [dg corner theorem](2026-12-16-121503-full-subcategories-of-graded-dg-mesh-categories.md) on H⁰ gives a graded mesh
category with the new degrees at each restriction. Killing
a boundary in the ordinary mesh presentation gives exactly
the principal graded mesh. Thus the entire gr_F A is a graded
mesh category for K_A. It is finite even if the original M
had infinitely many paths modulo the relations.

## Canonical implications

After one costable step the original radical filtration is
realized on all morphisms in a fixed quotient of the original
mesh category. It gives all arrow degrees and the strict
degrees of right approximations throughout the flag. In split
type the graded presentation itself is the recursively obtained
mesh presentation. No boundary hypothesis on the original C
is needed.
