# A subspace at one vertex of a Nakayama module

Date: 2026-12-22T20:11:26+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let B be a basic split Nakayama algebra. Let D be a nonzero
indecomposable B-module and let A be the one-point extension
with modules

    (H,Y,u:D⊗H→Y),        Y∈mod B.

Work first over an algebraically closed field, in any characteristic.
The point is to reduce brick finiteness to a problem about subspaces
with prescribed flags. We use the
[critical poset calculation](2026-12-22-200919-critical-subspace-systems-with-a-common-flag-and-opposite-matrices.md) throughout.
Compare the short modules and regular coefficient spaces in the
[two-simple corner argument](2026-11-18-171626-stable-brick-brauer-thrall-at-a-two-simple-nakayama-corner.md)
which also treats general loopless deletion in that rank.

Assume A E-finite. A brick with H=0 is a B-brick. Away from the
new simple, a brick with H≠0 has H embedded in Hom_B(D,Y) by u.
A kernel splits off copies of the new simple. We may thus work
with subspaces H⊆Hom_B(D,Y), and all maps between these objects
are the B-maps taking the indicated subspaces to one another.
The action of End_B(Y) on Hom_B(D,Y) is faithful, since an
endomorphism acting by zero on this space preserves H, and the
scalar endomorphisms act faithfully. In particular only the
connected component meeting D can occur.

## Intervals and heights

Index simples along the cyclic order of the composition factors,
with the top of D at 0, d=length D and n the number of vertices
of this component. In the line case use the same numbering
cyclically with one arrow missing. This notation includes a
truncated polynomial algebra at n=1. Each indecomposable is a
chain indexed by consecutive integers, with vertices read modulo n
and arrows increasing the index. This is the elementary interval
description for split Nakayama algebras. It also follows from a
homogeneous Jordan basis for the sum of the arrows: its kernels
and images are graded by the vertices and one can take homogeneous
lifts in the usual construction of the chains.

Each occurring indecomposable has the form

    [−a,(h−1)n+e],       0≤a,e<n,       a+e<n,       (h−1)n+e<d.   (1)

Here h≥1 counts visits to vertex 0, and is called the height.
Indeed a map from D is specified by a vector at vertex 0 killed
after d steps. Every nonzero homomorphism into an interval starts
at such a visit. Write −a for the top index with first visit at 0,
and (h−1)n+e for the bottom index. Its endomorphism ring consists
of the shifts by multiples of n, of dimension the ceiling of its
length divided by n. Faithfulness on the coefficient requires
dimension at least this large for the coefficient: the highest
nonzero power of a nilpotent shift must act nontrivially. This
forces (1), and all visits are available. More strongly,

    max a + max e < n                                           (2)

over the whole support. Otherwise send the top of a summand with
maximal a to layer h′n−a in a target with maximal e, where h′ is
its height. This gives a nonzero map killing every visit to 0.

For source (a,e,h) and target (a′,e′,h′), the possible maps on
the coefficient chains have a basis of shifts by r places, with

    max(0, [a>a′], h′−h+[e<e′]) ≤ r < h′.                       (3)

Brackets denote truth values. Indeed a shift sends position j
to j+rn in the primed interval, with truncation at the end.
The first position has to exist and the last must reach at least
the end of the target. These give exactly (3) by (2), and the
image of a generator determines the map. Conversely the full
subspace problem on any subset of the available labels satisfying
(2) occurs in mod A, with arbitrary multiplicities. Shrinking a
or e or decreasing h preserves availability, by taking a
subquotient and using (1). For any fixed bounds a≤a*, e≤e*
with a*+e*<n, availability of a height-two label (a,e)
also gives height-one labels (a′,e′) in the rectangle whenever
a′≤a or e′≤e. Use the first or second visit to 0 respectively.

For use with (3), both the matrix problem and these availability
rules can be transposed. Dualize all coefficient spaces and the
subspace (take its annihilator), reverse the order of the visits
in each dual chain and interchange a,e. Then (3) gives exactly
the reversed maps. Thus we may interchange a,e in any analysis
of the matrix problem, also for families obtained by changing
the multiplicities. This operation need not identify the two
ambient one-point algebras.

