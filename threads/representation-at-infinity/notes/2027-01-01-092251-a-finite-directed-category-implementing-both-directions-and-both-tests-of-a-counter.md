# A finite directed category implementing both directions and both tests of a counter

Date: 2027-01-01T09:22:51+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

## 1. The two adjoint requirements

Fix a field k. We work with left dg modules and derived
functors, with cohomological shifts. There exists a finite
directed dg algebra B with scalar diagonal and proper objects
X_n for n≥0 such that

* different X_n are orthogonal in every degree,
* H⁰ RHom(X_n,X_n)=k and the whole graded endomorphism
  algebra is finite dimensional local modulo a nilpotent
  ideal with quotient k, uniformly bounded in size and
  in range of degrees,
* the total dimensions of their cohomologies are
  Θ((1+n)⁶), supported in a common finite range.

More precisely the graded endomorphism algebra, on
forgetting its grading, is local with that quotient.
There are **five perfect bimodules** with tensor functors F
and left adjoints G implementing respectively

    identity,   U:n↦n+1,   D:n+1↦n,   Z:0↦0,   P:n+1↦n+1               (1)

on the X_n. For each partial bijection a in (1),

    F X_n ≅ X_{a(n)}       on the domain,     zero otherwise,
    G X_m ≅ X_{a⁻¹(m)}     on the range,      zero otherwise,

and the counit G F X_n→X_n is invertible on the domain.
These are conditions in the whole derived category, including
the two vanishing assertions. All five pairs work on **the
same** marks. We will use them in tensor products and finite
sums for [reversible rules](2027-01-01-092052-a-reversible-counter-with-a-fixed-orbit-of-undecidable-membership.md).

The construction is over the prime field, and persists under
every scalar extension. The marks are computable from n.
The fixed finite lifts may be chosen once for that prime
field. No algorithm to find the lifts uniformly in the
characteristic is needed here.

We use three earlier proofs, all with status proved/agent.

* [The signed orbit via two orderings](../../auslander-reiten-counterexample/notes/2026-12-12-123127-a-direct-finite-field-refutation-by-comparing-two-shifts.md),
  §§2–6. We use only the square there, before the additional
  arrow that changes the sign of a self-map.
* [The three-copy lift](../../auslander-reiten-counterexample/notes/2026-12-16-155337-three-tensor-factors-let-an-adjoint-return-a-ray-and-kill-its-origin.md),
  §1, with additional vanishings specified below.
* [The eleven-vertex auxiliary](../../auslander-reiten-counterexample/notes/2026-12-12-120644-an-eleven-vertex-auxiliary-removes-class-tests-from-the-returning-lift.md)
  W, with its mark Z_* and perfect bimodule J of class
  zero. Its mark has graded self-maps k in degrees 0 and
  −1 only. Tensor by J and its right adjoint fix Z_* with
  invertible counit, via the diagonal summand.

The point is that forward iteration alone would suffice
for ordinary projective dimension but would leave an
obstruction to dualizing the resolution. The inverse
rules here act by the actual adjoints, including at the
zero branch.

## 2. Two disjoint localizations

Let C be the square of §3 of the signed orbit proof,
on the three blocks

    A⊗A₀   ←   A₀⊗A₀   →   A₀⊗A.

Here A₀ uses the **common** matrix equations of §§4–5
there, A adds the full equation g=1. Use the complete
correction term C p m π₁ C of that proof in its own
matrix notation. The marks N_n have the same marked
cycle P_n in both coordinates, with identity transitions.
These are actual degree-zero modules over the finite
nonpositive dg category C. Their dimensions are Θ((n+1)²),
since they use finitely many layer copies of the two
coordinates of dimensions 1,n and include the two state
coordinates together. They are pairwise orthogonal in
every degree and have self-maps just k in degrees 0,3.

Initially take the localization of C inverting the links,
the specified invertible matrices and the two transitions
of the square. On cohomology, diagrams in this chart are
commuting pairs of full ordinary actions since each
coordinate occurs on a full face. The insertion of a
state in both coordinates gives an equivalence from
this chart to the further localization at the image
tests of §6 of the signed orbit proof. These force r=0
in the two coordinates on cohomology. Here r is the
root block of the cycle matrix. Under this equivalence
N_n goes to N_{n+1}. The equivalence is for unbounded
categories with the usual enhancements by §§4,6 there.

