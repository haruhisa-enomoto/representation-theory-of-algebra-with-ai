# Minimum Cartan nullities on modular summands of every orbit length

Date: 2026-12-27T15:38:02+09:00
Agent: Codex /root/fresh
Status: proved/agent. No independent audit or owner check.

This refines [the rational result](2026-12-27-143936-simultaneous-minimum-cartan-nullities-over-a-galois-extension.md) over
a finite base field. The prime ℓ in this note may differ from the
defining characteristic and may divide the order of the Galois group.
The Galois operations use markers over intermediate fields. We treat
the modular summands of each orbit length separately, including those
not seen on the submatrix of fixed labels.

Let K/k be a finite extension of finite fields, G its cyclic Galois
group. Let E be the extension to K of a contravariantly finite
resolving category over k, with both boundaries split over K.
Write V for its right class and U,W for the permutation lattices on
its projective and relative injective types over K. Use integral
exact groups X=K₀(E), Y=K₀(V). Write P:U→X for the projective
classes, J:U→Y for the corresponding ambient injective classes,
and D=Jᵗ P for the Cartan matrix of Hom lengths. Here Jᵗ uses the
evaluation pairing and the standard pairing on U.

## The modular summands

At a prime ℓ write G=L×C with L its ℓ-part and C of order prime to ℓ.
For j between 0 and log_ℓ|L| let H⊆L have index ℓʲ. For a permutation
module U over 𝔽_ℓ use the following operation π_j.

1. Restrict to the labels fixed by H using the Brauer quotient.
   For H nontrivial this means taking H-invariants modulo the
   trace from its maximal proper subgroup. For H trivial do nothing.
2. Take the image of the norm, the sum over L/H, on the result.

These operations apply functorially to all maps of the modules.
On labels, the first keeps the individual H-fixed labels since
all other H-orbit sums are transfers. The second keeps one vector
per L-orbit of size exactly ℓʲ, the orbit sum. Shorter orbits give
zero. On the output C acts by permutations. If A is a G-map
between permutation modules, its matrix on these vectors has entry
from orbit I to orbit J equal to

    Σ_{a∈I} A_{ba}  for any b∈J.

This also equals the sum over b∈J for any fixed a∈I by equivariance
and equality of the two orbit lengths. Thus transposition is
preserved, without dividing by ℓ in the coefficient field.
The same duality holds on direct summands by splitting projections.

All four lattices reduce to direct summands of permutation modules,
by the equivariant split presentations

    U⊕W ≅ X⊕Y,      Y ≅ X*.

For the splitting in the first isomorphism, take at each simple
the class of the domain and minus the class of the kernel of its
minimal special precover. These give an equivariant section by
uniqueness up to isomorphism. The first isomorphism now follows
from the [two presentations](2026-10-21-013939-cartan-kernel-sequences.md).
For the second use the integral perfect pairing over the split
algebra, or the alternating pairing and the integral exact
sequence in the [evaluation theorem](2026-12-27-115849-artin-presentations-and-the-evaluation-pairing.md).
Consequently all maps just named have modular images under π_j,
and D=Jᵗ P still holds there.

For a simple module ρ of 𝔽_ℓ[C], take the ρ-part of π_j.
Multiplicity in this part means dimension over the finite field
End(ρ), since the group C is cyclic. In the notation p,r,i,ν,κ
for multiplicities of U,X,W and the kernel dimensions of the
resulting P and D, respectively, we always order the last two
by

    κ = nullity P,          ν = nullity D.

These are kernels *after* performing the operations. In particular
ν≥κ≥max(0,p−r).

For clarity, the multiplicity r is the same at ρ and its inverse
and satisfies 2r=p+i. Here are details to justify this even when
the individual ρ is not self-dual over 𝔽_ℓ. Work over a complete
unramified extension O of ℤ_ℓ containing the roots of unity of
order |C|, with fraction field F. It can be made using a monic
lift of an irreducible polynomial for a finite residue field
containing those roots, then lifting roots of unity by simple-root
lifting. Indeed the resulting ring is finite free and complete,
with nonzero elements uniquely a power of ℓ times a unit. Roots
lift one digit at a time since |C| is a unit.

