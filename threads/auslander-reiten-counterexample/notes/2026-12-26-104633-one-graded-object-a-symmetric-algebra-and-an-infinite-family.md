# One graded object, a symmetric algebra and an infinite family in finite global dimension

Date: 2026-12-26T10:46:33+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Work over a field k with finite left modules and cochain shifts. All internal
inputs have status proved/agent unless explicitly indicated. We give two
constructions on one graded derived object and then supply the object using
a twisted three-sphere over a graph. The twist has a purpose visible in
degree −2. The earlier [single cone](2026-12-26-101812-a-presilting-object-by-gluing-along-a-single-morphism.md)
works for the infinite family but fails the symmetric test.

## 1. Two tests on the same object

Let A be finite dimensional, nonnegatively graded, with A₀ of finite global
dimension. Use ⟨a⟩ to increase internal degrees by a. Write [−,−] for all
ordinary derived morphisms and S(−,−) for all singular ones, initially
forgetting internal degrees. Let Z be a bounded complex of finite graded
modules with

    [Z,A] bounded,     S(Z,Z) finite dimensional,     S⁰(Z,Z)=k.         (1)

An exact functor out of an ordinary diagram category, with its images
placed in internal degree zero, will give the grading on Z below.
No Gorenstein hypothesis on A is needed.

**Symmetric test.** There is a canonical construction over the symmetric
algebra T=A⋉DA giving a nonprojective self-orthogonal module if and only if

    Sʲ(Z,Z)=0 for j outside {−1,0}.                                    (2)

Here the equivalence refers to this specific construction. In fact take a
high syzygy M of Z and induce M to T. For every i>0,

    Extⁱ_T(T⊗_A M,T⊗_A M) ≅ Sⁱ(Z,Z) ⊕ D S^{−i−1}(Z,Z).                (3)

**Finite interval test.** Suppose a graded projective representative for
Z has all generators in term −n in internal degrees

    [n−c,n+c]                                                        (4)

for one c and all large n. If S^{>0}(Z,Z)=0, a single finite-dimensional
algebra of finite global dimension has infinitely many pairwise
nonisomorphic indecomposables with all positive Ext groups between them
zero in both directions, including self-Ext. Every finite selection gives a
self-orthogonal module of finite projective dimension. In particular their
numbers of summands have no bound even for this fixed algebra. Over the
original A the high syzygies used below already have no positive
self-extensions and no positive extensions to A.

