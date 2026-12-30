# Two double edges at three projective labels

Date: 2026-11-18T14:56:56+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

**Theorem.** Let A have at most three simple classes over an
algebraically closed field, and suppose each off-diagonal corner
eᵢAeⱼ of its basic algebra has dimension at most two. If A is
brick-infinite, there are infinitely many bricks of one ordinary
dimension vector stable for one integral weight. There is no
restriction on the local algebras, the Loewy length or the
characteristic.

By the [double-edge bisection](2026-11-18-145554-a-double-edge-and-a-single-edge-in-a-projective-corner.md), the only remaining
sign orthant has a source V and two targets W₁,W₂ with two-dimensional
projective Hom spaces from the source label to both target labels.
Duality handles the opposite orientation. Assume full integral
coverage. We will bound indecomposable presiltings in this orthant.

## Radical changes on two-dimensional spaces

Use a pair of matrices Aᵢ,Bᵢ:V→Wᵢ at each target. A local algebra
acting on a two-dimensional coefficient space has scalar semisimple
quotient and its radical operators are either zero or multiples of a
single rank-one square-zero matrix N. This follows by putting the
local module in a composition-series basis. The local algebras at the
two ends commute on this space. When both act nonscalarly their radical
lines consequently coincide, by the centralizer of a two by two Jordan
block. Choose the coefficient bases so that a nonzero radical change
at the target i gives

    Bᵢ ↦ Bᵢ + u Aᵢ,        u∈Endₖ(Wᵢ).

At the common source an element with coefficient profile (c₁,c₂) gives

    Bᵢ ↦ Bᵢ + cᵢ Aᵢ t,     t∈Endₖ(V),    i=1,2.

These are exact transformations: all products of two radical
operators at the same end vanish on each two-dimensional coefficient.
Matrix units realize arbitrary u,t. At each individual arm at least
one end must act nonscalarly, since otherwise at multiplicities (1,1)
the effective action is only scaling on a two-dimensional space and
the integral vector is missing.

In every argument choose a representative in the ordinary presilting
open orbit with the indicated independent matrices and subspaces of
generic ranks. Each normal form uses only changes available in the
projective group. If the auxiliary quiver data decompose, independent
bases on their component spaces lift to the chosen identities,
inclusions, quotients and direct sums, giving a decomposition upstairs.
The original multiplicities in each case are nonnegative integral sums
of the auxiliary dimensions, with each nonzero vertex contributing
some original term. Dynkin data therefore bound the indecomposable
sizes outright. With affine data any unbounded indecomposable sequence
would have auxiliary dimensions tending in direction to the positive
null root. Its image is a nonzero rational accumulation direction of
ordinary presilting rays, excluded by [the torsion-neighborhood
argument](2026-11-18-145129-degree-one-maps-between-lifts-and-quiver-roots.md) under integral coverage. Only finitely many rank
cases and reconstruction maps occur.

We use one small subspace calculation several times. Take two generic
subspaces F,G of a vector space T and one map F→T/F. Write
T=D⊕P⊕Q⊕R, F=D⊕P and G=D⊕Q. Genericity gives D=0 or R=0, by the
dimension formula for a pair of subspaces. Independent bases on all
four components are available. The map is from D⊕P to Q⊕R, hence is
described by at most two arrows sharing a source or a target. These
form a Dynkin graph. The chosen decompositions of F,G,T reconstruct
the whole data, including any isolated component. In particular
these configurations have bounded indecomposable sizes.

## Independent source changes, or a change on just one arm

If the source profiles span k², there is a separate source change
on each arm. For a surjective generic Aᵢ this removes Bᵢ. For an
injective Aᵢ, write Wᵢ=V⊕Cᵢ via Aᵢ and remove the component of Bᵢ
in V. In either case one ordinary map remains at the arm, with
independent target bases. The two maps together form a three-vertex
Dynkin star, with the extra copies of V in the injective case restored
by identities. This bounds all sizes.

Suppose the source acts on arm 1 only. Use the preceding reduction
on that arm. The remaining map has generic maximal rank, giving
its kernel G⊆V and an independent surplus in its target, which
splits off. Arm 2 must have its target change. If A₂ is injective
this removes all of B₂, leaving only an identity copy of V and
a surplus. Otherwise A₂ is surjective, with kernel F⊆V. The
target change removes B₂ on a complement of F, leaving an arbitrary
map F→V/F. The kernels F,G are in generic relative position, since
the two original arms vary independently. The two-subspace calculation
bounds these sizes as well.

## A simultaneous source change at both arms

Suppose the source profiles span one line with both coefficients
nonzero. Rescale so that both coefficients are one, and form the
joint matrices a=(A₁,A₂) and b=(B₁,B₂) from V to T=W₁⊕W₂.
The change is b↦b+at. For a surjective generic a it removes b,
and a alone is a Dynkin star. For an injective a identify V with
S=im a⊆T. The only remaining data are S and an arbitrary map

    β:S→T/S.

