# Four projective maps on one spoke and one on the other

Date: 2026-11-18T15:09:06+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

**Theorem.** Over any algebraically closed field, a raw projective
sign orthant on three labels with spoke dimensions (4,1) has finitely
many indecomposable two-term presiltings if every integral class is
covered. This allows all local endpoint actions, all maps between the
leaves and arbitrary Loewy length. Consequently stable brick
Brauer–Thrall holds for a brick-infinite algebra with at most three
simple classes if each mixed orthant has a single active spoke, two
spokes of total dimension at most four, or spoke dimensions (4,1).

Use the orientation with source E and targets L,B. Put H=[E,L]¹,
with [X,Y]¹=Hom_K(X,Y[1]), so dim H=4 and [E,B]¹=k. Duality reverses
the orientation. The [flag theorem at either scalar endpoint](2026-11-18-150826-two-step-projective-flags-with-maps-between-the-targets.md)
settles the case when either endpoint of H acts scalarly. Assume
both act nonscalarly, and let R,S be the effective local algebras
at L,E, respectively, acting on H on the left and right.

## Bisection at an open four-dimensional orbit

Choose a generic w∈H. The differential w has an open orbit by
coverage at one copy of E and L. Equivalently Rw+wS=H, by the
usual tangent calculation for projective terms. Set l=dim Rw and
r=dim wS. Both are at least two: a nonscalar operator moves a
general line. Their intersection contains w, so l+r≥5. Let
L→Z→E→L[1] be the triangle of w, with projection π:Z→E. The
two long exact Hom sequences give

    [E,Z]¹ = H/wS,      [Z,L]¹ = H/Rw,      [L,Z]¹=[Z,E]¹=0.

Also [B,Z]¹=0 and [Z,B]¹ is a quotient of the line [E,B]¹ via π.
The integral multiplicities are covered by the two lists E,Z,B
and L,Z,B, using [Z]=[E]+[L]. On the latter list there are at
most a double arrow Z→L and a single arrow Z→B, so [bisection of
a double spoke](2026-11-18-145554-a-double-edge-and-a-single-edge-in-a-projective-corner.md)
bounds this cone. If r≥3 all edges on E,Z,B are simple and its
quiver is a subgraph of the affine triangle. The [null-root
bound](2026-11-18-145129-degree-one-maps-between-lifts-and-quiver-roots.md)
settles this case. It remains to take r=2. Set H'=H/wS, of
dimension two. If a map L→B is effective on H then for generic w
it hits the low line, giving [Z,B]¹=0. Again E,Z,B is a double
and a single spoke. We may assume all maps L→B act by zero, so
precomposition with π identifies [E,B]¹ and [Z,B]¹.

## Attaching the one-dimensional spoke

Let E₁ be the nonzero extension of E by B, with projection E₁→E,
and let Z₁ be the nonzero extension of Z by B, with projection
Z₁→Z. Both are presilting by the [rank-two extension lemma](2026-11-10-232840-demonet-rank-two-by-bisection-of-generic-extensions.md)
and coverage, since each connecting space is one-dimensional. Each
of these extensions is compatible with both its own endpoints by
the same lemma. The pullback of the low extension along π is the
nonzero low extension of Z. Consequently [Z,E₁]¹=0: in the long
exact sequence Hom_K(Z,E)→[Z,B]¹→[Z,E₁]¹→[Z,E]¹, the first
map is onto. Since [B,E₁]¹=0 this also implies [Z₁,E₁]¹=0.
At the other orientation the projections of the extensions give

    H'=[E,Z]¹ ↠ [E₁,Z]¹ = V,       [E₁,Z₁]¹ → V is an isomorphism.

For the first arrow use [B,Z]¹=0. For the second use
[E₁,B]¹=[E₁,B]²=0, the latter by the two-term amplitude.

For class a[E]+b[Z]+z[B], the three integral ranges are represented
by the following lists, omitting types of multiplicity zero:

    z≤a         E^{a−z}, E₁^z, Z^b,
    a≤z≤a+b     E₁^a, Z^{a+b−z}, Z₁^{z−a},
    z≥a+b       E₁^a, Z₁^b, B^{z−a−b}.

In the last cone B is isolated and the other two vertices have
one-sided vanishing. In the first cone E and E₁ are compatible,
with arrow spaces H',V into Z. In the second, Z and Z₁ are
compatible, with two copies of V out of E₁. If dim V≤1 every
cone is bounded by the one-sided and double-spoke results. If
dim V=2, the remaining two cones each have two double spokes.
One morphism between their leaves identifies the two coefficient
spaces, by the displayed projections.

We use the following sufficient condition on any such two double
spokes. If a morphism between compatible leaves induces an
isomorphism of their two-dimensional coefficient spaces, the cone
is finite under coverage whenever a common nonzero nilpotent
operator on the identified space acts either at the centre, or
independently at both leaves. This works for abstract presilting
lists in a common sign orthant. Indeed the connecting family meets
the open differential orbit by the surjective tangent argument.
All changes from the endomorphisms of the centre and the compatible
leaves preserve the middle complex. Units in a finite-dimensional
image algebra lift to units before passing to the image, as is seen
on the semisimple quotients and then modulo their nilpotent radicals.
This permits arbitrary multiplicity matrices in the elementary changes.