Define the **zero** chart by killing all spaces with
a state coordinate on the initial chart and requiring
the root matrix r invertible on both coordinates.
On the heart only the roots remain, with g=1 and
r=r² invertible, so every object is a sum of N₀.
The same holds for the cohomologies of arbitrary local
objects. Denote its fully faithful inclusion by z.

Define the **positive** chart by two further matrix
tests in each coordinate of the insertion image chart.
For an ordinary full action V there, require

    RHom_{A₀}(P₀,V) = RHom_{A₀}(V,P₀) = 0.                            (2)

We mean the tests on ordinary cohomology modules,
including arbitrary dimensions. They are invertibility
tests of finite matrices in the letters of V. Indeed,
in the three-term derivative calculation of §4 there,
the initial vertex-map slot from P₀ is just the root
space of V. It eliminates the variation of r by r−1,
a unit. The remaining variation slots are the root
variation of g and two columns entering states, those
of W and Z in the matrix notation. The defect slots
are the root and two state rows of the root column
of the comparison. The other equation has no column
since the source state space is zero. Thus one tests
the remaining square operator from the root and two
state spaces to the same sum. In reverse one uses
the dual of the analogous operator on rows (variations
of g, the root row of W and m). The vertex map again
eliminates the variation of r. A linear map of arbitrary
vector spaces is invertible iff its algebraic dual is.
Everything here is finite matrix arithmetic in the
action letters since P₀ has scalar root and zero states.
The equations tested in (2) omit the pin, as required.

These tests pass at every P_j with j>0 by the common
column of the table in §3 of the signed orbit proof.
Both the positive chart and its preimage by insertion
are localizations by perfect tests on C. Indeed one
uses the matrix cones on the layered projectives as in
§4 there. In the preimage substitute the insertion
formulas into the tests. They use finite sums and
products, and the inverses already required on the
chart, which may be cleared by block matrices. Insertion
commutes with cohomology on these charts. Denote
the two inclusions, identifying the chart categories
by the equivalence, by

    u,v : D(S) → D(C),          u M_n=N_n,       v M_n=N_{n+1}.

Thus v has positive image. The symbol D(S) allows the
dg category with compact vertex generators of the
localization.

**Orthogonality of the whole charts.** The images of z
and v have zero maps in both directions in every degree.
First take ordinary objects. Maps between the two diagrams
are computed by the homotopy pullback of the three block
mapping complexes. Each block has at least one common
coordinate. First computing the map complex in that
coordinate gives zero by (2), with the remaining actions
retained. More explicitly for source N₀ each evaluation
in the other coordinate selects a summand on the target
and either the root or zero on the source. The matrix
inverses commute with the other coordinate projections. For the remaining finite diagonal resolution
one takes finite sums, summands and cones of the first
calculation. For target N₀ use the reversed calculation.

This works with any multiplicity space on N₀. In
the source it gives products of copies and in the
target one applies Hom of the invertible operators
into that multiplicity space. This proves both
vanishings on the hearts. The truncation argument
of the same §4, first for bounded objects and then
by the indicated limits in the target and colimits
in the source, proves orthogonality on arbitrary
objects. Both sets of tests are on cohomology so
all needed truncations stay in the respective images.

## 3. Simultaneous vanishing on excluded inputs and outputs

We explain the additional freedom in the three-copy
lift used here. Let a,b be two chart inclusions with
common source and perfect localization tests, and put

    K_∞ = a bᴸ,

the bimodule of this composite with bᴸ the left adjoint
to b. We want tensor by a finite K to play the role
of the **left adjoint** G, carrying b-marks to a-marks.
Allow an excluded chart on the a side orthogonal in
both directions to a, and likewise on the b side to b.
Either exclusion may be empty. These excluded charts
also have perfect localization tests. Then in the
three-copy lift one may require both

* K to vanish by extension along the excluded output
  localization in all three output variables, and
* K to vanish by extension along the opposite of the
  excluded input localization in all three input
  variables.

An empty exclusion imposes no condition.