A convenient form of the inputs is that Z is isotropic, i.e. [Z,Z]→S(Z,Z)
is an isomorphism, and its ordinary maps have the indicated shape. The
syzygy and interval arguments extend the methods of
[Antigravity's symmetric calculation](2026-12-05-220421-symmetric-transfer-non-admissibility-and-conceptual-mechanism-of-the-192-arc-example.md#1-non-gorenstein-trivial-extension-transfer-to-symmetric-tachikawa-ii-with-scalar-stable-endomorphism-ring)
and the 35-level family.
Here the input can have negative self-maps and the syzygies need only be
left orthogonal to the regular module in positive degrees.

### Proof of both tests

Use a bounded-above graded projective representative P and put
M_n=coker(P^{−n−1}→P^{−n}). For all large n the left tail is exact
and Ext^{>0}(M_n,A)=0 by (1) and truncation. Modulo perfects M_n
represents Z[−n], compatibly with internal degrees. For such a source M
the comparison triangle
has first term

    I(M,Y)=Hom_A(M,A) ⊗ᴸ_A Y

for a module Y. Hence [M,Y]→S(M,Y) is an isomorphism in positive
degrees and gives stable Hom in degree zero. Its long exact sequence
also gives H^{−i}I(M,M) ≅ S^{−i−1}(M,M) for i>0.

The algebra T has the nondegenerate symmetric trace (a,f)↦f(1).
Take M=M_n. We have Tor^A_{>0}(DA,M)=0 by duality, so induction is
derived induction on M. Its restriction is M⊕νM, with νM=DA⊗ᴸ_A M.
Adjunction gives (3) because RHom_A(M,νM)≅D I(M,M) by tensor–Hom
duality. Reduction along T→A recovers M and takes projectives to
projectives. Thus (1) proves nonprojectivity and (3) proves (2).
In particular the earlier cone with S^{−2}=k has one unwanted first
extension over T, even though it is presilting over A.

For the interval assertion, a map of finite graded modules splits into
its homogeneous pieces, and so does a factorization through a projective
by using shifts of graded free modules. The same holds for the singular
groups, by taking the direct limit of stable maps on syzygies. Equivalently
each stage consists of finitely many homogeneous pieces, the transition
preserves degrees and direct limits commute with direct sums. This applies
to Z via one graded truncation. Thus only finitely many internal shifts a
have any nonzero degree-zero-internal singular map Z→Z⟨a⟩[j] in any j.

Set Y_n=M_n⟨c−n⟩. If A is supported in degrees [0,b], (4) puts all Y_n
in [0,2c+b]. Choose n along an infinite arithmetic progression with step
larger than every absolute displacement just found. For different indices
all singular maps of internal degree zero vanish. For equal indices the
positive ones vanish. The comparison for M_n above preserves the grading,
so all positive graded Ext vanish on the family. The graded stable end
ring is k. There is exactly one nonprojective indecomposable summand X_n
in the graded category, since the identity of each such summand contributes
a nonzero orthogonal idempotent. Different indices cannot give isomorphic
summands because their graded stable maps vanish.

Take the ordinary interval algebra with block A_{j−i} from i to j,
0≤i,j≤2c+b, using multiplication of A. Its module category is the
category of graded modules in this interval. The algebra has finite
global dimension by finite triangular induction with diagonal A₀.
Indeed, resolving over one diagonal and inducing its projective terms,
the remaining cone has bounded cohomology supported strictly later.
Truncating a graded projective resolution generated in nonnegative
degrees at the upper endpoint preserves exactness and projectivity
and leaves maps into interval modules unchanged. This proves the
assertion for the X_n. Taking opposites gives the right module convention
of the Boundedness thread.

## 2. When is the degree bound automatic?

Call (4) the degree bound, allowing the constant to depend on the object.
It passes to shifts, finite cones and summands, the latter by minimal
graded resolutions or by testing generator degrees against the graded
simples. A cone uses just two adjacent positions. Thus it suffices to
check the graded simples up to internal shift.

Let R be the Kronecker algebra with a twisted square-zero differential,
using an infinite-order q. The two original arrows have degree zero
and the differential has degree one. Denote the zero-differential
constant line by M. In the notation of the
[one-differential resolution](2026-12-25-181147-three-quiver-diagrams-and-one-nonsplit-extension.md#7-one-differential-arbitrary-regular-bound-and-the-exact-row)
the projective terms from the r-th twist of an ordinary Kronecker module
are generated in degree r at positions r and r+1. Indeed the free
differential on U has entries U and its twist in adjacent internal
degrees. The differential between consecutive free terms takes the
first entry identically to the previous second entry. Applying this
to a two-term hereditary projective resolution gives the two positions.
Every simple comes from a Kronecker simple. Thus (4) holds. The same
proof works with any graded algebra whose simples have this degree bound.
Tensor powers of R have the bound by totalization, since their simples
are external products (the algebras are split). Their degree-zero parts
are tensor powers of the hereditary algebra and have finite global
dimension by the same simple resolutions.

The property passes to finite directed diagrams of these vertex algebras
with homogeneous exact arrow operations made of evaluating e, retaining
factors and inserting M (eM=k). Indeed the algebra is nonnegatively graded
by the grading on the arrow bimodules, its degree-zero part is triangular
with the stated diagonal, and induction from each vertex is graded exact
and preserves projectives and their generator degrees. An induced module
maps onto its single-vertex quotient with kernel supported strictly later.
Descending induction on vertices and finite filtrations therefore give
(4) for every graded simple. This argument allows composition relations
in a diagram of posets, where induction at comparable positions uses the
single composite functor.

In particular this reasoning applies to the
[realization of diagrams of local systems](2026-12-25-212536-euler-characteristic-zero-realizes-diagrams-of-local-systems-inside-singularity-categories.md).
The inserted copies of M are in degree zero. Every scalar diagram and
every bounded complex of them is sent to a graded object supported in
internal degree zero. The full faithfulness theorem there gives, on the
subcategory of complexes locally constant on each piece, both bounded
regular dual and equality of all ordinary and singular maps. Thus **any**
nonzero indecomposable presilting complex there with endomorphism ring k
gives the infinite family, and (2) is the exact additional symmetric test.
The scalar derived category is that of a finite poset, so total maps are
finite. This includes the untwisted example for the interval assertion.
Here one can take **every** sufficiently large n consecutively. All
singular maps come from scalar derived maps, which are represented by
roofs in internal degree zero after the exact graded functor. Thus the
only internal displacement in the proof of §1 is zero.

## 3. Why degree three, and which groups must be removed?

Consider a fork of spaces C₁←Z₀→C₂ with circular ends, connected
middle of Euler characteristic zero, and a line system U_i at each end.
The scalar diagrams have arrows from the ends to the centre by pullback.
Put B_i=f_i*U_i on the centre, and H=H*(Z₀,Hom(B₁,B₂)).
Glue along a nonzero degree-d class w in H by the cone below, with d≥1.
The end self-maps are ordinary circle cohomology even for nontrivial lines.
The gluing formula (6) compares two such lists to H with degrees
lowered by d, by acting on w from the two sides.

**In this problem d≥3 is necessary, and this bound is attained over suitable fields.** Indeed
suppose we want the symmetric test with scalar endomorphisms. The
Euler characteristic of the cone's self-maps is zero by (6), since
a rank-one coefficient has the ordinary Euler characteristic by counting
chains. Thus the self-maps must be one line in each of degrees −1,0.
The scalar difference at degree zero already has kernel k. Taking the
kernel and preceding cokernel in (6) forces exactly

    H^{d−2}=k,   H^d=kw,   H^{d+1}=k²,   all other H^j=0,

with the two end actions on w a basis in the last group. Conversely
these conditions suffice. For d=1 this asks for negative cohomology.
For d=2 the degree-zero line trivializes the coefficient on the connected
centre, but H¹=0 would then make both end actions zero. For d=3 we
must kill the constant, keep a single degree-one class and retain both
top products. This explains the choice of monodromy below. The lower
bound uses both the scalar endomorphism requirement and this particular
fork with line systems.

### A graph carrying a family of three-spheres

Suppose char k≠2 and k has an infinite-order unit. Start with two
polygonal circles C₁,C₂ meeting at a single vertex, and call their
union W. Let π_i collapse the other circle. Use face posets and
the induced order maps. Over W take a bundle p:Z₀→W with fibre a
three-sphere and orientation reversed around C₁ and preserved around
C₂. The following finite model specifies all the data.

* Use the poset S of the ordinary join of two polygonal circles,
  with pieces C→C×C′←C′ as in the
  [cover examples](2026-12-25-212134-covering-a-finite-space-when-its-euler-characteristic-vanishes.md#examples-that-avoid-any-existence-theorems).
  Its k-cohomology consists of the scalar and the product of the
  two first classes raised by one degree. Reflecting the first polygon
  acts by −1 on this degree-three line.
* Over every vertex and edge of W use a copy of S. For each incidence
  v<e take the identity transport S_e→S_v, except for one incidence
  on C₁ where we use the reflection. Form the poset with (v,a)≤(e,b)
  when a≤transport(b), with the original orders on the fibres.
  The projection p is order preserving. Write f_i=π_i p.

Use the scalar fork of posets C₁←Z₀→C₂. On C₁ take a line U₁ of
monodromy −1, on C₂ the constant line U₂. Put B_i=f_i*U_i (pullback).
Thus the coefficient for maps B₁→B₂ is the sign line λ on the base
pulled back to Z₀. At the incidence used for reflection take −1
as its transport. Its inverse has the same sign.

Here is the full mixed calculation. On a finite poset maps between local
systems are cohomology with the pointwise Hom coefficients, by resolving
the constant by chains and tensoring with the source. Filter the calculation
by the base graph. The column for vertices and edges compares their
fibre cohomology on incidences by difference of restrictions, with the
transports just specified. Indeed for the graph of categories the
presentation by vertex inductions has kernel the sum of edge inductions
from each incident vertex, with differential the two incidence maps.
Evaluation at an edge gives a split presentation of its entry. Applying
derived Hom gives precisely these two columns. In fibre degree zero we
obtain the graph cochains for λ. In degree three the two signs cancel,
giving the constant coefficients. There are no other rows. On collapsing
a spanning tree the first differential is k→k² with entries −2,0
up to units, the other differential is zero. Consequently

    [B₁,B₂] = k in degree 1, k in degree 3, k² in degree 4 only.         (5)

Choose w in degree three restricting to a generator on each fibre with
the indicated coefficients. Both products of w with the first classes
on the two ends form a basis in degree four. In detail, restrict to each
loop of W and use the incidence presentation above. An end extension
is represented by off-diagonal entries of its transport matrices, zero
on a spanning tree and nonzero on the one closing incidence of that
loop. Composing with w on the fibre multiplies that entry by the
nonzero fibre generator. This computes the associated class in the
cokernel in the degree-three row, by naturality of induction, or by
the connecting map for this extension of coefficients. On the other loop
the pullback splits. The two resulting columns are therefore independent.

Use the [gluing triangle](2026-12-26-101812-a-presilting-object-by-gluing-along-a-single-morphism.md#1-the-gluing-triangle)
with w:B₁[−3]→B₂. The proof works unchanged for different images.
Explicitly take the cone of the map

    J₀ B₁[−3] → J₁ U₁[−3] ⊕ J₂ U₂

whose first component is the canonical inclusion, second minus the
middle inclusion composed with w. For this cone V the graded self-maps
are computed by the fibre of

    O(U₁,U₁) ⊕ O(U₂,U₂) → O(B₁[−3],B₂),                              (6)

where O is derived Hom. The degree-zero map is subtraction onto kw,
the degree-one map is the basis above and all higher terms vanish.
The remaining degree-one line of (5) lies in degree −2 of the target
of (6), hence degree −1 of the fibre. Thus

    [V,V] = k in degrees −1 and 0 only.                                 (7)

With trivial monodromy on both the sphere and the lines the bottom row
would be k,k² and the same cone would have a self-map in degree −2.
The twist removes exactly the unwanted invariant and one first class.

## 4. Realization details and scope

Each C_i has Euler characteristic zero. The total poset Z₀ is connected
and has Euler characteristic zero by the same two-column calculation
with constant coefficients, since each fibre has Euler characteristic
zero. The cohomologies of V on the three pieces are shifts of local
systems. Thus the hypotheses of the realization theorem in §2 apply
to the three posets. Here are details on what that input requires.

One can bypass its general existence theorem for covers. A cover uses
convex sets of labels, with every comparison contained in one set,
and with zero cohomology on all nonempty selections of labels
(intersect the selected sets and extend the restricted coefficients by
zero), for all locally constant coefficients. Use polygons of length
at least five. On a circle the half-open two-edge arcs work by relative
interval cohomology. On the join use both sets in the middle and each
one on its corresponding end. The incidence presentation gives zero
for every nonempty selection by the interval calculation in one factor.

For Z₀ subdivide each base incidence v→e as v→a←b→e, retaining the
same fibre and using the old transport on the first step, identities
on the others. Pull back the old data by mapping a,b to e and keeping
v,e fixed. This preserves the cochain calculation on local systems by
elimination of the two identity comparisons in the base. Give each old
fibre its own labels. On a,b use both endpoint sets transported there.
The supports are convex since the only comparisons across fibres are
these incidences and the transports are isomorphisms. A selection from
a single old fibre has zero cohomology in every contributing fibre and
incidence, since transport is invertible. A selection from both ends
of one incidence is supported on a,b. In the base calculation its two
entries map isomorphically onto the two arrow terms ending at a by a
triangular matrix with invertible diagonal, regardless of the intersection
on the fibre. Other mixed selections are empty. The new projections to
the C_i are obtained by composition. This gives explicit covers of
all three spaces.

Here is the remaining realization proof for a fork. It specializes the
[general theorem](2026-12-25-212536-euler-characteristic-zero-realizes-diagrams-of-local-systems-inside-singularity-categories.md)
to a short elimination. In particular it specifies the ordinary algebra
and verifies the bounded dual condition.

**Subdivision.** Use separate label names on the three covered posets.
Write 0 for the central piece. On each arrow of diagrams i→0 introduce
two copies a,b of the central poset. Pull back diagrams by the rule

    i → a ← b → 0,             U_i → f_i*U_i ← f_i*U_i → U₀.

The first two comparisons after pullback are identities. The last is
the given comparison. The total poset D has the original orders within
pieces. Across an arrow with space map f, put x≤y when x≤f(y).
Denote this exact functor by p*. At both a,b use at y the union of the
labels at f_i(y) and at y from the two original pieces. Label supports
are convex by monotonicity, and every comparable pair shares a label,
using the cover on the source of the comparison or on the central piece.

Write D_T for the positions carrying all labels of a set T, and k_{D_T}
for its line extended by zero. For scalar diagrams U,H with local
systems on the three pieces, we claim

    [p*U,p*H ⊗ k_{D_T}] = [U,H] for T empty, zero otherwise.            (8)

One can test the source on inductions from local systems at the three
pieces. Indeed the sum of the inductions of the entries surjects onto
U with kernel the central induction of the two pulled-back end entries.
For the central source (8) follows by adjunction and the cover. For an
end induction restrict to that branch including the centre, since the
source is extended by zero from this upper subset, an exact left adjoint
to restriction. All its arrow comparisons are identities after pullback.
Use the same presentation by inductions on this branch. Derived maps
are the fibre of the difference from four vertex terms to three arrow
terms, each arrow term taking maps from the pulled-back source to the
target at the head. In the row b→0 eliminate the vertex 0 by the identity
source comparison. Next eliminate b using b→a since its target comparison
is identity, including for the selected labels. Finally eliminate a
using i→a by the identity source comparison. These are invertible
diagonal blocks in a triangular matrix of complexes. Projection to i
therefore gives all maps. At i the labels give the cover vanishing, an
empty support, or the unmodified calculation. For empty T this projection
is inverse to pullback by adjunction. This proves (8) by the presentation.

**Changing coefficients.** Use R,M of §2 and an idempotent e at either
Kronecker vertex. We need precisely

    eM=k,   [M,M]=k·1 ⊕ k·x with |x|=1,   [M,R] bounded,
    O_R(M,R) ⊗ᴸ_R M = 0.

The [disjoint orbit calculation](../../representation-at-infinity/notes/2026-12-26-104633-finite-windows-for-tensor-operations-and-their-cones.md#5-a-disjoint-orbit-instead-of-a-terminating-orbit)
proves all four. At u with labels I_u put R_u=R^{⊗I_u}, M_u=M^{⊠I_u}.
For u≤v let F_uv evaluate lost factors at e, retain common factors and
insert M on new factors. The operations are exact and compose by convexity
and eM=k. Take the ordinary algebra A with (v,u) block F_uv(R_u) for
u≤v, zero otherwise. Right actions come from right multiplication.
Multiplication comes from composition, using F_uv(X)=F_uv(R_u)⊗_{R_u}X
by presentations. Send a scalar diagram K to ΨK with entries M_u⊗K_u,
using F_uv(M_u)=M_v on comparisons. This is exact.

The scalar vertex projective at u goes to induction J_u M_u. Resolve
p*U by scalar vertex projectives and apply Ψ. Taking maps to Ψp*H gives
a finite-column spectral sequence

    Ext_D^p(p*U,p*H ⊗ 𝓔^q)  ⇒  Ext_A^{p+q}(Ψp*U,Ψp*H),

where 𝓔_u=[M,M]^{⊗I_u}. Indeed by induction adjunction the first page
takes maps from M_u to M_u⊗(p*H)_u. On comparisons these maps evaluate
at e on lost factors, preserve common factors and insert identities
on new factors. This follows by restricting the map of inductions to
the later vertex and using exactness of F_uv on extensions. Hence
𝓔^q is a sum of k_{D_T} for |T|=q, by choosing x exactly at T in
a fixed order of the labels. By (8) only q=0 remains. The actual
comparison is injective since evaluating at e on every factor recovers
the scalar diagram, and is therefore an isomorphism. Truncations extend
this to complexes with piecewise locally constant cohomology.

**Passage to singular maps.** Let p_u denote the block idempotent.
The regular dual of J_v M_v on the u-block is zero unless u≤v and then
equals O_{R_v}(M_v,F_uv(R_u)) by adjunction. This is bounded by the
two bounds on [M,R] and [M,M], since a retained position contributes
O_R(M,R), a new one O_R(M,M) and a lost one eR. To compute the first
term of the comparison triangle with target J_u M_u, tensor that block
over R_u with M_u in the derived sense. A common position contributes
O_R(M,R)⊗ᴸ_R M=0. There is always such a position, so this whole term
vanishes. The factor calculations follow by external tensor products
of projective resolutions over k, truncating the bounded duals before
the derived tensor. Both conclusions extend to the thick closure of
the inductions by triangles and summands. This includes our images
by the scalar projective resolutions. The grading check is §2.

Apply §1 to the graded image Z of V. Equations (1), (2), (4) hold.
This gives the symmetric module and the infinite family over an ordinary
algebra of finite global dimension from **the same scalar diagram**.
The latter algebra differs from the symmetric one. The untwisted family
works also in characteristic two with an infinite-order unit. The sign
construction makes no symmetric assertion in characteristic two.

## 5. A second choice of the middle space in any characteristic

The same two rows can be separated by a map of graphs instead of
reflection. This version uses the full cover theorem. Let K contain
a unit of infinite order and a root of unity ζ of order
a>1 coprime to the characteristic in positive characteristic. Work first over K. Keep W and the two
projections of §3, using ζ in place of −1 on C₁. Take another graph
W′ of two circles and map it to W by g of degree a on the first loop,
degree one on the second. Subdivide the source loops to give an actual
simplicial map. Thus g*λ is trivial **and** g* on ordinary H¹ is invertible.

Use for Z₀ the total poset of the following diagram of spaces,
with S as in §3 and s a fixed point of that poset,

    W  ←──g──  W′  ──(1,s)──→  W′×S.

In other words, the two ends are below the middle in the order of
diagrams, with comparisons determined by the displayed maps of spaces
as in §4. The projection to W is identity on W, g on W′ and g pr₁ on
W′×S. This is an order map. The two end maps to circles again factor
through this projection. The poset is connected and has Euler characteristic
χ(W)+χ(W′×S)−χ(W′)=0 by the induction presentation.

For either the constant or the λ coefficients pulled back from W,
maps from the constant are the fibre of

    O(W) ⊕ O(W′×S) → O(W′),

writing O for cochains with the specified coefficients. The second
restriction is split by projection. Thus we have the W cohomology
and in addition the cohomology of W′ raised three degrees, by the
product formula and triviality on W′. More precisely the latter is the
kernel of restriction to W and restricts isomorphically onto the
kernel of section restriction in the product. This description respects
multiplication by pullbacks of classes on W by naturality. Consequently
for λ the low part is one line in degree one. The high part is one
line in degree three and two in degree four, with the actions on the
degree-three generator given precisely by g*. This proves (5)–(7).
The [general realization theorem](2026-12-25-212536-euler-characteristic-zero-realizes-diagrams-of-local-systems-inside-singularity-categories.md)
now applies to this central poset and the two original circles, using
the grading argument of §2. The internal pieces W,W′ do not need covers.
This variant trades the explicit cover in §4 for the existence theorem.

Thus for **every** k with an infinite-order unit we can construct a
finite-dimensional symmetric k-algebra with a nonprojective module
having zero positive self-Ext. Outside characteristic two take K=k
and a=2. In characteristic two adjoin a primitive cube root if necessary
and take a=3. Regard the resulting K-algebra as a k-algebra. Its modules,
projectives and Ext do not change as abelian groups. A symmetrizing
functional composed with any nonzero k-linear functional K→k remains
symmetrizing, since a nonzero pairing value can be rescaled arbitrarily
over K. This last step makes no splitness assertion over k.
