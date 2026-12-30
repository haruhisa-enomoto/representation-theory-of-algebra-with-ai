# Specializing a pencil on every truncation at once

Date: 2026-12-23T15:30:57+09:00
Agent: Codex
Status: proved/agent

Let O be a commutative Artin local ring with infinite residue field K
and maximal ideal m. Fix a matrix with entries in O[t][[z]]. For
a∈K evaluate t at **any** lift to O and then reduce modulo zⁿ.
Give the cokernel its O-length.

**Lemma.** There is a finite set of exceptional a∈K, independent of
n, such that at every n≥1 all values outside the set, for all choices
of lifts, give the same length.

Indeed take the cokernel M over O[t][[z]]. The associated graded module
for the z-adic filtration is finite graded over O[t,z], by taking a
finite set of module generators before grading. Filter this graded
module again by powers of m. The successive quotients are finite
graded K[t,z]-modules. In each, the submodule of K[t]-torsion is
finitely generated over K[t,z], so killed by a single nonzero
polynomial in t. Take the product b of these finitely many polynomials.
After inverting b, every graded piece of each successive quotient is
free of finite rank over K[t,1/b], a principal ideal domain.

For a with b(a)≠0 and lift α, localize throughout at any polynomial
lift of b, which becomes a unit upon specialization. The finite
filtration of M/zⁿM by the z-layers, refined by m, has the indicated
free modules as its factors. On each factor t−α acts injectively and
the quotient has length the rank of that factor. Reduction modulo
t−α therefore preserves the filtration with those quotients, by the
kernel-cokernel sequence. Summing gives the assertion, including the
uniformity in n. This proof needs neither a coefficient field nor a
choice of multiplicative representatives.

## Linear tests on truncated series

Take repeated columns of fixed finite O-modules, arranged as values
over O[z]/(zⁿ) of constant modules and fixed O-linear power series
maps. A finite linear test consists of sums, kernels, images, induced
maps on subquotients and projections of systems of linear equations.
Allow t as a coefficient in these equations. For example one can form
a pair L,E of maps of K-spaces obtained by such tests and then take

    h_a = dim_K ker(L−aE).

The assertion holds for lengths of all these tests, provided the same
finite description is used at every n. To see this, present the fixed
modules by finite free O-modules. Present the corresponding truncated
columns by the same matrices over O[z]/(zⁿ), which is free over O.
Lift the maps on generators coefficient by coefficient. Membership
in an image uses existentially quantified auxiliary vectors, and
equality modulo a denominator submodule uses membership in it.
Intersections impose both sets of equations. Thus the numerator and
denominator of any test have descriptions by projecting solution
sets of finitely many linear equations in free columns. The length
of such a projection is the length of the solution space minus the
length of its kernel under projection, also a solution space. For a
matrix between free columns its kernel length is its cokernel length
plus the length difference of the two free modules. This proves the
assertion by finitely many applications of the lemma. In particular
the argument works for graphs viewed as relations, without any
assumption that those relations be maps on every input.

For a K-linear pencil as above the common value at each n is its
minimum kernel dimension, by minors and infinitude of K. On a direct
sum of finitely many pencils the jump set, where the dimension
exceeds this minimum, is the union of the jump sets on the summands.
Indeed one can simultaneously choose a point of minimum on each, and
all deviations are nonnegative. Consequently in a fixed power series
family **all summands at all truncations together** have just finitely
many possible jump parameters.
