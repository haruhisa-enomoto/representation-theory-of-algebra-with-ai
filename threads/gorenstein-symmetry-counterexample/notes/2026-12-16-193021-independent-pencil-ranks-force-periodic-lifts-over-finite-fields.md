# Independent pencil ranks force a periodic lift over finite fields

Date: 2026-12-16T19:30:21+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

The existence of a fully faithful lift involves one complex and
an isomorphism to its translate, sharing all the differentials.
Here we reduce the search with a fixed size bound to finitely many
ordinary linear matrix pencils. Each rank can be optimized separately.
The passage back to a single periodic complex uses the
Hrushovski–Lang–Weil theorem.

Let A be split basic finite-dimensional directed over a field k
and F=C⊗_A− exact, fully faithful and preserving first extensions
on finite left modules, with positive multiplicity matrix T.
Use the [periodic partial diagonal criterion](2026-12-16-172423-a-fully-faithful-lift-through-degree-three-is-a-periodic-partial-diagonal.md),
with

    Γ X = Q⊗ᴸ_A X⊗ᴸ_A C,             Q=Hom_{right A}(C,A).

Use homological degrees and write S_i for the vertex simples. Fix
the beginning Q₂→Q₁→Q₀ of a minimal projective bimodule resolution
of A and V=ker(Q₂→Q₁). Fix two finite projective bimodules H,W
and use the affine family of complexes

    X(D) = [ W ─D→ Q₂⊕H → Q₁ → Q₀ ],        D ∈ Hom_{Aᵉ}(W,V⊕H).       (1)

The rightmost degree is zero, and H maps to zero. The size bound
means that degrees 2 and 3 of a **minimal** complex have at most
the symbol multiplicities b₂,b₃ of Q₂⊕H,W. The symbol for (i,j)
is Ae_j⊗ₖ e_i A. Prescribe the Euler matrix

    χ = counts(Q₀−Q₁+Q₂+H−W).

Assume TᵗχT=χ. One can instead use any fixed power of F satisfying
this assumption throughout. Put

    M_{ijm}=Homₖ(F^m S_i,F^m S_j)        with its two A-actions,
    e_{ijm}=min_D dim H² Hom_{Aᵉ}(X(D),M_{ijm}),                         (2)

where the minimum uses the algebraic closure. This is an ordinary
generic matrix rank calculation. Take the dimension of the degree-two
term, subtract the rank from degree one and subtract the **maximum
rank** of precomposition by D into degree three. Only the last
matrix varies, linearly.

**Theorem.** There is a computable finite bound m₀, uniform for
fixed dimensions of the input tables and projective lists. Suppose
the data are defined over a finite field k. The following conditions
are equivalent.

1. For every pair i,j and 0≤m≤m₀,

       e_{ijm} ≤ b₂(i,j).                                              (3)

2. These inequalities hold for all m≥0.
3. Over some finite extension of k there is a partial diagonal
   X with Γ^l X≃X for some l>0, Euler matrix χ and all its
   iterates within the size bound.

Furthermore, one may find X over the algebraic closure with
Γ^r X isomorphic to a Frobenius conjugate of X, with r fixed on
a component cycle in the proof. There is no size bound on l
asserted by (3). Neither a common optimizing D, nor a chain
comparison, nor a field extension has to be supplied for the tests.

Over **any** field the first two conditions are equivalent. They
are equivalent to the existence of an indefinitely bounded orbit
over a possibly transcendental extension. For data over ℚ with
these dimensions and reductions satisfying the hypotheses, the
inequalities in characteristic zero hold exactly when condition
3 holds at almost all primes, equivalently at infinitely many
primes. We do not infer a periodic point in characteristic zero.

