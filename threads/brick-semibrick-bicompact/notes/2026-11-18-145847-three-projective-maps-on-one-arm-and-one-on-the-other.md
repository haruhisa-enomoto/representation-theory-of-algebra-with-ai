# Three projective maps on one arm and one on the other

Date: 2026-11-18T14:58:47+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

**Theorem.** At three simple classes, stable brick Brauer–Thrall holds
if, in each sign orthant with two nonzero off-diagonal projective Hom
spaces, the sum of their dimensions is at most four. No restriction
is needed on an orthant with a single nonzero space. The field may
be algebraically closed of any characteristic and the radical may
have arbitrary Loewy length.

The [two-double-edge theorem](2026-11-18-145656-two-double-edges-at-three-projective-labels.md) and [double-edge bisection](2026-11-18-145554-a-double-edge-and-a-single-edge-in-a-projective-corner.md)
leave the case (3,1). Use the negative projective stalk E at the
common source and the unshifted projectives L,B at the two targets.
Write [X,Y]¹=Hom_K(X,Y[1]). The spaces [E,L]¹ and [E,B]¹ have
dimensions three and one. The other shifted Hom spaces are zero.
Reversing all arrows gives the dual result. Assume full integral
coverage, and consider indecomposable presiltings on this orthant.

## A nonscalar source action

If End(E) acts nonscalarly on [E,L]¹, a generic w in that space
satisfies dim(w End(E))≥2. Indeed a nonscalar linear operator does
not carry every line into itself. Choose w also to have rigid extension
L→Z→E→L[1], using coverage and the open extension family. The
bisection lemma gives

    dim [E,Z]¹ ≤ 1,      dim [Z,L]¹ ≤ 2,
    [Z,E]¹=[L,Z]¹=0.

As before [Z,B]¹ is a quotient of [E,B]¹ and [B,Z]¹=0. The cone
on E,Z,B therefore has quiver a subgraph of the simple triangle.
The cone on L,Z,B has a star with at most a double edge and a single
edge. They both have finitely many indecomposable presiltings under
coverage by the [quiver-root theorem](2026-11-18-145129-degree-one-maps-between-lifts-and-quiver-roots.md) and double-edge bisection.
Together these cones cover all the original integral multiplicities.

## A scalar source action and flags in the three-dimensional space

We may now assume the common source radical acts by zero, including on
the one-dimensional space at B. Write H=[E,L]¹, and R for the image of
the local End(L) on H. At source multiplicity one and high target
multiplicity one, openness implies H=R h for a generator h. This
follows either by differentiating the linear orbit Rˣh, or by its
inclusion in the linear subspace Rh. Thus H/rad(R)H has dimension
one. If rad(R)²H=0, the radical plane rad(R)H is acted on by scalars.
At source multiplicity two and high multiplicity one, a differential
of generic rank is a plane in H up to source basis. Its intersection
line with that radical plane varies over a projective line and is
fixed by Rˣ. This prevents an open orbit. Thus the radical layer
dimensions of H are 1,1,1.

Choose one radical operator N which is nonzero at both consecutive
layer maps. Each requirement excludes a proper linear subspace in
rad R, so they hold simultaneously over k. The operator N is a
regular nilpotent on H. In its Jordan basis R contains k[N], of
dimension three, and is contained in the four-dimensional algebra of
lower triangular matrices with a common diagonal scalar. Either R
is that larger algebra or R=k[N].

Here is the flag argument for the larger algebra, valid in every
coefficient dimension d. Assume the action at the high target
contains all strictly lower triangular d by d matrices in one basis.
At multiplicities x,y,z the data are maps F:V→Yᵈ, C:V→Z, with
dim V=x, dim Y=y, dim Z=z. The effective target group contains the
common GL(Y) on the layers and all independent strictly lower block
matrices. If F has kernel K, choose a complement in V and split
Z=C(K)⊕Z'. A change from this complement to K kills the C(K)
component on it, giving the K→C(K) summand. For a generic
indecomposable meeting both targets F must therefore be injective.
A surplus beyond C(V) also splits off. The two maps then amount to
a flag L₀⊆S⊆Yᵈ with S=F(V) and L₀=F(ker C), restoring V=S and
Z=S/L₀.

