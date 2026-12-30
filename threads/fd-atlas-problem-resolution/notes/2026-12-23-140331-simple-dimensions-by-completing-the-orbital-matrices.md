# Simple dimensions by completing the orbital matrices one shape at a time

Date: 2026-12-23T14:03:31+09:00
Agent: Codex
Status: proved/agent

For [FDA23-027](../status/FDA23-027.md), let k be algebraically closed
of characteristic p > 0. We give an integer triangular recurrence for
all dim D^λ. Its coefficients are obtained from intersection matrices
of ordered set partitions, over the prime field, by a single sequence of
linear completions. At bounded distance from the first row, the entire
coefficient calculation has size bounded independently of n and p.
Only small-tail partitions up to the requested distance are needed.
The same procedure computes a functor needed for first extensions.

Use the notation and [factorization properties](2026-12-23-140331-factoring-permutation-maps-through-the-larger-shapes.md) of the preceding
note. In particular E is the orbital algebra for one representative M_λ
of each partition, V the module whose components are the word spaces,
and e,f the new and previous idempotents at a step, with R = fEf.
Full V is used for the proof only.

## The recurrence

For each label ρ start a column T_ρ at shape ρ, with zero spaces above
it and k in that position. Let e act there by identity and all products
through earlier positions act by zero. Extend every previously started
column U at each new position λ as follows.

Compute from the orbital composition table

    H = eEf ⊗_R U,     C = Hom_R(fEe,U),
    q : H → C,         q(x ⊗ u)(b) = (bx)u.

These are explicit vector space quotients by balancing relations and
solution spaces of linear equations for each orbital basis element of
R. For f = 0 use zero spaces. Choose any linear section s of C → coker q.
At λ the new space and the maps from and to the old positions are

    W = H ⊕ coker q,
    x u = (x ⊗ u,0),      b(h,z) = (q(h)+s(z))(b)
    for x ∈ eEf, b ∈ fEe.

For a new endomorphism write it as a scalar multiple of e plus a sum
of products xb and use the indicated actions. Its scalar and one such
sum are found from the orbital multiplication table by linear equations.

Set a_{λρ} equal to the dimension in position λ of the column from ρ.
In particular a_{λλ} = 1, and for ρ preceding λ we used

    a_{λρ} = dim H + dim C − rank q.

The dimension formula is

    d_λ = n! / ∏_i λ_i!  −  ∑_{ρ preceding λ} a_{λρ} d_ρ.          (1)

One can skip every column with non-p-regular label. All assertions about
columns below refer to retained columns. Equivalently use just the test
d_ρ > 0 to start a column. Only the coefficients in (1) use prime-field
linear algebra. The recurrence itself is over the integers. For example
for n ≥ 2 there is only one old column at (n−1,1). Its q is multiplication
by n between lines, from the total sum and constant vector. Thus the
dimension for (n−1,1) is n−1 if p does not divide n and n−2 otherwise.

## Proof and meaning of the columns

Write the old part of V as U_total. By the factorization properties we
have an injection H_total → eV and a surjection eV → C_total whose
composite is q_total. For any such pair of maps, choose lifts of
s(coker q_total) and a complement to the image of ker q_total in the
kernel of the surjection. This identifies eV with

    H_total ⊕ coker q_total ⊕ D^λ,

where the last summand denotes a space lifting the residual quotient.
The injection and surjection become exactly those in the recurrence,
with zero components on this last summand. This follows by taking
images in C_total and then comparing kernels. Products through the old
positions and e determine all of eEe. In particular the described
action is well-defined and independent up to isomorphism of the
splittings. There is no assumption that an arbitrary representation
of R extends by these formulas.

The construction on U_total respects direct sums by choosing the
splittings block by block. Beginning with the first position and
inducting, this proves that the actual restriction of V at every step
is the sum of the T_ρ with multiplicities dim D^ρ. It proves (1), since
the word space has the indicated multinomial dimension. A retained
column is indecomposable. Its restriction before an extension step was
indecomposable, so any new splitting would have a nonzero summand
supported only at the new position. Such a summand would be killed by
all b and disjoint from the images of all x, impossible since ker(W → C)
is contained in H. The different columns stay distinct by their first
nonzero positions.