Under the additional recognition and unimodularity hypotheses
of [the lift criterion](2026-12-16-172423-a-fully-faithful-lift-through-degree-three-is-a-periodic-partial-diagonal.md#5-applying-the-criterion-at-an-arbitrary-period),
condition 1 over finite data yields an ordinary counterexample
over a finite extension. Restriction of scalars of that **ordinary
algebra** gives one over k, without a splitting assertion. Indeed
the trace pairing for the finite field extension identifies the
two dual bimodules, and projective dimensions are computed in
exactly the same module categories.

## 1. An elementary bounded dynamical system

Consider a partially defined self-map f of a finite disjoint union Z
of affine spaces, regular on each of finitely many locally closed
pieces of its domain. The whole domain need only be constructible.
Work over an algebraically closed field. Set

    Z₀=Z,                Z_{a+1}=closure f(Z_a ∩ dom f).               (4)

This is descending by monotonicity, so stabilizes. If the stable
set is empty there is no trajectory as long as the first index
where the set is empty.

If the stable set Y is nonempty, take the components of Y of
largest dimension. Each of them is dominated by a piece of
Y∩dom f of that dimension, hence by a dense open of one of
these same components. Indeed lower-dimensional constructible
sets cannot have image dense in a component of largest dimension.
Each source component has at most one dense piece in the partition,
with irreducible image closure. Consequently the top components
are permuted by dominant rational maps given by f on dense opens.
Take one cycle of length r. Restrict to a nonempty open on which
all r steps follow the specified pieces. The generic point gives
an infinite trajectory over a field extension, since dominant
maps send generic points to generic points.

When the pieces and maps are defined over a finite field, take
a finite extension 𝔽_q defining the components, the cycle
and the opens just used. On a nonempty open of the initial
component Y₀ the map f^r is a dominant morphism into Y₀.
Apply the Frobenius intersection theorem to its graph over
this open. The graph is irreducible, has both projections
dominant and the first a quasi-finite immersion. Thus for all
sufficiently large n there is x in the open over the algebraic
closure with

    f^r(x) = Fr_{q^n}(x).                                              (5)

Here Frobenius raises coordinates to the indicated power.
This is the dense-correspondence corollary in
[Shuddhodan–Varshavsky, The Hrushovski–Lang–Weil estimates](https://arxiv.org/abs/2106.10682v1),
local arxiv-source.tex lines 462–465, crediting Hrushovski and
Varshavsky. All the Frobenius conjugates follow the same open
conditions. Since x has coordinates in a finite field, it is
periodic under f. The same argument permits deleting a prescribed
proper closed subset of Y₀, so these points are dense there.

## 2. Effectivity and uniformity

At each step (4) is a finite elimination. Write the graph over
the old closed set as a finite union of locally closed sets.
Replace each inequation a≠0 by a new variable u with ua=1.
The closure of a projection is the zero set of the elimination
ideal, by the Nullstellensatz. Equality of the successive zero
sets can likewise be checked by ideal computations with one
additional inverse variable. These operations terminate over
effective fields.

The stopping index has a uniform computable bound for every
fixed finite-type family of the piecewise formulas over ℤ.
Here are details to handle changes of field. For an irreducible
closed part of parameter space do the finite computation through
stabilization over its function field. It is valid on a nonempty
open. Indeed retain all pivots, leading coefficients, reductions
of S-polynomials and expressions of Gröbner bases in the input
generators and conversely. After inverting finitely many nonzero
coefficients they specialize to exactly the same leading monomials
and correct bases. Use elimination orders for projected closures,
and include the ideal computations testing stabilization. This
proves the same bound on the open, allowing earlier termination.
Recurse on the closed complement with its finitely many irreducible
components. Noetherian induction gives a finite tree.

For an alternative purely algorithmic implementation avoiding
component algorithms over ℤ, enumerate finite computations by
branching on zero tests of coefficients, using rational expressions
in the parameters. Inconsistent branches are detected by whether
the ideal of the accumulated tests, including inverse variables,
contains 1 over ℤ. This is decidable by polynomial ideal membership
over ℤ, or by searching in parallel for an identity and for a
solution in a finite field. In the latter method every nonzero
finite type ℤ-algebra has a finite residue field, by the usual
field form of Zariski's lemma over ℤ. To recall the argument,
a field finitely generated as a ring in characteristic zero
would be a number field by Zariski's lemma over ℚ, yet a finite
list of its generators lies in its ring of integers with finitely
many rational primes inverted. In positive characteristic apply
Zariski's lemma over the prime field. If the finitely branching
computation tree were infinite, an infinite branch would be
realized over a field by taking a prime ideal containing all
its equations with inverse variables. The ideal is proper by
finite consistency. This would give a nonterminating instance
of a terminating computation. Thus the tree is finite.

## 3. The dynamical system on partial diagonals

Any complex with H₀=A and H₁=0, finite projective in degrees
0,…,3, has minimal terms in degrees zero and one exactly Q₀,Q₁,
and in degree two Q₂ plus an extra projective mapping to zero,
after changes of coordinates. This follows by successively taking
projective covers, as in [the presentation of a lift](2026-12-16-172423-a-fully-faithful-lift-through-degree-three-is-a-periodic-partial-diagonal.md#2-building-an-action-from-an-isomorphism-of-ordinary-complexes).
The minimal multiplicity at (i,j) in degree a equals

    dim Hᵃ Hom_{Aᵉ}(X,Homₖ(S_i,S_j)).

In particular every minimal complex of the fixed Euler matrix
inside the size bound is represented by (1). Add the same
omitted projective in degrees two and three with the identity
as differential, which is possible since the Euler matrices
agree. The lower summands are forced.

Applying Γ preserves projective terms and the partial diagonal
conditions by full faithfulness on modules and Ext¹. For the
latter, use Γ of X→A, whose fibre remains in degrees ≥2,
and the counit ΓA→A through degree one. The cohomology in
(2) counts precisely the minimal symbols of Γ^m X(D), by
adjunction. The Euler matrix is fixed throughout, so the bound
on degree two is equivalent to both bounds.

To make a deterministic partial self-map, use the disjoint union
of spaces of differential matrices for the finitely many allowed
minimal projective lists, with the fixed lower terms. No moduli
quotient is needed. The conditions of being a minimal complex,
with H₁=0 and H₀ the diagonal, are constructible. For the last
condition one may include an isomorphism of the cokernel to A
and eliminate, or use the fixed lower terms with variable
matrices and test for such an isomorphism by linear equations
and a determinant over the algebraic closure. Apply Γ, choose
a minimal representative by a fixed order of Gaussian eliminations,
and proceed only when the resulting lists are inside the bound.
All these computations are piecewise regular. For instance
a nonzero scalar entry modulo the radical between copies of the
same indecomposable projective gives an isomorphism component.
Invert by a finite radical series, cancel the pair and continue.
The projective decompositions for Γ can be chosen by splitting
the fixed right-projective C using bases of its tops. All
dimensions of matrices here are bounded by the input sizes
for a single step. This gives the family of §2 over ℤ, with
the structure constants and selected bases as parameters. One
may define the partial map to stop on invalid tables.

Take m₀ at least the stabilization index in (4). For any finite
list of tests in (2) each minimum is reached on a dense open
of the **same affine space** of D, as rank is maximal on an open.
Thus they are reached simultaneously over an algebraic closure.
Condition 1 gives a trajectory of length m₀ starting at the
minimal complex of such a D. It follows that the stable set
is nonempty. Section 1 gives an indefinitely bounded orbit and
in the finite-field case a periodic one, with (5). Forgetting
the matrix bases gives the required isomorphism of complexes.
Conversely any indefinitely bounded orbit over an extension
gives (3) at every stage by padding its initial minimal complex
to (1). Generic rank is unchanged by field extension. This
proves all the claimed equivalences.

Finally for fixed rational input the finite list through the
uniform bound involves only ordinary ranks and generic ranks
of fixed rational matrices and pencils. After omitting finitely
many primes these are unchanged by reduction, by a nonzero
minor and the vanishing of every larger one. This proves the
arithmetic conclusion. The argument gives a decision for a
specified bound on the sizes of the minimal terms, allowing
unbounded period and finite extension. It gives no bound here
on how large those minimal terms must be when a lift exists.