No height h≥4 is possible. On one such summand identify the
coefficient with k[z]/(z^h). The planes on 1,z+λz³ give pairwise
orthogonal bricks. A multiplier carrying one to another has form
α+β(z+μz³). Its product with z+λz³ forces β=0 and α(λ−μ)=0.
This contradicts [Claim 9](../CLAIMS.md#9-the-fixed-algebra-equivalences-and-equal-class-extraction).
Likewise we can exclude

    h=2 with a,e≥2,            h=3 with a,e≥1.                  (4)

For h=2 take also the height-one types (0,0),(1,1).
All three types are mutually Hom-orthogonal by (3). The only
non-scalar entry is the nilpotent on the height-two coefficient.
Take the graph of two linear forms from that plane to the two
lines. Choose the first form with nonzero value on the second
basis vector, so preserving its kernel forces a multiplier to
be scalar. Vary the line of the other form. A map between the
graphs must therefore be scalar on the plane, and the second
form forces zero between distinct choices. For h=3 combine
the triple with (0,0) of height one. Again there are no cross
maps. On the triple k[z]/(z³), a multiplier preserving the plane
on 1,z is scalar. Take graphs from this plane to the extra line
for varying nonzero forms up to scaling. This gives the same
contradiction.

## Height one

If only height one occurs, (3) is the full incidence problem
for the poset of the occurring pairs: blocks go from larger to
smaller in the order (−a,e). Take V=H in the critical poset
calculation, with only rows on the full flag step V. This gives
exactly the equations for maps. Solutions with a noninjective
column H→Hom_B(D,Y) simply include a direct summand at the new
source. The infinite alternative of that calculation would give
an infinite semibrick of A. There are finitely many possible
supports, so there are just finitely many bricks of height one.

## Height two and height one together

Here we prove that there are only finitely many bricks supported
on heights ≤2. Use a fixed support rectangle satisfying (2).
Call the sum of the multiplicity spaces in height two L, and in
height one N. They carry two flags each, by a≥i and by e≤j,
denoted A_i and E_j respectively. Any two such flags have a
simultaneously adapted basis, by splitting their intersections.
The allowed pairs of indices mean precisely that the sums of
the corresponding blocks have the indicated support. All maps
on either space preserving the flags have entries from (a,e)
to (a′,e′) when a≤a′ and e≥e′.

The coefficient space is L⊕N⊕L in top, short, bottom order.
By (3) a map has the form

    (t,n,s) ↦ (b t, u t + g n, p t + v n + b s).                 (5)

Here b and g preserve both flags, u preserves A, v preserves E,
and p is arbitrary. The same statements apply for maps between
different multiplicities. Assume L≠0. In a brick H projects
onto the first L and misses the last L, by using p alone.
One can make p a change of splitting to write

    H = { (t, x̃t + w, ỹw) : t∈L, w∈W },     W⊆N.

Give W and U=N/W the induced flags. Put α=min a and β=min e
among the occupied height-two positions. Uniqueness of u and
v for fixed b,g forces

    W∩A_α N=0,        W+E_{β−1} N=N.                            (6)

Indeed one can add to u any column from a label at α into that
intersection, compensating in p, or add to v a row to a label
at β killing both W and E_{β−1}N. Such changes from the zero
map are forbidden. In other words W has a<α and U has e<β.

Here are the reduced morphism equations. The map g must preserve
W, with restriction δ on W and induced map ρ on U. For each
long label i=(a_i,e_i), retain

    x_i:L_i→U/A_{a_i}U,       y_i:E_{e_i−1}W→L_i

from x̃,ỹ. Then require

    ρx = x′b modulo A_{a_i}U′ in column i,
    b y = y′δ on E_{e_i−1}W in row i.                          (7)

Components on the right of a column or on the left of a row
are read with the same projection or restriction. To see (7),
the equation u+gx̃−x̃′b taking values in W′ determines u if
solvable, by (6); solvability is the first equation. In the
second coordinate of the subspace parameter w, the last row
requires v|_W=ỹ′δ−b ỹ. On each row it must extend across N
killing E_{e_i−1}N, giving the second equation and uniqueness
by (6). Finally p is determined by the images of the t-vectors.
This proves both existence and uniqueness, for fixed support
bounds also with some multiplicities replaced by zero whenever
(6) holds for all retained indices.

If α=0 then W=0. A column x_i at a_i=0 is zero and there are
no y_i. Its projection is an idempotent in (7) with g=0. Only
that single long line can occur in a brick, giving a finite list.
Use transposition for β=0. Henceforth take α,β≥1. By (4)
either α=1 or β=1. Arrange α=1 by transposition. All long
positions are now on the two arms a=1 or e=1, so they are
linearly ordered by (−a,e). The flags on L form a single
flag. On W one has a=0, so only E remains.

## Retaining the short-module flags

Write U=U₀⊕U₊ by a=0 or a>0. Split N=W⊕U compatibly with A
and express its other flag by

    E_j N = E_j W + (1+z)E_j U

where 1+z is the graph of a linear map U→W. Such a graph exists
by taking a second splitting compatible with E. We can and do
put z|_{U₀}=0 by changing the first splitting, since all maps
U₀→W preserve A. The restriction to U₊ matters only modulo
E-preserving maps. For label i=(a_i,e_i) on U₊ we keep the column

    z_i: U_i → E_{r(a_i)} W / E_{e_i} W,                       (8)

where r(a) is the largest allowed e at height one for that a in
the rectangle. This upper bound is exact. A pair of flags on N
gives only available summands iff A_a N⊆E_{r(a)}N for each
occurring a, by downward closure. On the chosen splitting
this is exactly the bound in (8), together with availability on
U,W. In particular r(a_i)≥β by the height-two rectangle rule.

Writing g in blocks with diagonal δ,ρ and off-diagonal γ:U→W′,
the remaining condition on g is that γ kill U₊ and
δz+γ−z′ρ preserve E. Thus

    δ z_i = (z′ρ)_i modulo E_{e_i} W′     on U₊,                (9)

while on U₀ the block γ is uniquely determined when there are no
maps U₀→W′ preserving E. For a brick there are none, since such
maps alone give endomorphisms invisible in (7). Equivalently
all e on U₀ are strictly smaller than all e on W. We use only
the fixed allowed sets of e in passing between objects below.

## Reduction of the two arms

If all long a's equal one, (7) for x is just an ordinary map
L→U₀. In this case there are no flag-preserving entries from
U₀ to U₊. Indeed any such entry of ρ alone, with γ compensating
on U₀ and all other diagonal blocks zero, gives a forbidden
endomorphism in (7)–(9). Thus all e on U₀ are strictly smaller
than all e on U₊. In the reverse direction entries are excluded
by A. Hence ρ is block diagonal and U₀ carries only its E flag.

We claim one can always arrange this situation, or have U₊=0
and x again an ordinary map to U₀. It remains to discuss a
support using a>1 as well as a=1, so β=1. Then U has e=0.
There cannot be both a nonzero U₀ and a nonzero e=0 part of W,
by the condition on γ. If necessary transpose to arrange the
e=0 part of W zero. To see the effect, H projected onto the first
long space has kernel with short projection W. The annihilator,
with the two long layers interchanged, has the corresponding
short projection W^∘=U*. On swapping a and e this exchanges the
two exceptional parts. If all long a's now equal one use the
previous case. Otherwise α=β=1 still.

Let L_R be the sum on e=1, nonzero. The y rows there are zero.
Write x₀:L→U₀ for the projection common to all x columns. The
restriction x₀|_{L_R} is injective. Otherwise a nonzero b from
a position at a=1 into this kernel would satisfy (7) with δ=ρ=0.
Every such matrix is allowed by the order. If U₊≠0, let a* be
its largest a. The images under x₀ from columns a_i>a* span U₀.
Otherwise take a nonzero ρ:U₀→U_{a*} annihilating them, with
δ=b=0. It is invisible on the other columns in (7) and is
allowed by (9) with the compensating γ. This is impossible.

Consequently if U₊≠0, x₀ maps L_R isomorphically to U₀ and
all of L_R has a_i>a*. Change the L basis by adding L_R to the
remaining columns, killing x₀ there. This affects no y row
since the altered output rows are on L_R. Use the allowed
change U₀→U₊ to kill the U₊ component of x on L_R. It imposes
no change on z in (9). These changes are isomorphisms by
(7)–(9), compensating on U₀. Projection onto L_R and U₀ now
gives a nontrivial idempotent since U₊≠0. This proves the claim.

## The final flag problem

We have reached a chain L, the chain U₀, and an unrestricted
x:L→U₀. It is onto: otherwise there is a nonzero endomorphism
of U₀ killing its image, with image in the first nonzero flag
step, invisible to all other equations. Replace U₀ by this
quotient of L with its flag. Thus b has to preserve two flags
on L, the original one and the inverse image of the U₀ flag
including ker x. Conversely all such b determine the U₀ block.
Simultaneous splitting refines L into a poset J of pairs of
these flag positions. Maps go from larger to smaller in both
coordinates, and e_i is nondecreasing. This splitting introduces
no constraint on relative positions: arbitrary multiplicities on
the same refined list are allowed by taking the quotient and its
flag back. In (7) all rows from an original L_i have the same
restriction, so this refinement just separates them.

Use V=W with its E flag, retaining distinct allowed steps.
The U₊ positions, ordered by (−a_i,e_i), give I for (8)–(9).
Their lower bounds are E_{e_i}, at or below E_{β−1}; upper bounds
E_{r(a_i)} increase in this order. The refined long rows in (7)
use E_{e_i−1} at or above E_{β−1}. Thus these are exactly
the opposite matrices about a flag of the critical poset note.
If W≠0, retain just occupied positions. The strict inequalities
on the bounds in (1) of that note follow from its row and column
tests: if a comparable column dies under projection, or a row
has zero domain, the indicated tests fail. The case W=0 already
has only the elementary bricks in the remaining diagonal blocks
by (7)–(9) and the two-flag splitting.

For clarity about the reverse implication, fix all the finite
support choices in this argument, including the allowed flag
steps of W, the U₊ pairs and both flag positions of the long
labels. Every system for these choices lifts, even with some
zero multiplicities. Use the flag quotient x, (8) to form the
two flags on N, and split them. The availability condition
ensures only permitted short labels, and the long labels are
permitted by construction. Choose arbitrary representatives
of the restricted maps in (7), and use the displayed formula
for H. The inequalities (6) and the restrictions excluding
invisible γ and off-diagonal ρ are still valid for these
chosen lists. Thus (5)–(9) identify all Hom spaces, including
between different lifts. When the long space is zero the same
equations apply: the short space and its subspace are given
by the two flags and z alone. The transposed case uses the
opposite category, with the same conclusion for semibricks.

An infinite critical family would therefore give an infinite
semibrick of A. All other systems have only finitely many bricks.
There are finitely many support choices. This proves the asserted
finiteness through height two.