Use the layer filtration on Yᵈ. A filtration-preserving automorphism
inducing the identity on every graded copy of Y puts the nested flag
L₀⊆S in direct sum over the layers. To obtain it, choose bases of
L₀, then S, then the whole space, adapted simultaneously to the
filtration and to these inclusions, and send their lifts to the same
graded vectors. Such an automorphism is one of the allowed lower
block changes, ordering the filtration accordingly. For a generic
subspace of prescribed dimension, its intersection with each
filtration term has the minimum possible dimension. Thus its graded
subspaces are either zero or all of Y, with at most one intermediate
layer. Each of S and L₀ separately has this generic position since
the full flag projects onto each Grassmannian. There are at most two
proper nonzero subspaces of Y to preserve, and two subspaces have
a simultaneously adapted basis. Consequently the configuration is
a direct sum with dim Y=1 at each surviving summand. This bounds
all indecomposable presiltings even for arbitrary d with this target
action and a single arrow at the other target.

## The cyclic Jordan action

Suppose R=k[N] on the high target. At x=2,y=z=1 the source and
target base groups acting without changes between targets have orbit
dimension at most 4+3+1−1=7 on eight entries. Consequently integral
coverage requires an effective map between the two targets. Use
coordinates A,D,F:V→Y for the three layers and C:V→Z at the other
target, with N carrying the A layer to D and D to F. The group at Y
contains the changes, with arbitrary s,t∈Endₖ(Y),

    D ↦ D+sA,       F ↦ F+sD+tA.

If some morphism from the high to the low target acts nontrivially,
its functionals on H form a nonzero space closed under precomposition
by N. This space contains a functional supported on the top A layer,
by taking the last nonzero iterate. Hence one can add uA to C for
any multiplicity matrix u. Choose A of maximal rank. If it is
injective these three changes clear D,F,C in that order on V and
only A remains. If it is surjective, write V=K⊕Y with A the
projection. Set D,F,C to zero on the complementary Y, successively,
and denote their restrictions to K by d,f,c. A source shear
v:Y→K changes the complementary entries to dv,fv,cv. Rezero D
there with s=−dv, correct F there with t, and correct C there with
the independent u. The only remaining change is

    f ↦ f−d v d.

Choose d:K→Y of maximal rank. For injective d write Y=K⊕Y' and
remove the K-component of f. Two ordinary maps K→Y' and K→Z remain.
For surjective d write K=K'⊕Y and remove f on the complementary Y.
Then the remaining maps are f:K'→Y, c:K'→Z and c:Y→Z. The first
diagram is Dynkin and the second is the affine triangle. Independent
bases lift through A and d, with V=K⊕Y and the indicated restorations
of K or Y. Therefore the rational null-root argument bounds the
second case under coverage as well.

Finally suppose the only available effective direction is from the low
to the high target. Its image in H is a nonzero N-stable subspace
and contains the bottom F-line. Thus the transformations include
F↦F+uC. Put T=Y³⊕Z and view the four matrices as a single map V→T.
At generic surjective rank, the full source group is transitive on
the surjections for fixed T. Its representative splits as identities
on the separate target blocks and a kernel. More explicitly the
three identity blocks at a single high multiplicity copy form one
summand, each low multiplicity copy gives one summand, and the
kernel splits independently. Thus this region has bounded
indecomposable multiplicities.

At generic injective rank replace the subspace S=im(V→T) by its
annihilator in T*. This takes direct sums to direct sums and changes
the source size to x'=3y+z−x. After reversing the three dual Jordan
layers the contragredient high group again contains precisely the
Jordan changes used above, and the bottom-layer addition from Z
becomes a top-layer addition into Z*. The preceding normal form
applies to a generic basis matrix of S-perp, since annihilator
duality is an isomorphism of the two Grassmannians. Every decomposition
thus obtained restores a decomposition of S as well. The only
unbounded auxiliary possibility is the affine triangle. Its null
direction is rational after reconstruction, including the subtraction
x=3y+z−x'. It has nonzero high or low multiplicity and hence gives
a nonzero original vector. The torsion-neighborhood argument on A
again excludes unbounded indecomposable presiltings under coverage.

This finishes the (3,1) orthant. Under E-finiteness a rank-three
counterexample must have a raw sign orthant with two nonzero spokes
whose dimensions add to at least five. The first unexcluded size
pairs, up to order, are (4,1) and (3,2). This conclusion uses the
actual stalk spaces; for stars formed from general corner summands
the [double-edge bound](2026-11-18-145554-a-double-edge-and-a-single-edge-in-a-projective-corner.md) still applies.

## One relation among adjacent layer changes

There is also an arbitrary-dimensional case for the larger spoke.
In some basis of its d-dimensional coefficient space H suppose that
the target action contains all lower triangular operators with a
common diagonal scalar subject to just one relation on the first
subdiagonal,

    Σ λᵢ uᵢ₊₁,ᵢ = 0,