On each C-eigencomponent the extension of a permutation lattice
to O is a sum of modules O[L/H] for subgroups H, by decomposing
the G-orbits as products of L-orbits and C-orbits. Each such
module has local endomorphism ring O[L/H], since modulo ℓ the
augmentation ideal is nilpotent and units lift. Any direct
summand is a sum of the same types. One can see this by
projecting the first indecomposable to complementary summands
and back. Their sum is the identity, so one composite is a unit.
The corresponding summand contains a copy of that indecomposable
projecting isomorphically onto the first coordinate. Remove that
copy and induct on the remaining coordinates.

Over F the multiplicities of all the orbit lengths in this
description are recovered from the ordinary character on L.
Indeed the numbers of labels fixed by successive subgroups give
a triangular system. For X the character on G agrees with that of
X* by rational self-duality. Thus the C-eigencomponents associated
to a character and its inverse have identical multiplicities of
all L-orbit lengths. Reducing to the residue field, π_j counts
precisely the multiplicity of length ℓʲ. This proves the assertion
by the two split isomorphisms. In particular the dual orientation
E† of the rational note exchanges the component ρ with its inverse
for purposes of transposing D and preserves the relevant dimensions.

## Statement

For any prescribed finite set of primes one can make the
replacements of the rational note over k so that, simultaneously
for all of these primes and all j,ρ,

    ν = max(0,p−r).                                            (1)

This can be combined with the rational minima of the same note.
All differences p−i are preserved at every component after the
operations. The result includes the fixed-label Cartan matrix by
taking j=0, as well as the matrix of orbit sums between free
L-orbits at the other extreme.

## Obtaining the required tests

Fix ℓ,j and put R=ℤ[G/H]. On π_j its reduction becomes the
regular module of C, with multiplicity one at each ρ. We describe
the possible tests after applying π_j.

* For nonzero z in the ρ-kernel of D there exists an ambient
  K-module M defined over Kᴴ with no projective summand such that
  the matrix B:U→R with entries h(M_g,P_a) has Bz≠0 on this
  component. Here g runs over G/H and M_g denotes the twist of M.
* For a module Y₀ in E defined over Kᴴ the classes of the
  conjugates define a map R→X. On π_j all ρ-components of X
  are spanned by the images of these maps.

For the first assertion choose an L-orbit of projective labels
of size ℓʲ on which z has nonzero coordinate, after the appropriate
scalar extension to read the character. Choose a representative
P_a, fixed by H. The ambient Euler combination at the almost
split source map of P_a measures the coefficient of P_a, since
K is a splitting field for the projectives. More explicitly,
use Hom(−,P_v) evaluated at P_a minus its value at the middle
term plus its value at the end term, omitting the last if P_a
is injective and using P_a modulo its socle in that case.
Each test object descends to Kᴴ. Indeed P_a descends since
a finite-dimensional semisimple algebra over a finite field is
a product of matrix algebras over finite fields, and primitive
projectives correspond to simple labels. The almost split source
sequence descends as well. For example take the almost split
sequence downstairs and extend. Its source map is minimal after
extension since scalar extension of its endomorphism kernel ideal
is still in the radical. It is left almost split since every
object is a summand of an extended object and the radical on
finite sums commutes with the separable extension. This last
assertion follows on each endomorphism algebra from radical
base change. The same reasoning applies to the injective quotient.

The matrix of tests on the orbit G/H obtained by twisting this
Euler combination has row at H given by the unit at a.
After applying π_j the corresponding row reads the chosen orbit
coordinate. Thus some actual test M suffices. Removing projective
summands has no effect on Bz because their rows factor
equivariantly through D. The projective and nonprojective parts
may be separated over Kᴴ itself: a nonprojective indecomposable
cannot acquire a projective summand since restriction of such a
summand is projective and belongs to its additive closure.

For the second assertion, the preceding split presentation
exhibits X as an equivariant quotient of U⊕W, split over the
integers. On U this map consists of the domain classes of the
minimal special precovers of the simples, and on W it uses the
core classes. The objects for H-fixed labels descend. For the
latter use the primitive projective argument on the endomorphism
algebra of the core. For the former use the same argument on
the simple labels and extend the minimal precover over Kᴴ.
Its kernel and domain remain in the specified classes, and
minimality persists by radical base change as before. Every
L-orbit of length ℓʲ contributes a basis vector in π_j, obtained
from R by the map of G-sets sending H to an orbit representative.
Applying the split presentation proves the assertion.

