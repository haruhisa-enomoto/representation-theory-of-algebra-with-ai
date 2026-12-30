# Finite matrix identities for arithmetic in every characteristic

Date: 2026-12-24T05:26:17+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

We give finite presentations over the integers with the following
property over **every** field. A nonzero finite representation
forces an ordinary nonnegative integer solution to a prescribed
system of additions and multiplications. Conversely every such
solution can be represented over a finite extension and then by
restriction of scalars. The integers are depths of finite trees,
so arithmetic does not reduce them modulo the characteristic.
All operators are just letters of an associative algebra.

The next [application to resolutions](2026-12-24-052803-growth-laws-radii-and-decision-problems-over-every-field.md) will require
control of the multiplicities in the trees and a way of reading
one of these integers with a varying matrix over a fixed algebra.
We include both details here. We adapt the branching argument in
[the interval construction](2026-12-24-051101-the-same-leading-size-law-with-four-kinds-of-compatibility.md#3-why-there-can-be-no-extra-summands).

## 1. Recording one integer

Take commuting units g,X. All letters introduced in this section
commute with both. Introduce idempotents p,π, a unit β and letters
A_i,B_i for i=0,1. Impose

    A_i=A_i(1−π),        B_i=(1−π)B_i,       B_i A_j=δ_{ij}(1−π),
    A₀ B₀+A₁ B₁=1−p,
    βp=pβ=p,             βπ=πβ=Xπ,          β A_i=g A_i β,              (1)
    β−gX invertible.

An invertible letter or expression always comes with a named
two-sided inverse. All occurrences of 1 can instead denote the
identity of a specified idempotent summand. For that version
require the letters of the construction supported on the summand
and restrict the parameters to it. Call (1) the tree for X in
base g. Notice that p and π are allowed to coincide.

Over an algebraic closure take a nonzero joint generalized
eigenspace V of g,X with eigenvalues λ,x. Let N be the order
of λ, allowing infinity. Then necessarily

    x=λ^n        with n≥0,    n≤N−2 if N<∞,                             (2)
    dim V=(2^{n+1}−1) dim pV.

In particular pV≠0. The integer n is uniquely determined by λ,x.

Indeed V=pV⊕A₀(1−π)V⊕A₁(1−π)V by the first two lines. Grouping
the terms into generalized β-weights, p occurs only at 1 and
π only at x. If a nonempty weight z is different from x, the
next weight λz has at least twice its dimension. Thus each z
reaches x after finitely many steps. The weight λx cannot occur.
Going backwards therefore stops, by finiteness of the spectrum
if λ has infinite order and by this missing value otherwise.
A first weight must be 1 and consist precisely of pV. This
gives a single segment 1,λ,…,λ^n=x with the successor absent
and no repeated weight. The terminal space is exactly πV and
the dimensions are 2^i dim pV at positions i=0,…,n. This proves
(2) and the size formula. These arguments work on any further
joint generalized space preserved by the tree.

Conversely, for scalars as in (2), take the words of lengths
0,…,n on two letters, with an equal-dimensional space at each
word. Use β=λ^i at length i, p and π the projections onto
lengths zero and n, the A_i prepending a letter until the last
level and the B_i removing their own letter if present. This
gives (1) for every multiple of 2^{n+1}−1.

There is a useful equality test for a specified integer e≥0.
The polynomial

    M_e = 1−p + p B₀^e π A₀^e p                                       (3)

is invertible on the module exactly when n=e on **every**
nonzero joint generalized space. Indeed on the start space the
product is the identity when the terminal position is e.
It is zero if A₀ already stopped or π has not been reached.
The complement has the identity in all cases.

## 2. Addition without wraparound

Use commuting unit parameters for all the integers in a finite
system, each with a tree in the same base g. They commute with
all the auxiliary operators used for the arithmetic. We write
X,Y,Z for three such parameters and x,y,z now for their
**integer** values, so X has eigenvalue λ^x, and so on. Work
on joint generalized spaces. The trees for different equations
need not commute with one another.

To say z=x+y impose Z=XY and use a tree for Y, requiring on
1−p that Xβ−1 be invertible. In equations one can require

    p+(1−p)(Xβ−1)(1−p)

invertible. The absence of any β-level i with 1≤i≤y and
λ^{x+i}=1 excludes x+y≥N when N is finite. Hence Z=XY gives
the ordinary integer equality. For infinite N it already does
so. Conversely if x+y=z and the integers satisfy (2) the
extra invertibility holds in the word construction.

## 3. Multiplication without wraparound

To say z=xy use a further tree for Y. Add γ commuting with
the parameters and β,p,π, with

    γp=p,          γ A_i=X A_i γ,          γπ=Zπ.                      (4)

On the i-th level its only eigenvalue is λ^{ix} by generation
from the first level. To prevent wraparound use a second tree
for X on the summand 1−π with identity there, commuting also
with the restricted β and γ of the first tree. Denote its start
and weight by p' and β'. On the complement of p' **in this
summand** require γβ'−1 invertible.

At each level i<y the second tree has all positions 0,…,x.
If ix<N but (i+1)x≥N, its position N−ix lies in 1,…,x and
violates invertibility. Induction shows xy<N for finite N.
The terminal identity in (4) now gives z=xy. This includes
y=0, when the second tree is on zero, and x=0. Conversely the
word construction with γ=λ^{ix} works. Take the first start
multiplicity divisible by 2^{x+1}−1, so that at each nonterminal
level the entire level can be used for the second tree. No
commutation with the first tree's forward and backward maps
is required of the second tree.

## 4. Simultaneous realization

One can name the integers 0 and 1 by parameters 1 and g with
their trees. Equality of parameters gives equality of their
integers by (2). Thus any finite list of polynomial equalities
over ℕ is implemented by introducing intermediate values,
writing negative terms on the other side, and using (1)–(4).
The construction is finite even for variable values of the
unknowns. A polynomial prescribed in advance needs only finitely
many additions and multiplications.

Given an actual solution choose N larger than all its values
and intermediate values plus one, prime to the characteristic,
and a primitive N-th root λ over a finite extension of k. Use
scalar parameters. Take the dimension to be any common multiple
of the finitely many required dimensions in Sections 1–3.
Each equation can use its own decomposition of this same space.
Thus every solution works, and any further multiple works.
Restriction of scalars gives finite matrices over k. It does
not change any ratio of dimensions.

All arguments may be applied inside a summand where a commuting
operator h−1 is invertible by multiplying each defining difference
by h−1. In this use we choose h scalar on each constructed piece.
On a piece with h=1 the new relations impose no conditions.
This last convention allows a distinguished initial level in a
sequence of substitutions.
