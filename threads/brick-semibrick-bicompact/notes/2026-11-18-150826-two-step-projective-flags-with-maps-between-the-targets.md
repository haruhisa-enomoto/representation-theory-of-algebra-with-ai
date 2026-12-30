# Two-step projective flags with maps between the targets

Date: 2026-11-18T15:08:26+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Work over an algebraically closed field. A raw projective sign orthant
has one source stalk E and two target stalks L,B, at distinct primitive
labels. Write [X,Y]¹=Hom_K(X,Y[1]), H=[E,L]¹, d=dim H and [E,B]¹=k.
Assume every integral class is in the ordinary two-term silting fan.
We give bounds for scalar actions at either end of H. Endomorphisms at
B act scalarly on the one-dimensional spoke.

## A scalar common source

Assume End(E) acts by scalars on H. Write R for the local image of
End(L) on H, U⊆H* for the functionals induced by maps L→B and W⊆H
for the vectors induced by maps B→L. Set t=dim U, e=d−dim W and
h=e−t. Composition through a distinct indecomposable projective is
radical at B, so λw=0 for all λ∈U and w∈W. In particular t≤e.

At high multiplicity one, zero low multiplicity and source size b,
the action of Rˣ has an open orbit in Gr(b,H) for every 0≤b≤d.
Indeed the full source group acts as ordinary scalar matrices on
the b columns, and full-rank differentials project to their spans.
It follows that H is uniserial over R. Otherwise two incomparable
submodules modulo their intersection contain distinct simple
submodules. Their sum gives a two-dimensional semisimple subquotient
V₂/V₀. For b=d−dim V₂+1 a general b-plane meets V₂ in a line,
whose image in V₂/V₀ is a general line. This map onto a dense
subset of the projective line is Rˣ-equivariant. The local image
acts on the projective line trivially, contradicting the open orbit.

Choose a basis with the unique codimension-i submodule Hᵢ spanned by
positions i+1,…,d. Then R is lower triangular with common scalar
diagonal, W=Hₑ and U annihilates Hₜ. The last statement follows
by applying uniseriality to the joint kernel of U. Let S_b be the
span of the first b basis vectors, and D_b the set of entries (j,i)
with i≤b<j. The projection from rad R onto D_b is onto. The open
cell of the Grassmannian of b-planes projecting isomorphically to
S_b is affine and invariant. The scalars act trivially and the
unipotent orbits are closed. An open orbit thus contains S_b.
Its stabilizer in Rˣ is the group of units preserving S_b, smooth
as an open subset of a linear space, so the tangent projection is
onto. In particular the codimension c_b of the radical projection
on D_b∪D_{b+1}, for 0≤b<d, satisfies

    c_b ≤ min(b,d−b−1).

