# One finite presentation for every enumerable list of rational vectors

Date: 2026-12-24T06:00:37+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let Q₀ be the set of finitely supported sequences in [0,1] with
rational entries, indexed from 1. Fix an effective universal list
W_e of computably enumerable subsets of Q₀. Let C_e be the rational
convex hull of W_e, using only finite combinations. Allow the empty
set. Each C_e is itself computably enumerable and every computably
enumerable rationally convex subset occurs.

## 1. Statement

Over every field k there is a single finitely presented k-algebra R
and computable lists of elements

    c_e   (e≥0),               p_j   (j≥1)

given by integer formulas, with the following properties on nonzero
finite-dimensional modules V. Write |V| for k-dimension.

1. The c_e act as orthogonal projections, finitely many nonzero
   on each V and summing to the identity. The p_j also act as
   orthogonal projections, with finite support on each V, and
   commute with the c_e. Here orthogonal means their pairwise
   products for distinct indices in a list are zero.
2. The set of all vectors

       (2^j rank(p_j|V) / |V|)_{j≥1},            c_e|V=1,               (1)

   is exactly C_e.
3. Without a condition on c_e, the possible joint vectors of all
   normalized ranks of the c's and the rescaled p's are precisely

       ((a_e)_e, Σ_e a_e x_e),       a_e∈ℚ_{≥0},  Σ_e a_e=1,

   using finite support and x_e∈C_e whenever a_e>0.

In particular a *limiting* condition of full relative c_e-rank
selects just the pointwise closure of C_e. The same holds for
any finite coordinate projection, taking the closure there.
Indeed the weight outside e tends to zero and all the x coordinates
are bounded by one. A detector merely failing to be invertible
outside e would not suffice for this assertion. All these statements
concern finite modules and their limits. The projections need
only have the indicated identities in finite representations.

## 2. A line of equally sized positions in any characteristic

