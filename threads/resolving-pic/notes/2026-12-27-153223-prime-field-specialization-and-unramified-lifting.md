# Prime-field specialization and unramified lifting

Date: 2026-12-27T15:32:23+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

For a contravariantly finite resolving subcategory of finite left
A-modules write T for a generator of its relative injectives. Use
the [geometric count](2026-12-27-114214-a-characteristic-free-adjoint-trace-theorem-and-resolving-counting.md).
The two geometric lists are the simple types of A and End(T) after
base change to an algebraic closure.

**Real specialization.** For every real pair there are pairs of the
same algebra dimension over prime fields of arbitrarily large
characteristic p ≡ 3 mod 4 with Frobenius acting on both geometric
lists exactly as complex conjugation did. Thus the count discrepancy
is unchanged. One may take a set of primes of positive natural density
among the primes. Every residue field on the two lists has degree
one or two.

**Comparison in fixed dimension.** Fix d. The following universal
assertions in algebra dimension at most d are equivalent.

1. Counting holds over every field of characteristic zero.
2. Counting holds over all prime fields outside finitely many primes.
3. Counting holds over all finite fields outside finitely many
   characteristics.

The excluded set can depend on d. In 2 one can even exclude a set
of primes of natural density zero. The proof of 1 implies 3 only
needs 1 for finite unramified extensions of p-adic fields for all
sufficiently large p. No bound on the sizes of approximations enters
this direction.

## Selecting primes

Use the [finite-field model](2026-10-21-032103-separable-finite-field-reduction.md)
of /root/nakayama_extension with its stated inputs. It gives a normal
integral base of finite type over ℤ and a connected finite étale
Galois cover splitting the two centers. Each fiber has a complete pair
by the finite certificate, with unchanged algebra dimension and the
two lists given by the two permutation sets of the cover.

For the real assertion include the presentations of the semisimple
quotients as products of matrix rings over ℝ, ℂ and the real quaternions.
All three scalar algebras have fixed presentations over ℚ. After
inverting 2 the quadratic cover adjoining a square root of −1 thus
suffices. On any fiber the quaternion factors are central simple.
Each complex factor gives two geometric types interchanged by the
nontrivial element.

The coefficient domain admits a map to a real number field. In fact
its fraction field in ℝ is a finite separable extension of ℚ(t) for a
finite transcendence basis t. Choose a primitive element with monic
minimal polynomial f. The generators belong to the ring obtained
by adjoining this root to ℚ[t] localized at a single polynomial,
enlarging the denominator for the coefficients of f. Monic division
shows f is the only defining relation needed over that localization.
At the given t the chosen real root is simple. Take a nearby rational
tuple retaining opposite signs of f just before and after the root,
and keeping the denominator nonzero. Specialize at this tuple and
a real root of the resulting polynomial.

Take a finite Galois number field containing that field and a square
root of −1. Complex conjugation fixes the specialized coefficients.
Chebotarev gives positive density for its conjugacy class. Choose a
prime upstairs with this particular Frobenius element, omitting bad
denominators. The coefficients reduce into the prime field since
Frobenius fixes them. Its action on the square root of −1 gives the
congruence and both permutations.

For the general implication 2 implies 1 take a characteristic-zero
failure. Some group element has different cycle counts by the
[cycle lemma](2026-10-21-031851-etale-ascent-and-galois-cycle-counts.md).
Apply Serre, *Lectures on N_X(p)*, §9.3, Theorem 9.11, printed p. 137,
to its conjugacy class. See the [source record](2026-10-21-031949-chebotarev-specialization-source-check.md#qualification-of-the-alternative-serre-citation)
and local text lines 82–142. The base has fraction field finitely
generated over ℚ as required. The previous number-field usage is the
dimension-one case.

For base dimension b, the count of such closed points of norm at most
x is asymptotic to a positive constant times Li(x^b). After shrinking
before the application, the base is finite over an open of affine
(b−1)-space over a localization of ℤ, by Noether normalization on the
generic fiber and clearing denominators. Thus it has at most C q^(b−1)
points over any field of size q by a finite set of module generators.
Points of residue degree at least two contribute at most

    C x^(b−1) √x log₂ x

by counting prime powers. This is negligible. Degree-one points over
any density-zero set of primes contribute o(x^b/log x) by the prime
number theorem. Hence we find prime fields outside that set carrying
failures, as required.

## Lifting the algebra

For n≤d and j≤n take the affine scheme of unital associative laws
on a free module of rank n with the last j basis vectors spanning
a two-sided ideal J. Impose J^(n+1)=0 and include coordinates for
a separability element of the quotient with its defining identities.
Every algebra in the question over a finite field occurs by using
the radical for J.

Outside finitely many primes every finite-field point of these
schemes lifts to the complete unramified DVR of that residue field.
Indeed stratify each reduced generic fiber by smooth locally closed
subschemes over ℚ using the smooth locus and Noetherian induction.
Refine to finitely many standard smooth charts. Spread these locally
closed embeddings and chart presentations out by clearing finitely
many denominators. They cover after further localization, since the
uncovered constructible set has constructible image in Spec ℤ missing
the generic point, by Chevalley's theorem. A point therefore belongs
to a chart over its own residue field. Lift one power of the uniformizer
at a time using the invertible Jacobian minor in that chart, and use
completeness. This argument needs only a cover on points.

Write O for this DVR, K for its fraction field and Λ for the lifted
algebra. After finite unramified extension the lifted quotient is a
product of matrix rings over the new DVR. Indeed split its special
fiber and lift a complete orthogonal system of primitive idempotents.
Each corner is free, of rank zero between blocks and one within a
block. Lift matrix units to and from a first idempotent in each block,
rescaling by units to get inverse isomorphisms. The resulting matrix
units give the assertion. Thus the generic projective permutation is
inflated from the residue permutation.

## Lifting the pair and the second permutation

Use the [bar lifting argument](2026-12-27-105503-marked-lifts-and-large-characteristic-in-fixed-dimension.md#lifting)
over O itself. The obstruction groups for prescribed lattice
approximations and rigid lifts vanish independently of splitness.
It gives a complete generic pair with core generated by the generic
fiber of a lift T_O of T. The algebra Γ=End_Λ(T_O)ᵒᵖ reduces to
End_A(T)ᵒᵖ by Ext comparison.

Pass to a finite Galois extension of K splitting both generic lists
and with residue field splitting both special lists. The decomposition
map for Γ takes the generic simple group to the special simple group
by reducing stable lattices. In these split bases the multiplicities
are the dimensions at lifts of representative primitive idempotents,
so it is well defined and Galois equivariant with action through the
residue group on the target.

It is onto by the [comparison of lattice groups](2026-12-27-105503-marked-lifts-and-large-characteristic-in-fixed-dimension.md#comparing-the-lattice-groups).
Indeed after this extension take a basic corner using the lifted
idempotents. Its quotient by the lifted nilpotent ideal is a product
of copies of the DVR. The special pair extends by separability and
the extended lift is the lift for that pair by uniqueness. Repetitions
in the generator do not affect the comparison by Morita equivalence.
That comparison says that lattice reduction for Γ is an isomorphism
and factors through the generic group.

By geometric counting the two ranks coincide with the respective
geometric projective counts, which agree by the lifted quotient.
This gives an equivariant isomorphism. The generic action on the
core labels thus factors through the residue group, and the cycles
agree by fixed-point traces of powers of a generator. In particular
the two ordinary counts are preserved individually. This proves
1 implies 3, and 3 implies 2 is immediate.

The comparison leaves open whether the two cyclic permutation
characters of a pair agree with one another. The lifted field K need
not admit a real embedding.