Indeed the two projections onto the individual rectangles are onto.
Outside their intersection, D_b has b entries and D_{b+1} has
d−b−1. We use [Kostant–Rosenlicht, as proved in Milne, Theorem 17.64](https://www.jmilne.org/math/Books/iAG2022.pdf#page=385).

Consider source, high and low multiplicities x,m,z, all positive.
Any indecomposable presilting at these sizes satisfies

    tm+z ≤ x ≤ em.

For the first inequality write F:kˣ→H⊗kᵐ and C:kˣ→kᶻ for the two
blocks. The joint map of the first t coordinates of a generic F
has rank min(x,tm). Shears L→B can change C by every map factoring
through that joint map. Kill C on a complement of its kernel. A low
target summand splits if z exceeds the kernel dimension. For the
second inequality take the kernel K of the first e high coordinates,
of dimension x−em if x>em. A generic C has positive rank on K.
Choose a subspace K₁ of K mapping isomorphically onto C(K).
By subtracting elements of K₁ choose a complement to K₁ in the
whole source mapping under C to a complement of C(K) in the low
target. The high entries on K₁ belong to W⊗kᵐ. A shear from the
low to the high target kills those entries, producing a nonzero
summand involving only the low target and part of the source.
The remaining high terms are nonzero. Generic ranks may be required
inside any open presilting orbit, proving both inequalities.

## Rigidity at every pair of cutoffs

For t≤a≤b≤e let T(a,b) have high multiplicity one. Its high map
is the inclusion S_b→H and its low map is the quotient S_b→S_b/S_a.
Every one of these complexes is presilting under integral coverage,
including with arbitrary effective maps between the leaves.

Here is the orbit argument. Write z=b−a. Use source bases to
normalize the top b rows of F to I_b. Use low bases to normalize
the last z columns of C to I_z. These operations are available on
a nonempty open locus, and the normalized matrices form an affine
space containing T(a,b). At high multiplicity one the effective
leaf changes have blocks (r,w;λ,c), where r∈Rˣ, c∈GL_z,
w has its independent columns in W and λ its independent rows in U.
All these changes lift to leaf automorphisms, since off-diagonal
morphisms between distinct projectives are radical and invertibility
is determined on the semisimple quotient. On normalized F the new top
b rows are r_b, the leading b by b block of r. After multiplication
on the right by r_b⁻¹ the last z columns of the new C are c r_mid⁻¹,
where r_mid is the square subblock on positions a+1,…,b. Indeed
the λ rows kill these columns before and after the lower triangular
source change. Therefore two normalized points are isomorphic exactly
through the effective subgroup with c=r_mid, followed by the prescribed
source change. The formula gives a group action, since wλ has zero top
b rows and λw=0.

After division by the common scalar, this subgroup is unipotent.
In the combined basis put the z low coordinates after the first t
high coordinates and before W. All operators with diagonal scalar
one are unitriangular in this basis. A presilting orbit meets the
normalization locus, so its intersection with the affine chart is
a nonempty open orbit. Closedness of unipotent orbits makes it the
entire chart. This proves the asserted rigidity. In particular, for
a raw scalar-source orthant, failure of rigidity for even one such
T(a,b) certifies that its integral class is missing whenever the
stated uniserial basis is available.

For α=(aα,bα) and β=(aβ,bβ) the dimension of [Tα,Tβ]¹ is the
codimension of the projection from R onto the following entries:

    i≤bα,       bβ<j≤e,
    i≤aα,       e<j≤d,
    t<i≤aα,     aβ<j≤bβ.

For clarity, the infinitesimal changes of the two raw maps are

    (rFα+wCα−Fβ q,   λFα+c Cα−Cβ q)

with rectangular changes q at the source and c at the low target.
Since Cβ is onto, eliminate the low component. With w=λ=0 the
remaining free source and low changes give all maps S_{bα}→S_{bβ}
sending S_{aα} into S_{aβ}. The λ rows independently remove the
middle target rows (aβ,bβ] in the first t columns. The w columns
independently remove rows of index greater than e in columns (aα,bα].
Removing those two rectangles gives exactly the displayed positions.
In particular the equal-cutoff projections are all onto.

## The intermediate cutoffs

Assume either h≤1, or h≤3 and c_p≤1 for all t≤p<e. Then this
orthant has only finitely many indecomposable presiltings. In
particular, at d=4 this holds whenever at least one of U,W is
nonzero. For d=4 and U=W=0 the [two-step flag dimension argument](2026-11-18-145847-three-projective-maps-on-one-arm-and-one-on-the-other.md) already proves finiteness.

Pure-spoke faces are finite by rank-two bisection. For a mixed
class write x−z=pm+u and x=qm+v with remainders 0≤u,v<m.
The multiplicity bound gives t≤p≤q≤e. In kᵐ choose subspaces P,Q
of dimensions u,v, respectively. For p=q take P⊆Q. For p<q
take the subspaces in general relative position. A simultaneously
adapted basis expresses the class as an integral combination of
T(p+1_P,q+1_Q). At most three distinct types occur. For p<q the
types with both indicators one and with both zero cannot coexist.
The classes of the occurring types are independent, since the
vectors (1,a,b) for any three distinct corners of a unit square
are independent. There are finitely many such lists for fixed d.

For p<q the equal pair γ=(aα,bβ) is admissible for any two types.
Relative to its surjective projection, the displayed entries for
α→β add nothing if α≤β coordinatewise. If the lower cutoff grows
by one, the only new entries are in row aα, with t<i≤aα. If the
upper cutoff grows by one, they are in column bα with bα≤j≤e.
At most one cutoff grows. The diagonal entry, if present, is filled
independently by the scalar identity, so the two upper bounds on the
respective defects are p−t and e−q−1. If both cutoffs vary, these
numbers are nonnegative and sum to at most h−2. At h≤3 only one
coordinate can give arrows, all of them simple and directed from
its value one to its value zero. This is a subgraph of a path on
three vertices. If just one cutoff varies, there are at most two
types with one-sided vanishing, so rank-two bisection suffices.

For p=q the possible types are A=(p,p), B'=(p,p+1), C'=(p+1,p+1).
When p=e only A occurs. The arrows can point only C'→B', B'→A or
C'→A. In the first two cases the equal-pair comparison gives bounds
p−t and e−p−1 respectively. In the last case the exact dimension is
c_p, since both low terms vanish and the extra diagonal is independent.
If h≤1 the first two arrows vanish, leaving only a one-sided rank-two
cone. If h≤3 and c_p≤1, either all arrows are simple, or a double arrow
has one further simple incident arrow and the third edge is absent.
The latter graph is a star with one double and one single spoke.
The [affine null-root argument](2026-11-18-145129-degree-one-maps-between-lifts-and-quiver-roots.md),
[double-spoke bisection](2026-11-18-145554-a-double-edge-and-a-single-edge-in-a-projective-corner.md)
and [one-sided rank-two bisection](2026-11-10-232840-demonet-rank-two-by-bisection-of-generic-extensions.md)
bound all these cones under integral coverage.

## A scalar action at the remote end of the larger spoke

Now assume the algebra at L acts scalarly on H. Transpose the matrices.
There is a common target V of dimension m, a high input of size y giving
a map into H*⊗V, and a low input of size z giving a map into V.
The local common-target image R on H* admits the same uniserial basis
and surjections onto D_p as above, by setting z=0 and m=1. Define c_p
from this R. If c_p≤1 for every p the orthant has finite presilting
type under coverage, allowing arbitrary effective maps between inputs.
In particular this holds for d≤4.

At generic rank, y>dm or z>m splits an input kernel. In the remaining
range write y=pm+r with 0≤r<m. Take subspaces P,Q⊆V of dimensions r,z
in general relative position. In a simultaneously adapted basis use
a block of target multiplicity one at each basis vector, with high
input of size b=p+1_P mapping by inclusion S_b→H*, and low input
of size ε=1_Q mapping identically into k when it occurs. At most
three types occur, and (1_P,1_Q)=(1,1) and (0,0) cannot both occur.
The prescription gives exactly the required integral projective class.

For two blocks α,β the independent high input changes eliminate
all high entries with j≤bβ. The radical at the common target then
fills the projection of rad R on the entries 1≤i≤bα, j>bβ.
If bα≤bβ its projection fills all
these strict entries. A low entry survives the low input changes
only when εα=1 and εβ=0. In this case the common scalar fills it.
When bα=bβ+1 the strict high entries are D_p∪D_{p+1} and the
high diagonal is filled by the common scalar. A second surviving
low entry would require the two excluded types (1,1) and (0,0).
Consequently all blocks are presilting. The only possible arrows
are from larger b to smaller b and have dimension at most c_p,
since any changes between the inputs can only reduce the cokernel.
When c_p≤1 the graph is again a subgraph of a three-vertex path.
The classes are independent by the same unit-square calculation.
This proves the assertion at the remote end.
