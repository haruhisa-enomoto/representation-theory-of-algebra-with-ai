# Source radical actions on three maps and two maps

Date: 2026-11-18T15:14:20+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let E be the common source in a raw sign orthant with projective targets
L,B and arrow spaces H=[E,L]¹, K=[E,B]¹ of dimensions three and two.
Assume full integral coverage over an algebraically closed field.
Write S for the effective common source algebra and R for the high
target image on H. By the [effective composition and scalar high-spoke
theorem](2026-11-18-151103-an-effective-composition-bound-at-a-two-dimensional-projective-spoke.md)
it suffices to examine nonscalar source action on H with all H→K
changes between targets ineffective. Write W⊆Homₖ(K,H) for the
effective changes in the reverse direction.

**Theorem.** The orthant has finite presilting type if S acts scalarly
on K, or if some source radical operator kills H and acts nontrivially
on K. Thus an unbounded (3,2) orthant requires nonscalar action on
both spaces and the action on K must factor through the image on H.

## Scalar action on K and a two-dimensional cyclic span on H

Assume first S acts scalarly on K. Its low target must act by the
two-dimensional Jordan algebra, by coverage at one copy of E and B.
For generic h∈H put r=dim(hS). We have r≥2. Suppose r=2. All
radical source operators have a common image line D when nonzero.
Indeed at every vector their values span at most one dimension.
If any operator had rank at least two the other radical operators
would be proportional to it, forcing its square to vanish; this
is impossible at rank two in dimension three. In the rank-one
case evaluation at a general vector gives the same image for any
two operators. This is the [local-dependence calculation](2026-11-18-150906-four-projective-maps-on-one-spoke-and-one-on-the-other.md).
The line D is R-stable by commutation.

On H/D the source is scalar. Projection from the pure high matrix
spaces carries a dense orbit to a dense orbit. Hence the remote
local image on H/D is the nonscalar two-dimensional Jordan algebra.
Choose high coordinates A,D₁,F from top to bottom for this quotient
and then D. Every source radical acts by a multiple of the addition
from A to F. Indeed its covector annihilates D by nilpotence and
annihilates the radical image of the remote algebra by commutation,
since the remote radical kills D. Those annihilations leave just the
top covector. At arbitrary multiplicities this supplies F↦F+A t
with arbitrary source matrix t and leaves all low entries fixed.
A lift of the Jordan operator on H/D to the high target supplies
D₁↦D₁+sA, possibly also changing F.

Project H onto H/D and retain all of K. This projection is equivariant
since H→K is ineffective. The image of W on the quotient must be
nonzero. Otherwise, at source multiplicity two and one at each target,
the projected (2,2) matrix space has dimension eight, and the effective
group has dimension at most 4+2+2−1=7. Both remote Jordan algebras
act and the source is scalar on both projected spaces. The nonzero
image of W therefore contains the elementary map from the top low
coefficient to the bottom high quotient coefficient, by left and
right Jordan multiplication. This is the crossed change in the
[two-double-spoke calculation](2026-11-18-145656-two-double-edges-at-three-projective-labels.md).

If A is surjective on generic matrices, F↦F+A t kills F freely
and re-zeros it after every change on the two projected spokes.
The two remote Jordans and crossed change bound the projected
(2,2) data by the cited normal forms, including the affine case
via reconstruction to the original integral classes. If A is
injective, the target change first kills D₁, then the source change
removes the component of F in im A. Restore A as an identity onto
that summand. There remains one ordinary high map to a complement
and the low pair C,G with G↦G+sC. For injective C, this kills G.
For surjective C the data are ker C, a map ker C→kˣ/ker C and
the kernel of the ordinary high map, with x the original source
size. The two kernels are generically in general relative position.
The two-subspace calculation in the same note bounds these sizes.

## Scalar action on K and a three-dimensional cyclic span on H

If r=3 and the remote high algebra acts nonscalarly, its general
cyclic span has dimension at least two. The last bisection of the
[effective-composition note](2026-11-18-151103-an-effective-composition-bound-at-a-two-dimensional-projective-spoke.md)
settles this case because the remote low Jordan acts effectively.
Suppose the remote high action is scalar. Transpose the individual
matrices so there is one common multiplicity space Y as target.
At dim Y=1 the pure high data give open orbits on every Grassmannian
of H, so the common image on H is uniserial. In a Jordan basis it
is either the full scalar-diagonal lower triangular algebra or k[J]
for a regular nilpotent J. The common radicals on H fix all low
entries, since the source is scalar on K.