A target shear at i gives the freedom to add to β every operator
Wᵢ→Wᵢ restricted to S and projected to T/S. A change which adds
only uAᵢ to Bⱼ, for arbitrary u:Wᵢ→Wⱼ, gives the same freedom
for all operators Wᵢ→Wⱼ.

In fact the availability of any one such rectangle of operators
suffices. Write Xᵢ=S∩Wᵢ and choose coordinates for the part of S
common to the two projections. For a vector space U and complementary
spaces C₁,C₂ we have

    Wᵢ=Xᵢ⊕U⊕Cᵢ,       S=X₁⊕X₂⊕U_diagonal,       T/S=U⊕C₁⊕C₂.

The quotient U is the difference of the two copies. Generic maximal
ranks of the projections give dim X₁·dim C₂=dim X₂·dim C₁=0.
Operators Wᵢ→Wⱼ remove exactly the full rectangle from Xᵢ⊕U to
U⊕Cⱼ. Independent bases at X₁,X₂,U,C₁,C₂ preserve the normal form.
If both Xᵢ vanish there is at most one remaining map from U to a C.
If both are nonzero there is at most one map to U. If only X₁ is
nonzero then C₂=0, and the remaining graph is a subgraph of the
triangle on X₁,U,C₁, since the U→U block was removed. Interchanging
the indices handles the fourth case. The Dynkin and affine bounds
above apply to all of them.

It remains here to obtain a rectangle or another finite reduction
when both target radicals act by zero. At size one at all three
labels the vertex scalars and the tied source shear have orbit
dimension at most three on four entries. Coverage thus requires a
nonzero effective map between the two targets. Its action on their
two-dimensional coefficient spaces intertwines the common source
Jordan operator. After identifying their Jordan bases it is a matrix
λ1+μN. If λ=0, it supplies exactly the crossed rectangle above.
If λ≠0 choose the second Jordan basis via this intertwiner. The change
adds both Aᵢ to Aⱼ and Bᵢ to Bⱼ with the same arbitrary matrix.
Together with the two target bases this supplies the full parabolic
group of T preserving Wⱼ. Thus (S,β) is a pair of subspaces S,Wⱼ
of T in generic relative position with one map S→T/S, taken up to
bases of T that preserve Wⱼ. The two-subspace calculation proves
the finite bound. Decompositions of the flag preserve Wⱼ and restore
the other target as T/Wⱼ, using the available parabolic changes.

## Both target changes with no source change

Now each target radical acts nontrivially. If Aᵢ is injective then
its target change removes Bᵢ completely, and a complement to AᵢV
splits off. Decompositions of the remaining ordinary two-arrow quiver
lift by adjoining the identity on V at i. This is the affine Kronecker
quiver, so integral coverage bounds indecomposable sizes.

We may assume both Aᵢ are surjective, with kernels Kᵢ. After the
target changes the data are precisely Kᵢ and βᵢ:Kᵢ→V/Kᵢ, up to
changes of basis on V. There must be a nonzero effective map between
the targets. Otherwise at dim V=2 and dim W₁=dim W₂=1 the source
base group has dimension four, each effective target group has
dimension at most two and the common scalar acts trivially. No
orbit can have the dimension eight of the differential space.

Assume such maps act from target 1 to target 2. Their coefficient
space is a nonzero linear space of two by two matrices closed under
left multiplication by N₂ and right multiplication by N₁. It contains
the elementary map sending the A₁-coordinate to the B₂-coordinate
and killing the B₁-coordinate. Indeed for a matrix with nonzero
upper right entry, multiplication by N₂ on the left and N₁ on the
right gives this map up to scalar. With that entry zero a nonzero
diagonal entry requires just one of the two multiplications. The
remaining possible nonzero matrix already has the required form.
Thus one available change adds uA₁ to B₂ and fixes everything else.

Take V=D⊕P⊕Q⊕R with K₁=D⊕P and K₂=D⊕Q. At generic kernels D=0 or
R=0. The crossed change removes all values of β₂ on Q, since A₁
embeds Q in W₁, and fixes β₂ on D. When R=0 the remaining entries
are D→Q and P→Q from β₁, and D→P from β₂. Their quiver is a triangle.
When D=0 only β₁:P→Q⊕R remains. Independent bases on the four
spaces lift, so the affine and Dynkin arguments give the required
bounds. The reversed effective target direction interchanges the
two indices.

These cases exhaust the linear space of source profiles. There are
finitely many sign orthants. If every integral vector were covered,
they would all have finitely many indecomposable presiltings, making
A brick-finite. Hence a brick-infinite A in the stated class has a
missing integral vector, giving the stable family by [the common-weight
theorem](2026-11-18-113801-missing-g-vectors-and-stable-bricks-over-arbitrary-fields.md).
In a rank-three E-finite counterexample some unbounded raw sign
orthant must therefore contain an off-diagonal projective Hom space
of dimension at least three and a second nonzero spoke.
