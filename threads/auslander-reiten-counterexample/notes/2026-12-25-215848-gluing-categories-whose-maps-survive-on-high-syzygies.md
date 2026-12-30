# Gluing categories whose maps survive on high syzygies

Date: 2026-12-25T21:58:48+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Suppose we can compute with a collection of modules
as if its ordinary derived maps were already its
maps in the singularity category. Can we do the same
with **diagrams** of such modules? In particular, can
we allow exact functors on the arrows which take
projectives to modules of infinite projective
dimension?

We prove a closure theorem. There is a path criterion
for the given algebra. If each arrow separately
satisfies the criterion, we can always arrange that
the composites cause no further conditions. Even
the single-arrow condition can be removed under
a boundedness hypothesis, using one auxiliary module.
For the Auslander–Reiten conjecture (ARC) this
separates choosing a complex with no positive
self-maps from constructing an algebra in which
those calculations survive.

All algebras are finite-dimensional over a field k
and all modules are finite left modules. All quivers
in the theorem are finite acyclic, with no relations
between paths. The algebras at their vertices can
have relations. Use cochains, with [s] lowering
degrees by s. Repository results cited below have
status proved/agent.

## 1. The property to preserve

Write O_R(X,Y)=RHom_R(X,Y) and [X,Y]_R for its
graded cohomology, omitting R when clear. Use
the bounded derived category. Let

    I_R(X,Y) = O_R(X,R) ⊗ᴸ_R Y.