Use the [binary tree equations](2026-12-24-052617-finite-matrix-identities-for-arithmetic-in-every-characteristic.md#1-recording-one-integer)
for carrying an integer parameter. The base g is a unit. On a
nonzero joint generalized eigenspace over the algebraic closure,
with g-value λ of order N, a parameter unit X for n has value
λ^n with n≥0 and n≤N−2 if N is finite. The tree enforces these
bounds even on further spaces invariant under its letters.
The integer is unique. Conversely any such scalar choice works
with sufficiently divisible dimension. Recall that auxiliary
letters of different trees need not commute with one another.
Impose commutations with the parameters being read.

We need equal multiplicities at d successive
positions, with d≥1 an integer in the arithmetic. Let D be its
unit, so its value is λ^d. Use a unit β, idempotents p,π and
two letters A,B with

    A=A(1−π),       B=(1−π)B,       BA=1−π,     AB=1−p,
    βp=pβ=p,        βπ=πβ=(D/g)π,    β A=g A β.

These commute with the global arithmetic parameters. Give β
itself a binary tree as a parameter in base g, with auxiliary
letters commuting with β and the global parameters. They need
not commute with A,B,p,π. Require also that β−D be invertible.

On a joint generalized space for the global parameters every
β-weight is now λ^i with i≥0 and i≤N−2 for finite N.
The maps A,B identify the complements of π and p, advancing
the weight by one step under A. Indeed β A=g A β and the two
identities for the inverse on those summands give the inverse
weight change under B. There is no full circuit of weights, even
if g has finite order. A first nonempty weight consists entirely
of p and has index 0. A last one consists entirely of π and has
index d−1. No other starts or stops can occur, by the support
equations for p,π and the missing weight at d. Thus all the
positions 0,…,d−1 occur and have equal dimension. This also
works for d=1.

Conversely take d spaces of the same dimension, with β scalar
λ^i on the i-th, first and last projections p,π and adjacent
shifts A,B zero at the missing ends. Choose the common dimension
divisible enough to put the required binary tree for β on each
position. This proves the assertion on equal sizes. The binary
tree requirement excludes extra cyclic summands in the one-letter
version of the equations.

## 3. Encoding a finite distribution

For x∈Q₀ put mass 2^{−j} x_j at j≥1 and the remaining mass at 0.
Choose a canonical nonempty finite word of nonnegative integers
with exactly these frequencies, by clearing denominators and
sorting. Let u be a natural number coding that word, of length d.
The predicate

    (e,u,d,i,v) :  u codes such a word for some x∈W_e,
                   d is its length,  0≤i<d,  letter i equals v

is computably enumerable. For given e,u the length and individual
letters are unique when the word is valid. By the
Davis–Putnam–Robinson–Matiyasevich theorem in the form used in
[the arithmetic construction](2026-12-24-051912-a-fixed-multiplication-table-with-one-parameter-for-successive-dimension-losses.md#2-forcing-nonnegative-integers),
see H. Pasten, [arXiv:2012.14054v3](https://arxiv.org/abs/2012.14054v3),
source lines 248–252, this predicate is the projection of the
nonnegative zeros of one fixed integer polynomial.

Use global unit parameters g,E,U,D for the base and e,u,d.
Give E,U,D trees, impose d≥1 by addition of one, and put the
line of Section 2 on the entire space. Require the three
parameters and g to commute with all letters, with the usual
exception that g is the scalar multiplier in the weight equations,
still commuting there. Use the
[arithmetic equations](2026-12-24-052617-finite-matrix-identities-for-arithmetic-in-every-characteristic.md#4-simultaneous-realization)
for the polynomial with parameters E,U,D,β,V' in that order.
Here V' is a unit for the letter, and the other existential
parameters are local to this arithmetic. These local parameters
and auxiliary letters commute with β, so the computation takes
place separately on its generalized weights. No such commutation
with A,B is imposed on them. Include a binary tree for V'.

These are finitely many letters and relations. On each nonzero
joint generalized space of g,E,U,D every position i on the line
carries the prescribed letter. To see this, decompose further
at i by the commuting local parameters. On every resulting
nonzero piece the polynomial equation is true on the integer
values by the cited arithmetic. Thus the word is valid and its
letter at that position is forced. By equal sizes the proportion
of the whole space at letter j≥1 is exactly 2^{−j} x_j.

For the converse choose a valid word. Choose witnesses to the
polynomial for every one of its finitely many positions. Choose
a finite order N prime to the characteristic and larger by at
least two than all integers and intermediate values involved.
Over a finite extension take a primitive root λ of that order
and use the corresponding scalar powers. The auxiliary equations
work at each position on arbitrary multiples of some dimension.
Take a common multiple, also sufficiently divisible for the global
trees and equations on the whole space. The required choices do
not conflict since the global parameters are scalar and each
auxiliary construction has its own letters. Restricting scalars
to k multiplies every dimension by the same integer. This realizes
the single word.

## 4. Exact selectors of full relative size

On a binary tree use its letters p,π,A₀,A₁,B₀,B₁ as in the cited
equations. For a word w let A_w be the product that follows its
letters from the root and B_w the product undoing it in reverse
order. For any r≥0 form

    χ_r = Σ_{|w|≤r} A_w p B₀^r π A₀^r p B_w.                            (2)

On a piece of depth n the middle p B₀^r π A₀^r p is p if n=r
and zero otherwise. For n=r the sum of A_w p B_w over the
tree is the identity. This follows by the direct decomposition
at each level into its two images and the inverse identities for
the B's. Thus (2) is **identity on the entire piece** when n=r,
zero on the entire piece otherwise.

Use χ_e for the tree of E to obtain c_e and χ_j for the tree
of V' to obtain p_j. This proves the assertions on projectors
and dimensions, including in the presence of generalized
eigenspaces. Ranks over the algebraic closure equal the original
ranks. Every finite representation therefore gives a rational
mixture of the listed words. Conversely arbitrary rational
mixtures result by direct sums with suitable multiplicities.
This proves all three assertions.