where at least three coefficients λᵢ are nonzero. The other spoke
has dimension one. Then this orthant has finite presilting type
under integral coverage, even with further changes of bases at
the common source or between the two targets.

As in the full triangular case remove source kernels and surplus low
target spaces on the generic rank locus. In the remaining range
write y for the high target multiplicity, s for the source dimension
and l=s−z for the kernel dimension at the low target. We may take
y>0 and 0≤l≤s≤dy. Express l=ay+p and s=by+q with 0≤p,q<y.
In Y=kʸ choose subspaces P,Q of dimensions p,q. For a<b choose
them in general relative position. For a=b take P⊆Q, which is
possible since p≤q. In a simultaneously adapted basis of Y, each
basis vector gives a rank-one high-target type α with cutoffs

    lα=a+1_P,         sα=b+1_Q.

There are at most three distinct types. If a<b, P∩Q and Y/(P+Q)
cannot both be nonzero; if a=b use P⊆Q. Let Tα have high map
from the first sα basis vectors Sα of H by inclusion and low map
from Sα onto its quotient by the first lα vectors Lα. Summing the
classes of these complexes with their indicated multiplicities gives
the exact original projective vector, regardless of the isomorphism
class of a generic differential.

For the ordered pair Tα,Tβ compute shifted Hom by using just the
scalar source, the independent low target bases and the displayed
subalgebra R of the high target. These give an upper bound on the
actual shifted Hom. A raw map consists of Sα→H and Sα→Sβ/Lβ.
Term changes at the source can remove the latter since Sβ→Sβ/Lβ is
onto. The remaining source and low changes permit subtraction from
the first map of all maps to Sβ sending Lα into Lβ. The high radical
and scalar changes additionally subtract restrictions to Sα of
elements of R. Thus the remaining entries are the cokernel of
projection from R onto the positions (j,i) satisfying either

    i≤lα and j>lβ,        or        i≤sα and j>sβ.

Each cutoff difference is at most one, so these positions lie
on or below the diagonal. There is at most one diagonal position.
For a<b with both cutoffs larger this would require the simultaneous
presence of types in P∩Q and outside P+Q. For a=b both larger
cutoffs select the same diagonal position. The full scalar-diagonal
lower triangular algebra consequently surjects onto the entries.
The smaller R leaves a defect of dimension at most one, and only
if all the support of λ occurs among the first-subdiagonal entries
retained. Their lower indices belong exactly to the integral
intervals [lβ,lα] and [sβ,sα], with a reversed interval empty.
For α=β, for α coordinatewise at most β, or for incomparable
types, at most two such indices occur. Hence every Tα is presilting
and arrows between types can point only from a strictly larger type
to a strictly smaller one. There is at most one arrow at each
ordered pair. On at most three types the underlying graph is Dynkin
or an affine triangle. The [quiver-root comparison](2026-11-18-145129-degree-one-maps-between-lifts-and-quiver-roots.md) bounds
indecomposable presiltings under coverage. There are finitely many
cutoff types for this fixed d.

Consequently a raw (4,1) example cannot have both scalar common-source
action and ineffective changes between the two targets. Indeed at high
multiplicity one, source dimension two and low dimension one, openness
requires an open Rˣ-orbit on flags of a line in a plane in k⁴.
These flags have dimension five. The simultaneous scalars act
trivially, so the effective local high algebra has dimension at least
six. In any composition-series basis it is contained in the
seven-dimensional scalar-diagonal lower triangular algebra. The full
algebra is already handled above. A codimension-one proper possibility
contains the entire second power of the strict triangular radical.
In fact surjectivity onto the first subdiagonal would generate every
higher radical power by products and then give the full triangular
algebra, by descent from its last radical power. The loss of one
dimension is therefore exactly one relation on the first subdiagonal.

If that relation had support at most two, take the one- or two-step
flag with its cuts at those support indices. The opposite coordinate
flag has a tangent entry at every one of these adjacent positions,
so the high group fails the tangent surjection there. Yet the open
cell of flags in general position relative to the fixed lower
triangular filtration is affine, invariant under the local units,
and contains this coordinate flag. The effective unipotent group
has closed orbits on it. An open orbit would therefore fill the
cell, contradicting the tangent calculation. The stabilizer is
smooth as the units of the linear flag-preserving subalgebra.
Every such flag size is an allowed projective multiplicity, so full
coverage forces support of size at least three. The preceding bound
applies.