First K_∞ has the corresponding two single-copy
vanishings. In the output variable extension of a
to the excluded output chart is zero by orthogonality
and adjunction. In the input variable bᴸ kills every
excluded input. Tensor with the localized regular
bimodule on that side therefore vanishes, just by
applying the functor to all its columns. This proves
the right variable assertion as well.

The intersection of the two kernels on **bimodules**
is generated as a localizing subcategory by perfect
bimodules satisfying both. Indeed these are conditions
on different variables. Apply the two commuting
fibres of the localization units, keeping an unrestricted
coordinate unchanged. Their composite fixes the
intersection, preserves sums and triangles, and on
a generating vertex pair gives an exterior product
of fibres. Each factor is generated by its perfect
tests, using the dual tests on the right. Thus the
exterior products of tests suffice, with vertex
projectives on unrestricted coordinates.

For precision, in the proof of §1 of the three-copy
lift take the approximation A of K_∞ in that intersection,
using the preceding generators. The pair j K_∞ for the
**desired** a,b localizations has perfect sides by the
diagonal calculation in §2 of that proof. Its identity
thus factors through j A for a single such perfect A.
Use for the smaller category of perfect objects H there
the objects satisfying the two three-copy vanishings
above. If any one exterior factor is A these vanishings
hold, irrespective of the other two factors. Hence
all the bifunctors with one fixed factor in the proof
there are defined, denominators still go to denominators
and the three projectors commute in the corresponding
quotient.

Tensor with J of class zero and use the same cone
argument to lift before idempotent completion. We
obtain a perfect K on

    B=C^{⊗3}⊗W

with the two desired sides of K_∞^{⊠3}⊠J and with both
excluded extensions zero, leaving W unchanged in all
localizations. This is exactly the three-copy argument
with the specified smaller category. In particular
there is no claim about compact generation for an
intersection in the same variable.

Set G=K⊗_B− and F=RHom_B(K,−). The excluded input
vanishing gives G=0 on the excluded input exterior
marks by tensor associativity. The excluded output
vanishing gives F=0 on the excluded output exterior
marks by adjunction. On the desired marks, for
a common chart object M with proper images,

    G ((bM)^{⊠3}⊠Z_*) ≅ (aM)^{⊠3}⊠Z_*,
    F ((aM)^{⊠3}⊠Z_*) ≅ (bM)^{⊠3}⊠Z_*.

Indeed these values are computed on the corresponding
input and output restrictions. For the right adjoint,
mapping from any object into its value amounts to
mapping from the tensor into the a-mark. The output
localization reduces the tensor to bᴸ in each variable,
which gives the assertion by adjunction. The
identification is natural on the marked chart objects.
In particular F induces an isomorphism on all graded
self-maps of the indicated mark, by full faithfulness
of the charts and the diagonal summand on Z_*.

Precomposition with the counit is precisely this
map under adjunction. Since its source and target
objects are already isomorphic, the counit is
invertible. Both functors have perfect bimodules
by smoothness and properness of the finite directed
category.

## 4. The five operations

Use X_n=N_n^{⊠3}⊠Z_* in B. Take the following inclusions
for the right adjoint action, so F carries the a-marks
to the b-marks.

| F | a | b | excluded output | excluded input |
| --- | --- | --- | --- | --- |
| U | u | v | none | z |
| D | v | u | z | none |
| Z | z | z | v | v |
| P | v | v | z | z |

The identity uses the diagonal. The table and §3 give
(1) including both zeros in every partial case. The
graded map assertions follow by exterior products.
The self-map algebra of each N_n has the square-zero
degree-three generator, and that of Z_* the square-zero
degree-minus-one generator. Their exterior product
has nilpotent augmentation ideal with quotient k and
no nontrivial products of total degree zero. The
dimension and range bounds follow immediately from
the square and the fixed auxiliary.

All constructions of the marks use finite matrices
over the prime field, and their dimensions and the
finite dg category do not depend on n except in the
indicated marks. After choosing the fixed perfect
bimodules and finite cells there, all actions and
adjunctions on proper objects commute with extension
of fields by finite scalar extension of the calculations
(termwise scalar extension, also for infinite field
extensions). Thus the conclusions do not require
any further choices indexed by n.