In a Jordan basis, with the arrows oriented out of the centre, write
Aᵢ,Bᵢ for the matrices at the two spokes. The identifying map supplies
the parabolic shear adding (uA₁,uB₁) to (A₂,B₂). A nilpotent at the
centre adds Aᵢs to both Bᵢ. With the joint A injective this leaves
its image S⊆Y₁⊕Y₂ and one map S→(Y₁⊕Y₂)/S, with the distinguished
subspace Y₂. Two subspaces in general relative position together with
this map have bounded indecomposable sizes by the [two-subspace
calculation](2026-11-18-145656-two-double-edges-at-three-projective-labels.md).
If the joint A is surjective the change removes the entire joint B.
For independent leaf nilpotents one can add sᵢAᵢ to Bᵢ and also
uA₁ to B₂ alone by composing with the identifying map. These are
exactly the changes in the last section of the same calculation.
With surjective Aᵢ they leave a subgraph of a triangle on the common
kernel and the two complementary parts, and with an injective Aᵢ
they leave at most the affine Kronecker quiver. The Dynkin bounds
and the rational affine null-root argument apply in any rank.
Transposition gives the assertion for spokes into the centre.

In our lists an operator acting on H' from E lifts to E₁, since
its action on [E,B]¹ is scalar and that scalar can be used at B
in a morphism of extension triangles. An operator acting on H'
from Z lifts to Z₁ in the same way using [Z,B]¹. The two projections
in the displayed isomorphisms intertwine these actions. Hence a
nonzero nilpotent on H' coming from either E or Z suffices in both
cones when dim V=2, at the centre in one and at both leaves in the
other.

## The radical of the common source

For general w we have dim wS=2, so the vectors wn for n∈rad S span
at most a line for every w. This follows by closedness of the
rank-one condition and nilpotence of the radical, which implies
w∉w rad S for w≠0. If some n has rank at least two, all radical
operators are multiples of n. To see this, compare another operator
at two vectors with independent n-images and at their sum. Its two
proportionality constants agree. Comparing with one of these two
vectors extends the equality to every vector outside ker n, and
adding a vector in ker n to both forces its other image to vanish.
Since rad S is an algebra of nilpotent operators, n²=0. It has rank
two in dimension four. For general w, wS=span(w,wn) meets im n
in its wn-line, so n induces a nonzero nilpotent on H'=H/wS
from E. This proves the two-double-spoke condition.

In the remaining case every radical operator has rank at most one.
Their nonzero images are the same line D, since a general w has
nonzero image under any two given nonzero operators and these
images are proportional. The line D is stable under R, as R and S
commute. For general w, wS=kw+D. Put H̄=H/D, with local image R̄
of R on it. The source acts scalarly on H̄. Write W⊆H for the
effective images of the leaf changes B→L. If W has nonzero image
in H̄, its image in H'=H̄/k w̄ is nonzero for generic w. Composing
B→L→Z with the low connecting map E→B[1] sends this image to the
kernel of the surjection H'→V. Then dim V≤1, already handled.

Suppose W⊆D. Projecting the differential matrices to H̄ and the
unchanged low line is equivariant: the common source is scalar
there, every B→L change projects to zero, and all L→B changes
were already ineffective. At size two on the source and one on
each target the projected matrix space has dimension eight. An
open orbit upstairs projects to a dense orbit downstairs. Its
dimension is at most 4+dim R̄+1−1, using the ordinary source and
low bases and the common scalar stabilizer. Therefore dim R̄≥4.
In a composition-series basis on H̄ the split local R̄ consists
of lower triangular three by three matrices with common scalar
diagonal. This full containing algebra has dimension four, so R̄
is the entire algebra. A generic w̄ can be chosen as first basis
vector by a triangular change preserving this algebra. The
stabilizer of its line then induces a nonzero strictly lower
operator on the two remaining coordinates. Lift this operator,
chosen with scalar zero and annihilating w̄, to r₀∈R. We have
r₀w∈D⊆wS, so r₀w=ws₀ for some s₀∈S. The pair (s₀,r₀) lifts to
a chain endomorphism of Z, because the equality is one of actual
projective maps. Its action on [E,Z]¹ is the induced nonzero
nilpotent on H̄/k w̄. The two-double-spoke condition now finishes
this last case.

Combining this with [three maps and one](2026-11-18-145847-three-projective-maps-on-one-arm-and-one-on-the-other.md) and
[two maps and two](2026-11-18-145656-two-double-edges-at-three-projective-labels.md)
proves the stable-brick assertion by the [missing integral vector
criterion](2026-11-18-113801-missing-g-vectors-and-stable-bricks-over-arbitrary-fields.md).
At total dimension five the only remaining raw rank-three orthant
is (3,2).