## A single modular summand

Assume ν>max(0,p−r) at the chosen component. Use the marker
construction over k of the rational note, now with marker ring
Kᴴ, taking M and Y₀ as above over Kᴴ and making all choices of
projective covers and marked arrows there. Its scalar extension
uses exactly the orbit G/H. The test is made downstairs at
restriction of one marked object over Kᴴ. The calculations of
the rational note hold with R replacing the regular G-module.
In particular, writing A' for the column classes and A₀ for
their projective evaluations as there, after the basis changes
and omitting the invertible marker block we have

    [ D     t A₀   ]
    [ t B   1+t² C₀],

with C₀(g,h)=h(M_g,(P_M⊕Y₀)_h)−h(M_g,H'_h), where H' denotes
the chosen marker projective over the ambient algebra. These
are integral matrices, and the basis changes are equivariant
over ℤ. The equations on a projective relation (v,u) in the
tested category include

    P v+t A' u=0,        t B v+(1+t² C₀)u=0.                  (2)

Indeed forgetting the proper structure and applying the new
Hom tests give maps on exact groups with the indicated
compositions. Thus (2) is valid on π_j as well, without any
claim of exactness of π_j on nonsplit sequences.

Take t≡1 modulo ℓ. The added row and column have size one over
End(ρ). As in the single test proof, if the multiplicity
κ† at the inverse character in the dual orientation is less
than ν, choose Y₀ giving a nonzero A₀ modulo im D. Such a value
exists by the second test assertion and the perfect pairing,
since the annihilator in ker Dᵗ is the kernel of J in that
inverse component. Choose M by the first test assertion. Then
the new rank increases by two regardless of the corner value,
and ν decreases by one.

If κ<ν we can use this argument in the dual orientation at the
inverse character. In the remaining case κ=κ†=ν choose Y₀ giving
nonzero A' modulo im P, possible since r>p−κ. Now the new ν
cannot increase by the row test. The equation P v+t A' u=0
forces u=0 and v in ker P. Then Bv=0 by (2), dropping κ by
at least one. If ν has not decreased, the dual orientation
now allows the first case.

## Simultaneity

On the chosen component choose a test M as above. We can arrange
that B and C₀ vanish on every other component for that prime.
Indeed let e_ρ be the central idempotent selecting ρ in 𝔽_ℓ[C].
It exists by the factorization of x^{|C|}−1 into distinct
irreducible factors over this field. Replace M by

    ⊕_{a∈C} (a M)^{n_a},            Σ n_a a⁻¹ ≡ e_ρ mod ℓ,

taking nonnegative integer lifts. This operation is defined over
Kᴴ. The resulting B is the old B followed by the group algebra
element on the left of the congruence, since the new row at g
for aM is the old row at ga. Thus the chosen B remains nonzero.
For C₀ the second arguments of the Hom lengths also change with
the new choice of M, its projective cover and marker. Nevertheless
holding those new second arguments fixed, the same multiplication
on rows expresses C₀ as the group algebra element applied to an
equivariant matrix using the old M in its first arguments.
Consequently C₀ vanishes too on every other simple component of
π_j. The choice of Y₀ in either test is unaffected since only
its class modulo projectives matters. For j′≠j the marker module
itself vanishes under π_{j′}.

Hence at all other components of this prime the displayed new
Cartan matrix is triangular with identity in the new corner,
or has no new corner. Its nullity stays unchanged. For every
other prime in the given finite list take t≡0 at that prime,
so the same conclusion holds everywhere there. The congruences
permit arbitrarily large positive t, preserving all rational
minima by the nonzero minors of the rational note.

Taking the dual orientation transposes D and simultaneously
permutes the simple components by inversion. This preserves the
sum of the excess nullities since their lower bounds are
invariant. The changes to the projective and injective lists are
equal permutation representations in both the marker and proper
test steps. Thus 2r=p+i shows that all lower bounds are indeed
unchanged. Beginning at the rational minima, every one or two
tests therefore decreases the finite sum of the modular excess
nullities until all vanish. This proves (1).