For the full list the commutant End_E(V) is kG acting by its group
action. Indeed V = E e_ω and e_ω E e_ω = End_G(kG) = (kG)^op.
Equivalently the group action commutes with E and is faithful on the
regular summand, accounting for the full dimension. By Krull–Schmidt
the semisimple quotient of this commutant is the product of the full
matrix algebras on the multiplicity spaces. More explicitly the functor
taking the residual quotient at λ vanishes on all columns except T_λ
and takes that column to k. Each endomorphism of T_λ acts there by its
residue scalar (the endomorphism ring is local with residue k). Hence
D^λ carries exactly the simple action of the indicated matrix factor.
This proves that the nonzero quotients are simple, pairwise distinct and
exhaustive.

In particular the first column T_{(n)} computes the application of a
primitive idempotent ε of kG for the trivial representation, on **every**
permutation space and all orbital maps between them. Take the projection
onto this column in the full decomposition. It lies in End_E(V), acts
on the trivial line by 1, and its image on V is precisely this column.
The choice is immaterial up to isomorphism of the data. On arbitrary
G-modules the functor M ↦ εM to vector spaces is exact, by applying
the projection to a lift. In particular it preserves sums and
intersections of submodules, kernels, images and subquotients. It acts
as the identity on a space with trivial G-action.

## Uniform size and polynomial formula

Call n−λ_1 the tail size. The shapes of tail size at most r form a
prefix. For n ≥ 2r they are indexed by all partitions of all integers
from 0 through r, with a leading part inserted. The tables between any
two have at most r positions outside the first row of either word and
hence at most 2r outside the common first cell. Specifying all cells
except this one gives a list independent of n. In composing two maps,
first assign the middle letters to the cells other than the common first
cell of the outer pair. There are fixed finite choices. Inside that
cell only j ≤ r positions can carry nonfirst middle letters. Their
contribution is a fixed multinomial times binom(n−c,j), where c ≤ 2r
was the number of positions outside that cell. Use zero for an
impossible choice. This also handles small n where a three-way table
does not fit.

Let P_r be the least power of p **strictly greater** than r (P_0 = 1).
The composition table over k therefore depends only on n modulo P_r,
by multiplying (1+X)^{n−c} by 1+X^{P_r} in characteristic p. The strict
inequality matters at powers of p, already for the scalar n at r = 1.

For n > 2r the retained labels are fixed: the leading part is strictly
larger than every tail part. With each residue class of n use the
matrix A = (a_{λρ}) from the recurrence once. In that class

    d_{(n−d,α)} = ∑_{β} (A^{-1})_{αβ} (n)_{|β|} / ∏_i β_i!,       (2)

where α has size d ≤ r, β ranges over retained tails of size ≤ r,
and (n)_j = n(n−1)…(n−j+1). The inverse here uses only retained rows
and columns, with tail indices understood. It is an integral unitriangular
inverse. Formula (1) also applies at small n, including equal first parts.
For (2) one can take r = d. This computes all the coefficients without
sampling any simple dimensions. The number and sizes of the finite-field
systems are bounded solely in terms of r: the orbital table sizes have
such a bound, and at each of the boundedly many steps the new dimension
is at most (dim eEf + dim fEe) times the total previous dimension
for the given column.

For arbitrary n the same argument uses exactly its own prefix with no
stable-range assumptions. One may always use r = n−1. The cost can be
large as r grows. This is a coefficient recurrence, without an assertion
of polynomial complexity in the number of boxes for unrestricted shapes.

## Relation to existing methods

The classical rank of the Specht form is another algorithm for the
simple dimensions, see e.g. [Lübeck's tables and explanation](https://www.math.rwth-aachen.de/~Frank.Luebeck/data/SpechtGram/index.html?LANG=en).
The comparison of bounded-tail permutation categories and eventual
quasipolynomiality are part of [Harman, arXiv:1509.06414v3](https://arxiv.org/abs/1509.06414v3),
source lines 515–546, 601–658, 665–697. We use this perspective.
The proof here obtains the coefficients and the action on one
specified column directly by the linear completion, including when
p = 2. It proves the period bound used here directly. In particular
the displayed ceiling-log period at source lines 339 and 535 would
miss the extra digit for r a power of p.