Using bounded-above projective resolutions with finite
terms, this is the subcomplex of maps with only
finitely many nonzero components on each diagonal.
Indeed tensoring with the second resolution uses
direct sums and each term of the first resolution
is finite projective. The quotient computes maps
in the singularity category, the quotient of the
bounded derived category by bounded projectives.
See [the calculation on tails](2026-12-25-182111-a-diagram-of-partial-injections-computes-the-maps-between-high-syzygies.md#4-what-changes-on-high-syzygies)
and the references there. Thus I_R(X,Y)=0 means
that the natural comparison of ordinary with singular
maps in **all degrees** is an isomorphism. Here and
below zero for a complex means acyclic.

At vertex i choose an algebra R_i and a collection
𝒰_i of modules, allowing zero and finite direct sums.
Write 𝒞_i for the thick subcategory they generate,
that is, close under shifts, cones and summands too.
Our hypotheses on each vertex are

    [U,R_i], [U,V] are bounded,        I_{R_i}(U,V)=0                    (1)

for all U,V in 𝒰_i. They extend to 𝒞_i by triangles.
In particular the quotient to the singularity category
is fully faithful there. The bounded regular test
[U,R_i] lets a high syzygy see this information by
ordinary positive Ext.

Use exact k-linear functors F_a on arrows a:i→j
and assume F_a(𝒰_i)⊆𝒰_j up to isomorphism. One may
enlarge the collections to include the required images
before checking (1). A representation has a module
X_i at each vertex and a map F_a X_i→X_j on each
arrow. The ordinary algebra Δ has one bimodule
F_p(R_i) for each path p:i→j, where F_p is the
composite. The right action comes from the right
multiplications of R_i. The tensor description
of an exact functor follows first on free modules
and then on presentations. Multiply by composition.
Trivial paths give the vertex algebras.

Let 𝒞 be the full subcategory of the bounded derived
category of Δ whose vertex restrictions lie in 𝒞_i.

**Goal.** Find an ordinary algebra Γ and an exact
functor Φ on modules such that on 𝒞

    [X,Y]_Δ  →  [ΦX,ΦY]_Γ  →  [ΦX,ΦY]_{D_sg(Γ)}                          (2)

are isomorphisms and [ΦX,Γ] is bounded. In particular
both compositions and extension classes are preserved.
We want to design X in the original diagram, where
one can ignore projective resolutions over Γ.

## 2. An exact test on paths

For the identity Φ and Γ=Δ, the goal holds if and
only if on every path p:i→j, for U in 𝒰_i, V in 𝒰_j,

    [V,F_p(R_i)] is bounded,                                            (3)
    O_{R_j}(V,F_p(R_i)) ⊗ᴸ_{R_i} U = 0.                                 (4)

The tensor in (4) uses a resolution of U over R_i.
One must keep the resolution from **before** applying
F_p. Computing I_{R_j}(V,F_p U) instead would use
a resolution by R_j-projectives. These agree if
F_p preserves projectives, but can differ otherwise.

### Proof

Let J_i denote induction from vertex i. It places
one copy of F_p(U) at j per path p:i→j. This is
exact, is left adjoint to the restriction to i
and preserves projectives. Every diagram X has a
natural resolution

    0 → ⊕_{a:i→j} J_j F_a X_i → ⊕_i J_i X_i → X → 0.                     (5)

For the component indexed by an arrow subtract the
structure map at its head from the inclusion at its
tail followed along that arrow. At each vertex this
eliminates every positive-length path by its first
arrow, leaving the original entry. This proves
exactness. The same formula works on complexes.
Consequently 𝒞 is thickly generated by J_i U for
U in 𝒰_i. Here the hypothesis about images ensures
that all these inductions belong to 𝒞.

By adjunction the ordinary maps from J_j V to J_i R_i
are exactly the sum of the tests (3) over p:i→j.
These targets generate the projectives by sums
and summands. For maps with finite support from
J_j V to J_i U, the regular dual of J_j V on
the right i-th block is the same adjunction
calculation. Tensor it over R_i with a projective
resolution of U. This is the finite-component
calculation because that resolution induces to a
projective resolution of J_i U. Equivalently use
associativity of derived tensor with the induction
bimodule. Thus

    I_Δ(J_j V,J_i U)
       ≃ ⊕_{p:i→j} O_{R_j}(V,F_p(R_i)) ⊗ᴸ_{R_i} U.                      (6)

It is enough and necessary to test the generators,
and a finite direct sum vanishes exactly when each
summand vanishes. This proves the assertion. For
trivial paths these are precisely the regular and
singular tests in (1).

## 3. Subdivision preserves ordinary derived maps

Two operations are useful on an arrow labelled F.
They do not require (1).

* For F=HG insert a vertex with the algebra
  intermediate between G and H. Replace the arrow
  of a representation by

      U → GU → V

  with labels G,H. The first map is the identity
  on GU and the second is the given map HG U→V.
* Duplicate an endpoint of the arrow using the
  identity functor towards a new copy, placing
  the same module there with the identity
  comparison. One may also introduce the new
  copy **as the source** of this identity, with
  the original outgoing arrow starting at the copy.

For clarity, the patterns we use from these rules
are the following. At a factorization insert

    i → B ← B → j                  with labels G, id, H,               (7)

giving both copies the value GU and the actual
structure map on the last arrow. To separate an
incoming arrow from all arrows leaving j, use a
private copy of j on this incoming arrow,

    i → j′ ← j                     with labels F, id,                  (8)

giving j′ the value at j. Each private copy is
used only for the indicated comparisons.

Each replacement is exact and fully faithful on
the **whole bounded derived category**. Here is
a direct proof. Applying maps into Y to (5) gives
the long exact sequence comparing

    ⊕_i [X_i,Y_i]^m → ⊕_{a:i→j} [F_a X_i,Y_j]^m,                         (9)
    (b_i) ↦ (Y_a F_a(b_i) − b_j X_a)_a.

It calculates [X,Y]^m by the kernel in degree m
and the cokernel in degree m−1. In the subdivided
diagram an identity comparison removes its arrow
term and one new vertex term by an isomorphism.
In (7) the first two equations set the new entries
successively to G(b_i) and G(b_i). The last then
has the old expression Y_a F(b_i)−b_j X_a. In
(8) the identity equation sets the new entry to
b_j. These eliminations preserve both kernel and
cokernel in every degree.

Here is why this calculation is natural for the
map on derived Hom induced by subdivision. Compare
(5) for the new diagram with the subdivision of
(5) for the old one. Map each new vertex induction
to the subdivided middle term by adjunction. At
an old vertex use the inclusion for its trivial
path. At a new copy use that same inclusion from
the vertex supplying its value, applying G when
the value is GU. On each new identity comparison
the difference of the two lifts is zero. On the
arrow bearing the old structure map the difference
is precisely the image of the old arrow relation.
Thus the map on kernels in (5) is zero on the
identity comparisons and uses the old arrow
summand at the other comparison, by adjunction.
This gives a map of short exact sequences, the
identity at the diagram being resolved. After
applying derived maps into the second diagram
we obtain exactly the comparison of (9) which
inserts the specified vertex values, the old
arrow value and zeros on identity comparisons.
The eliminations prove full faithfulness by
the long exact sequences. The argument applies
termwise to bounded complexes.

### The consequence for compositions

Suppose each individual arrow satisfies (3)–(4).
Apply (8) to separate all incoming arrows from
outgoing arrows. For instance one may use (8)
on every arrow. The resulting quiver has no
paths of length two. All new comparisons pass
(3)–(4) by (1). Thus §2 proves (2). More generally
we may factor each arrow into several operations
for which the tests hold separately, introducing
new vertices for the intermediate operations.
The intermediate collections are required to
satisfy (1) and to contain the relevant images.
Separate any consecutive operations using a
reversed identity as in (7), and use (8) at old
vertices where necessary. This proves the same
conclusion. It also gives a precise reason for
subdividing at just the places where we cannot
verify the composite test.

## 4. A universal factorization by tensoring

**Closure theorem.** Suppose (1) and the boundedness
test (3) on individual arrows only. Assume there
is an auxiliary module L over A satisfying (1)
by itself, with a line eL=k. Then we can achieve
(2) for the whole original quiver and its chosen
subcategory. No test (4) on the original arrows
or their composites is required.

One may take the auxiliary module from among
the original modules if one has a line. Over
a field with an infinite-order unit it is always
available, by the example in §6.

To prove this, factor an arbitrary exact functor
F:R-mod→S-mod as follows,

    R  →  A⊗R  →  A⊗S  →  S
         L⊠−       1⊠F       e

where the labels in order mean inserting L,
applying F with the A-action retained, then taking
the e-space for A. The composite is F on every
module. The intermediate choices are L⊠U and
L⊠V with U,V in the chosen collections at R,S.
Use their finite sums. They satisfy (1) by
tensor products. For the I calculation take
regular duals on both sides, truncate above the
bounds, then tensor with projective resolutions.
This gives the tensor of the two I calculations.

Here is the check of (4). In order, the complexes
on its left side are

    O_A(L,L) ⊗ₖ I_R(U′,U),

    I_A(L,L) ⊗ₖ (O_S(V,F(R)) ⊗ᴸ_R U),

    (eA ⊗ᴸ_A L) ⊗ₖ I_S(V′,V).

In the last test the argument at the source is
L⊠V. Indeed the regular targets along the arrows
are L⊠R, A⊠F(R), eA⊗ₖS, respectively. Applying
ordinary derived Hom first gives bounded complexes
by (1) and (3), proving the new instances of (3).
The displayed tensor formulas follow by using
product resolutions over the source algebras.
They vanish by (1) at R,A,S respectively. This
is exactly why each operation can be used even
if F takes projectives to nonperfect modules.
Now apply §3. For example the arrow U→V with
structure map FU→V may be replaced by

    U → L⊠U ← L⊠U → L⊠FU ← L⊠FU → V,

using identities after the indicated functors
except on the last comparison. For a further
subdivision at the old head use (8).

### A useful special case

Often the desired functor already has the form

    U ↦ L⊠F(U),

with target A⊗S. In that case stop after the
second operation. Here the selected U's and L
satisfy (1). The selected S-modules V containing
the F(U)'s need only have bounded [V,V′], [V,S]
and [V,F(R)]. Indeed L⊠V has (1) because the
obstruction I on its first factor is zero. This
works with arbitrarily many incoming functors
if the bounds are checked for each.

There is no need for a line on L in this special
case. Only one break, (7), is required on each
incoming arrow if the old shape already has no
composable arrows. This includes the span in §6.

## 5. How this produces ordinary ARC counterexamples

Take a nonzero Z in 𝒞 with [Z,Z]^{>0}=0, a
presilting object. The construction above is
independent of Z. The regular bound and ordinary
self-map calculation now have separate roles.

Take a bounded-above projective representative P
of ΦZ with finite terms. Choose n≥0 so that ΦZ has
no cohomology below −n and [ΦZ,Γ] vanishes above n.
Then

    K = coker(P^{−n−1}→P^{−n})

has Ext^{>0}(K,Γ)=0 by truncation and shifting.
In the singularity category K represents ΦZ[−n].
So it has infinite projective dimension by (2).
Its positive ordinary self-Ext equals its positive
singular self-maps, since the finite-component
complex has no positive cohomology by regular
vanishing. Indeed truncate the regular dual above
zero before tensoring with its resolution. Thus

    Ext^i_Γ(K,K) = [Z,Z]^i_Δ                 for every i>0.

This proves ARC failure. Conversely vanishing of
these positive self-extensions implies the same
presilting test in the original diagram.

For pairs of modules the consequence can be read
without complexes. If n exceeds the regular bound
of both images, then in every positive degree the
ordinary Ext groups of their n-th syzygies are the
original Ext groups, compatibly with products. For
different syzygy orders r,s≥n, use

    Ext^i(ΩʳΦX,ΩˢΦY) = [X,Y]^{i+r−s},       i>0,

allowing the right side to vanish in negative
degrees. The comparison comes from (2) and the
syzygy connecting maps.

## 6. Choosing the complex on a fork

The following part is an ordinary calculation in
the original category. Suppose two exact functors
lead into a common algebra H,

    R₁  →  H  ←  R₂,             labels T₁,T₂.

Take U at the left, V at the right. Use X supported
at the left alone and Y induced from V, so its
middle is T₂V. Set

    C^j=Ext^j_H(T₁U,T₂V).

Then

    [X,X]=[U,U],          [Y,Y]=[V,V],           [Y,X]=0,
    [X,Y]^i=C^{i−1}.

Indeed Y is induced and a resolution of X by
inductions uses J_H T₁U→J₁ U. This also determines
the end actions by the two functors T₁,T₂.

For d≥0 take z∈C^d and form the triangle
Y→Z→X[−d]→Y[1] with last arrow corresponding
to z. Define the comparisons

    δ_j : Ext^j(U,U) ⊕ Ext^j(V,V) → C^{d+j}
          (u,v) ↦ z T₁(u) − T₂(v) z,

absorbing any shift sign into one column. Then
[Z,Z]^{>0}=0 exactly when δ₀ is onto and δ_j is
bijective for every j>0. Indeed on the two-term
cone the reverse component of the matrix of maps
is an acyclic quotient, by [Y,X]=0. The off-diagonal
part of the remaining triangular complex gives a
short exact sequence in degree j with coker δ_{j−1}
on the left and ker δ_j on the right. The connecting
maps are the two compositions by the class of the
cone. Equivalently use the two long exact sequences
of maps for the triangle.

Once (2) holds one can take an ordinary extension
with class z,

    0 → ΩⁿΦY → K → Ω^{n+d}ΦX → 0,

for n sufficiently large as in §5. Its regular
vanishing follows immediately. In the singularity
category its triangle is the one for ΦZ shifted
by −n, by the connecting maps used in §5. Thus the
δ test is precisely the ARC test for this extension
when Z is nonzero. For example restriction to the
right shows Z nonzero whenever V≠0.

### The input from hereditary representation theory

Take a Kronecker representation with two square-zero
differentials, commuting with one arrow and commuting
up to q with the other, for a unit q of infinite
multiplicative order. Let R be its algebra and M
the pair of lines with identity arrows and zero
differentials. Then M satisfies (1) with

    E=[M,M]=k·1⊕k·x,           |x|=1.

Indeed the pairs of Kronecker arrows (1,q^r) are
perpendicular at different parameters by the two
linear equations on vertex scalars and heredity.
The [resolution of the twisted differential](2026-12-25-181147-three-quiver-diagrams-and-one-nonsplit-extension.md#1-the-input)
computes self-Ext in one direction and the
[exact rows](2026-12-25-181147-three-quiver-diagrams-and-one-nonsplit-extension.md#7-one-differential-arbitrary-regular-bound-and-the-exact-row)
compute I in the reverse direction. For the last
claim take the cohomology of the regular dual
first, truncating above its bound. All subsequent
rows vanish. We use only (1), the given E and
a line eM=k from here on.

### Two familiar calculations

Over A, the algebra of the fork R→R⊗R←R with
labels −⊠M and M⊠−, take L=(M,M⊠M,M) with identity
comparisons. This fork **already** satisfies the
path tests for the displayed modules. At the
middle use M⊠M, which has (1) by tensor products.
On an arrow (4) is I_R(M,M)⊗ₖO_R(M,M) up to
order, and (3) holds by the bounds on M. So L
satisfies (1). Its ordinary calculation (9)
compares E⊕E to E⊗E by the two inclusions, after
eliminating the common middle value. Only the
common scalar and the cokernel class of x⊗x remain,
the latter in degree three. Write

    [L,L] = k·1⊕k·z,           |z|=3.

Over W, the fork R→k←R using e at both sides,
take P=(M,k,M). Define

    G₁(U)=(U,eU,M⊗ₖeU),          G₂(U)=(M⊗ₖeU,eU,U)

with the evident identity comparisons. Both send
M to P. Formula (9) gives [P,P] equal to k
in degree zero and k² in degree one, with the
two end projections reading the two coordinates.
The classes G₁(x),G₂(x) are the two coordinate
vectors. Moreover [P,W] and [P,G_i(R)] are bounded
by (9), since one tests M against projectives
or M at the ends and the middle is over k.

### The diagram to calculate, and the algebra to use

Now use R₁=R₂=R, U=V=M and the three-vertex fork

    R → A⊗W ← R,          T_i(U)=L⊠G_i(U).

Then C=[L,L]⊗[P,P]. For the class z⊗1 of degree
d=3, δ₀ is onto its line and δ₁ is invertible,
with columns z⊗G₁(x) and z⊗G₂(x) up to signs.
All later tests are zero against zero. Thus we
have obtained the presilting object.

Section 4, in its special case, now gives the
algebra for (2). For each arrow insert the
factorization through A⊗R, separating the two
operations by a reverse identity. We obtain

    R → A⊗R ← A⊗R → A⊗W ← A⊗R → A⊗R ← R.

The marked families at the three types of vertex
are generated by M, L⊠M and L⊠P. All hypotheses
were checked above. This derives the seven vertices
from the general theorem. Taking n=5 and n+d=8
works by the [regular bounds](2026-12-25-181147-three-quiver-diagrams-and-one-nonsplit-extension.md#the-regular-bounds)
and §5. This is the same module as in the
[ordinary construction](2026-12-25-181147-three-quiver-diagrams-and-one-nonsplit-extension.md#the-module-for-arc).

The only features needed from the sphere in this
calculation are (1) and a one-dimensional highest
self-map in some degree d≥2 with a gap at d−1.
Lower groups can be arbitrary. The gap ensures
that C^d is exactly one line and the highest
group C^{d+1} has the two independent products.
One may also change the end modules or use other
functors, applying the same δ test.

## 7. The actual lost class on the original fork

In this example one can identify the error in
using the original three-vertex algebra Δ directly.
Let B=L⊠P. On the incoming arrow from the right
the obstruction (4) for the chosen modules is

    O_A(L,L) ⊗ₖ (O_W(P,G₂ R) ⊗ᴸ_R M).

Compute the second factor by (5) on W. As a
right R complex O_W(P,G₂ R) is the fibre of

    (O_R(M,M)⊗ₖeR) ⊕ O_R(M,R) → eR,

using restriction to e with opposite signs.
Indeed the common centre map eliminates one
equation. Tensoring over R with M changes the
first summand to O_R(M,M), the second to
I_R(M,M)=0 and the target to k. The fibre thus
has just k·x in degree one. Under the natural
map to O_W(P,P) it goes to the class on the
**first**, collapsed branch. To see this, project
to that branch. There the comparison is the
identity under eR⊗ᴸ_R M=k, while the other branch
comparison factors through I_R(M,M). Projection
of [P,P] onto the two branch groups is an
isomorphism in degree one.

For the pair X,Y above, the resolution
J_H B→J₁ M of X and the vanishing of maps from
J₁ M to Y, also with finite support, give

    I_Δ(X,Y) ≃ I_Δ(J_H B,J₂ M)[−1].

This is (6) for the right arrow shifted by −1.
Its map to O_Δ(X,Y) is injective on cohomology,
with image the collapsed branch class and its
product with z, in degrees two and five. Thus
ordinary degree five has dimension two and
singular degree five has dimension **one**.
It is exactly the column needed for cancellation
that disappears. In particular the path conditions
serve a stronger purpose than convenient estimates
in a dimension-shifting argument.

## 8. A second realization using a cone on the tensor factor

In the special case of §4 there is also a canonical
solution which keeps the shape of the original star.
It explains the role of cones in the [double mapping
cylinder](2026-12-25-171449-a-double-mapping-cylinder-and-two-complementary-constant-diagrams.md). The following argument
applies to any number of independent sources with
arrows into a common sink, carrying functors

    R_i-mod → (A⊗S)-mod,        U ↦ L⊠F_i(U).

Keep all the hypotheses in the special case of §4.
Use the one-point coextension C of A by L. In left
module conventions its diagrams are an A-module N,
a space B and a map

    D L ⊗_A N → B,         or equivalently     N → L⊗ₖB,

where D is vector-space duality. Write r for
restriction to A. Two properties determine the use
of this cone. Its new injective T is L→L with B=k,
and

    [T,T]=k in degree zero,          rT=L.
    Restriction r preserves projectives.

Indeed T is coinduction from the new sink, and old
projectives restrict to old projectives while the
new projective restricts to zero. Further [T,C] is
bounded. For example use [the calculation of the
regular test at a new sink](2026-12-25-204458-from-generalized-auslander-reiten-to-auslander-reiten-over-the-same-field.md#1-an-injective-with-one-distinguished-line),
which uses just bounded [L,L] and [L,A] for this
assertion. Explicitly the two terms needed to build
T by derived induction are induced from L and from
the cone of D L⊗ᴸ_A L→k at the new vertex. The
latter complex is bounded by duality with [L,L].
The two regular tests are therefore bounded.

Replace the source algebras by C⊗R_i, retaining
A⊗S at the centre, and use r⊠F_i on arrows. On
representations replace each source U by T⊠U and
keep the centre and the structure maps unchanged.
This exact functor is fully faithful on the whole
bounded derived category. Indeed the vertex maps
in (9) agree by [T,T]=k, and the arrow maps agree
by rT=L. More explicitly the functor takes each
induction to induction of the transformed vertex
object, so this identification of (9) respects the
maps by the induction presentation.

At a source the new choices T⊠U satisfy (1),
since I on U vanishes. At the centre the choices
L⊠V satisfy (1) by the vanishing on L. For an arrow,
the regular test from L⊠V has factors O_A(L,rC)
and O_S(V,F_i(R_i)), both bounded. Its test (4)
has as first factor

    O_A(L,rC) ⊗ᴸ_C T  ≃  I_A(L,L) = 0.

To see the isomorphism take a projective resolution
of T over C. Applying r gives a projective resolution
of L over A, and rC⊗_C− is r. One can therefore
compute the displayed tensor by first using
O_A(L,rC)=O_A(L,A)⊗_A rC since rC is left
projective. This proves (2) by §2.

The cone thus does precisely what is requested of
the auxiliary factor. On ordinary self-maps T
contributes only a scalar. On restriction it produces
the desired L, and it produces L together with a
projective resolution whenever we begin with a
projective resolution of T. In §6 one can therefore
use the three-vertex shape directly, with these new
source algebras. In this example n=5 still works.
The bounds on M,L,P tested against projectives are
1,3,1 by (9). The last bound uses that the centre
of the wedge is over k. The same calculation bounds
[P,G_i(R)] by 1. The preceding induction triangle
gives 4 for T since [L,L] ends in degree three.
Thus the new source bound is 5 and the central
and arrow bounds are 4. For X supported on one
source allow one extra degree on the central term
of its induction presentation. This still gives
5. For Y induced from the other source the bound
is already 5.