Write m=dim Y. At a low input bigger than m the leading low matrix C
is generically onto and the remote low change G↦G+C s kills G. An
input kernel splits. Otherwise C embeds its input as P⊆Y and leaves
precisely a map β:P→Y/P after the low changes. A high input bigger
than 3m has a split kernel. With full triangular common action the
high subspace of H⊗Y can be moved to its graded subspace, by lower
block changes with identity on each graded layer. At a general
subspace the dimensions fill successive layers, with at most one
partial subspace Q⊆Y. All radical changes here fix the low data.
Thus only P,Q,β remain, a finite generic configuration by the
two-subspace calculation.

For k[J], put y equal to the high input size. If y≤m, its leading
high matrix is injective and the J and J² changes kill the other two
matrices. This leaves one subspace Q as above. If y≥2m, pass on the
high space alone to the annihilator of its image. After reversing the
three layers the same calculation applies to dimension 3m−y≤m in
the dual. The annihilator of the resulting partial subspace in Y*
is the corresponding subspace of Y. These operations commute with
direct sums and the common GL(Y), and the high radical changes still
fix the low data.

In the middle range y=m+r' with 0<r'<m. Normalize the high image
to have generators in Y³ of the following form, where dim Q=r':

    (v,0,0) for v∈Y,        (0,q,f(q)) for q∈Q⊆Y.

Indeed projection to the first layer is generically onto and projection
of its kernel to the second layer is generically injective. Choosing
lifts of the first layer, apply J⊗s to kill their middle coordinates,
then J²⊗t to kill their bottom coordinates. The remaining invariant
of f before the common GL(Y) is its projection α:Q→Y/Q. A change
preserving the normalized shape has s(Y)⊆Q, after removing the common
basis change, and shifts f by s restricted to Q. Conversely every
such correction lifts, with t chosen to make the first-layer generators
have the required normalized bottom entries. Hence the simultaneous
data, in the absence of cross changes, are exactly P,Q,β,α up to common
bases.

If W=0 these data forbid integral coverage. Take m=2,y=3 and low
input size one. The generic P,Q are distinct lines, and trace(βα)
under Y=P⊕Q is a nonconstant orbit invariant on this locus, viewing
α:Q→P and β:P→Q via the decomposition. If W≠0, its maps have
image in the bottom high line since they commute with the common
J, trivial on K. Composition at the low input with its two-dimensional
Jordan supplies the change adding arbitrary multiples of the leading
low map C to the bottom high layer. On the normalized high block it
changes α by all maps Q→P→Y/Q while fixing β and the first-layer
generators. Choose Y=D₀⊕A₀⊕B₀⊕T₀ with P=D₀⊕A₀ and Q=D₀⊕B₀.
For general P,Q either D₀ or T₀ vanishes. Remove the A₀ component
of α. If T₀=0 only β:D₀⊕A₀→B₀ remains. If D₀=0 the remaining
maps are B₀→T₀ and A₀→B₀⊕T₀. This gives a Dynkin graph or a
simple triangle. Independent bases lift and every nonzero auxiliary
vertex contributes a nonzero original term. The affine null-root
bound under coverage proves finiteness in the last case.

## An independent radical change on K

Suppose now n∈rad End(E) kills H and acts nonscalarly on K. In a
Jordan basis of K it adds C s to the bottom low matrix G for
arbitrary source s. The projective map ℓ corresponding to the bottom
low coefficient is annihilated by composition with every B→L map:
these maps must intertwine n with its zero action on H. The line
kℓ is preserved by both low endpoint actions, since they preserve
the image of n at the low target and the unique radical layer of
the two-dimensional common-source module. Explicitly the common
source image on K is local triangular of dimension two, and the
remote image commutes with n.

Pass to the radical quotient by the ideal generated by ℓ. The
entire high projective space survives: contributions of that ideal
there factor through a B→L map after ℓ and a common-source
endomorphism before it. On K precisely kℓ is killed by the same
factorization. Full integral coverage descends to the quotient by
[quotient descent in Claim 44](../CLAIMS.md#44-e-finiteness-descends-to-quotients-corners-and-jasso-reductions-with-two-sided-socle-rigidity-governed-by-a-twisted-derivation)
and the quotient orthant of size (3,1) is finite by the [three-map
and one-map theorem](2026-11-18-145847-three-projective-maps-on-one-arm-and-one-on-the-other.md).

If C is generically surjective, projection of the original open orbit
is the open quotient orbit: the orbit maps to one orbit, the projection
is surjective on all matrices, and the quotient basis changes lift.
Choose a representative of its direct-sum decomposition and lift its
bases to the original terms. The remaining bottom low matrix is arbitrary
and can be killed by the independent n change, leaving every high entry
and C fixed. Every nonzero quotient block remains nonzero in the original
terms. Thus an original indecomposable requires an indecomposable in the
finite quotient list.

For C generically injective the original source size x is at most the
low target size z. Let B→Z→E be the nonzero generic low extension
with class u, presilting by coverage. Use the list Z,B,L with
multiplicities x,z−x and the high multiplicity. Its only possible
arrows are Z→B of dimension at most one and Z→L with space H/Wu.
If dim(H/Wu)≤2 this is bounded by the elementary bisections.
Otherwise H/Wu=H. Every common source endomorphism acting on H
can be modified by a multiple of n, without changing that action,
so it acts scalarly on K. It lifts to Z, using this scalar at B.
The induced common-source action on [Z,L]¹=H is therefore nonscalar.
Bisect the larger spoke by a generic rigid extension of Z by L.
Its two residual spaces have dimensions at most one on the common
source side and at most two on the L side, by the long exact Hom
sequences: a generic connecting vector has source cyclic span of
dimension at least two. The third vertex contributes at most one
arrow to the new block, pointing in the same direction as its
original arrow. This gives a subgraph of a simple triangle and
a star with at most a double and a single edge. Both are bounded
under coverage. This finishes the proof.

In the residual case both source actions are nonscalar. The
one-dimensional nilpotent profile on K factors through the effective
source on H. If dim(hS)=2 at a general h, its radical on H has
common image line D as above. The pure high quotient still makes
H/D uniserial at the remote leaf, and the same commutation kills
all radical covectors except the top one. Thus the effective common
source algebra on H⊕K in this case consists of the scalars and a
single square-zero generator. It acts with Jordan blocks of sizes
two and one on H and one block of size two on K.

## The tied square-zero action with a nonscalar low target

In the residual case dim(hS)=2, the low target must itself act
scalarly for the orthant to be unbounded. Suppose instead it has
a nonzero Jordan change. In the bases just obtained the source
adds A t to F and C t to G with the same arbitrary t, after
scaling the low Jordan basis. The high target changes D₁ by sA,
possibly changing F as well. The low target independently changes
G by s'C. These three exact transformations suffice.

Put T=Y⊕Z₀ for the two target multiplicity spaces, a=(A,C) and
b=(F,G). If a is generically onto, the tied source change kills b.
The remaining A,C,D₁ with D₁↦D₁+sA give two kernels and a single
map from ker A to its quotient when A is onto, and are simpler
when A is injective. After changing D₁ one can always re-zero b.
The two-subspace bound applies.

For injective a write S₀=im a⊆T. Using the source change, b is
specified by β:S₀→T/S₀. The high change normalizes D₁ to zero
on a complement of X₂=ker(pr_Y|S₀), since pr_Y is injective
there. Its restriction to X₂ is an arbitrary map d:X₂→Y. This
normalization can affect β, which may still be taken arbitrary.
Write the generic subspace in the standard form

    Y=X₁⊕U⊕C₁,     Z₀=X₂⊕U⊕C₂,
    S₀=X₁⊕X₂⊕U_diagonal,     T/S₀=U⊕C₁⊕C₂.

Here X₁=S₀∩Y. Generic projection ranks imply
dim X₁·dim C₂=dim X₂·dim C₁=0. Use X₁⊕U_diagonal for the
complement in the normalization of D₁. The low target change
removes the rectangle of β from X₂⊕U to U⊕C₂, fixing d. When
X₂=0 there is no d, and this one rectangle leaves at most the
simple triangle in the [two-double-spoke calculation](2026-11-18-145656-two-double-edges-at-three-projective-labels.md).
When X₂≠0 we have C₁=0. If X₁=0 the whole β is removed and only
d:X₂→U survives. If X₁≠0 also C₂=0. Exactly three possible maps
remain, from X₂ to X₁, from X₂ to U and from X₁ to U. Independent
bases preserve the form of a and the zero complementary entries
of D₁ and restore the removed coordinates of b. Thus every generic
presilting indecomposable is bounded by Dynkin or affine data. This
excludes the nonscalar low target in the tied square-zero case.
