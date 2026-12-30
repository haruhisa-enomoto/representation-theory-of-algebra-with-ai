# Euler characteristic zero realizes diagrams of local systems inside singularity categories

Date: 2026-12-25T21:25:36+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

A directed diagram may have a space at each vertex.
It may use arbitrary maps between the spaces,
including constant maps. A representation is a
local system at each vertex, with maps between
the resulting systems along the arrows. Use all
derived maps of the underlying representations,
so, for example, maps on a constant line include
the cohomology of its space.

We give a uniform way of making such representations
into modules over a finite-dimensional algebra. For
a field with a unit of infinite order the passage
preserves all derived maps even after passing to
the singularity category. Within the construction
below the exact condition is

    every connected component of every vertex space
    has Euler characteristic zero.                                      (1)

The base poset itself can have any Euler characteristic.
There is no compatibility condition between the maps
of spaces and the auxiliary covers used to build the
algebra. One can even use a map collapsing one whole
space to a point.

Consequently a nonzero complex of these representations
having no positive self-maps gives a counterexample to
the Auslander–Reiten conjecture (ARC). For this last
assertion any field works, using a different input with
a long finite part of its resolution. The whole procedure
leaves the problem of finding the complex on the original
diagram. We give an example and the two-column test in
§6. The algebra only uses tensor products and exact
functors on one finite poset.

## 1. The precise statement

Use finite left modules over finite-dimensional algebras
over a field k. Let J be a finite poset. For i in J
take a nonempty finite poset P_i and for i≤j take
order maps f_ij:P_j→P_i, composing strictly and with
f_ii=1. The vertex space is the order complex |P_i|.
One can use face posets for diagrams of finite simplicial
complexes and simplicial maps. Form the poset C with

    (i,x) ≤ (j,y)      if i≤j and x≤f_ij(y).

Write [V,W] for all graded derived maps in Dᵇ(kC-mod).
Here kC is the category algebra. Its modules are diagrams
of representations V_i of P_i with compatible maps
f_ij* V_i→V_j, where f* on a map of posets means
**restriction along f**, or pullback. Let 𝓛 consist of
the complexes whose cohomology takes all comparisons
within each P_i to isomorphisms. These coefficient
systems on P_i are called local systems. The category
𝓛 is thick by the long exact sequences of cohomology.
We use the full subcategory description of 𝓛, without
any assertion about Ext taken inside a category of
local systems.

**Theorem.** Suppose (1). Given any finite-dimensional
k-algebra R and finite R-module M with eM=k for an
idempotent e, we construct an algebra Γ and an exact
functor

    Φ : kC-mod → Γ-mod.

Its derived functor is fully faithful on 𝓛. If in
addition

    E=Ext*_R(M,M) is bounded,       Ext^{>h}_R(M,R)=0,
    I=RHom_R(M,R) ⊗ᴸ_R M = 0,                                       (2)

then the composite with Dᵇ(Γ-mod)→D_sg(Γ) is fully
faithful there too. Here D_sg is the quotient by
bounded complexes of finite projectives. A nonzero
V∈𝓛 without positive self-maps gives an ordinary
module K over Γ of infinite projective dimension
with Extⁱ(K,K⊕Γ)=0 for every i>0. For this last
implication one may weaken I=0 to a finite bound
depending on V, as in §5.

With q of infinite multiplicative order one may
always take R to be the algebra of Kronecker
representations with one twisted differential,

    U ⇉ V            by A,B,          d_U²=d_V²=0,
    A d_U=d_V A,                     B d_U=q d_V B.

Use M given by k ⇉ k with both arrows 1 and both
differentials zero. This gives (2) with h=1 and

    E = k in degrees zero and one only.                                (3)

Indeed the quiver equation matrix between such points
with second arrows u,v has determinant ±(u−v). At
u=v it has rank one. Apply the projective resolution
and the exact rows for the [twisted differential](2026-12-25-181147-three-quiver-diagrams-and-one-nonsplit-extension.md#7-one-differential-arbitrary-regular-bound-and-the-exact-row).
The exact rows compute I by first taking cohomology
of the regular dual truncated above the regular bound,
as in [the finite cone criterion](2026-12-25-182111-a-diagram-of-partial-injections-computes-the-maps-between-high-syzygies.md#6-producing-ordinary-counterexamples).
All repository results used here have status proved/agent.

**Necessity within this construction.** For input (3)
full faithfulness forces (1) if the images are finite
sums, shifts and successive cones of modules induced
from nonempty tensor powers as in §4. This holds for
ordinary derived maps, and separately for singular
maps under I=0. We make no claim of necessity for
other realizations in arbitrary singularity categories.

## 2. The combinatorial instructions

The [cover theorem](2026-12-25-212134-covering-a-finite-space-when-its-euler-characteristic-vanishes.md)
gives for each i a poset Q_i, a homotopy equivalence
on realizations induced by r_i:Q_i→P_i, and a section
s_i with r_i s_i=1. The finite sets of labels active
at the points of Q_i have the following properties.

* Each label is active on a convex set. Every
  comparison has some label active at both ends.
* On any nonempty selection of labels take the
  intersection D of their active sets. The constant
  line k_D extended by zero satisfies

      H(Q_i,F⊗k_D)=0

  for any local system F. Here H denotes all Ext
  from the constant line. The tensor product of
  representations at the same poset is pointwise.

For a polygonal circle one can use the poset itself
and the half-open arcs of two edges described there.
For spaces already equipped with covers use r_i=s_i=1.
Use separate names for labels at different i.
Replace f_ij by s_i f_ij r_j for strict comparisons
and use identities otherwise. For now write P_i
and f_ij for the resulting covered diagram. We justify
this first change of diagrams in §3.

### Insert two intermediate vertices on each arrow

For all of J at once take the poset B of triples

    (a,m,b),        a≤m≤b in J.

Order the outside entries in the given direction
and the middle one in reverse. Thus for one arrow
0→1 we have exactly

    000 → 001 ← 011 → 111.

Over (a,m,b) use the space P_b. The maps of spaces
use the last entry. This defines another poset D,

    (a,m,b,x) ≤ (a′,m′,b′,y)
    if a≤a′, m≥m′, b≤b′ and x≤f_bb′(y).

There is an order map and hence an exact pullback

    p : D → C,          (a,m,b,x) ↦ (a, f_ab(x)).

Thus at a triple take the representation from the
first entry and view it on the space of the last.
For a single arrow U→V with space map f the new
representation has values

    U → f*U ← f*U → V,

using identities on the two middle comparisons
with f*U as target after pullback.

At u=(a,m,b,x) put the following set I_u of labels.
Use **all** i between a and b, including the ends.
From i take exactly those labels active at f_ib(x).
Between two comparable points match each common
label with itself. These partial injections compose,
since each activation set is convex in D by the
inequalities and convexity in its own P_i. In
particular a label present at the ends cannot be
lost in between. Every comparison keeps a label.
Indeed the two intervals overlap since

    a ≤ a′ ≤ m′ ≤ m ≤ b ≤ b′.

At i=a′ the images of x,y are comparable so they
share a label. This includes all composites, and
explains the role of the reversed middle entry.

### Replace a vector space by a module

At u use the algebra R^{⊗I_u}. For u≤v use the
following exact functor on modules,

1. apply e in the positions lost,
2. keep the common actions,
3. tensor over k with M in each new position.

Take the ordinary algebra Γ of compatible diagrams
with these functors. Explicitly the (v,u) block for
u≤v is the functor applied to the regular module at u
with its right action from right multiplications.
Composition uses eM=k, and all other blocks are zero.
Inserting a position and then losing it removes a
copy of k. Thus the multiplications are associative.

In the pulled back diagram replace the space at u by

    M^{⊠I_u} ⊗ₖ (p*V)_u.

Here ⊠ is the external tensor product. Use the given
maps of spaces after the canonical identifications
of the copies of M. This is the functor Φ, including
the first change of diagram. We write T for the last
replacement alone. All operations are exact.

## 3. The scalar calculation

Here are some facts about the cohomology of a
diagram of posets, with details for use in the proof.
Write J_i U for induction of a P_i-module U,

    (J_i U)_j = f_ij* U if j≥i,         0 otherwise.

This is exact, with right adjoint restriction to
the i-th piece. Inductions of local systems generate
𝓛 as a thick subcategory. Indeed the restrictions
to later vertices are again local systems. By
descending induction, removing the later vertices
from J_i U by a filtration gives the system supported
on i alone. Use this same filtration on an arbitrary
cohomology module and then the truncation triangles.

Consequently the change P_i←Q_i by the r_i in §2
preserves all maps on 𝓛. Pullback preserves the
displayed inductions. Testing from one of them
reduces to testing between local systems on P_i,
where the assertion follows from the homotopy
equivalence. More explicitly for local systems L,F
the calculation is H(P_i,L*⊗F), with L* the pointwise
dual using the inverse transports. Tensoring with L
has exact right adjoint tensoring with L*, so this
calculates Ext as claimed. These cochains compute
ordinary cohomology with local coefficients by the
chain description in the cover theorem. They are
homotopy invariant under the indicated pullbacks,
or one can use the prism homotopy with transport
along the homotopy. This also applies in the
calculation inside Q_i. We now work with the
covered diagram.

### The comparison on a nonempty set of labels

Let D_T be the subset of D where every label in a
set T is present. Allow T empty, giving D itself.
For V,W in 𝓛 we claim

    [p*V, p*W ⊗ k_{D_T}] =
       [V,W]       if T is empty,
       0           otherwise.                                           (4)

The first isomorphism is by pullback. It suffices to
take V=J_i U for a local system U, and W a module
locally constant on each piece. Indeed the generators
above and exact sequences in the two arguments then
give the assertion for complexes.

Restrict to a≥i. This is an upper subset, and p*V is
extended by zero from it. Extension by zero from an
upper subset is exact left adjoint to restriction,
so we may do this in derived maps. There p*V is a
local system on the **whole subset**, being the
pullback of U by (a,m,b,x)↦f_ib(x). Thus the left
side of (4) is cohomology with coefficients on
the b-th space at each triple given by

    (f_ib* U)* ⊗ f_ab* W_a ⊗ k_{D_T(a,b)}.                              (5)

Here D_T(a,b) is empty unless all the indices of
the labels in T belong to [a,b]. Otherwise it is
the intersection of their inverse images in P_b.
In particular (5) is independent of m.

We recall how to take cohomology first over the
spaces and then over the index poset. Take an
injective resolution of the coefficient diagram.
Restrictions to the individual spaces are still
injective there by exact induction. Taking sections
on each space gives a complex of injectives on the
base. Indeed this operation is right adjoint to the
exact pullback making a base point value constant
on its space, as one checks on compatible sections.
The maps of sections are pullback on the space
followed by the given coefficient map. On cohomology
these are the same operations on cohomology classes,
by functoriality, or by resolving the constant line
on each space. Sections on the base now give precisely
the sections of the original diagram. Using also a
projective resolution of the constant on the base
therefore gives the spectral sequence

    H^p(base, system of H^q on each space) ⇒ H^{p+q}(total).

In our calculation each such system is pulled back
from the poset

    L_i = { (a,b) : i≤a≤b },            ordered componentwise,

under π:(a,m,b)↦(a,b) for a≥i. In fact (5) gives
the system already on L_i. Along increasing pairs
pull back by f_bb′, use the structure map of W at
a→a′ and the comparison of the label lines. For a
label use the identity where present at both ends
and zero elsewhere. These assignments compose by
convexity even on L_i. They give the original
comparisons on the triples.

**Why taking sections over the triples works.**
For any system G on L_i the pullback π*G has
cohomology just G(i,i) in degree zero, by the
evaluation map at (i,i,i). To see this, pull
back first the injective at (c,d), a constant
line on the lower set of that pair extended by
zero. The resulting cohomology is that of the
poset of triples with

    i≤a≤m≤b,          a≤c, b≤d.

This poset is contractible. The identity is linked
to the constant by pointwise comparisons of order
maps replacing a first by i, then m by i, then b
by i. These maps remain in the indicated subposet.
Thus evaluation computes cohomology for these
injectives. Apply an injective resolution of G,
or the long exact sequences since the posets
have finite global dimension by directedness.

The spectral sequence consequently reduces to
evaluation at (i,i,i), where the label condition
in (5) is either impossible, a nonempty test of
the cover on P_i, or absent. In the first two
cases cohomology vanishes. In the third we get
[U,W_i], and the identification is restriction
to the original i-th space over (i,i,i). This
is inverse to pullback by the induction adjunction.
This proves (4).

## 4. Why arbitrary module coefficients work

Let A=kD and write L_u for the vector space with
basis I_u. The special case (3) of this part also
follows by applying the [exterior algebra formula](2026-12-25-182111-a-diagram-of-partial-injections-computes-the-maps-between-high-syzygies.md#2-the-exterior-algebra-rule)
to (4), since the coefficient systems Λ^q L split
over sets T of q labels. We prove the assertion
for arbitrary M, even if its self-Ext is unbounded.

The evaluation e gives a graded algebra map

    ε:E=Ext*_R(M,M) → k.

It is the action on the given line in degree zero,
and zero in higher degrees. The identity splits
it as a map of vector spaces. Write E=k⊕E′.
On D the coefficient system 𝓔 with value E^{⊗I_u}
uses ε at lost labels and inserts 1 at new ones.
Fix an order of all labels. As graded systems

    𝓔 = ⊕_T k_{D_T} ⊗ₖ (E′)^{⊗T},                                      (6)

including the empty set giving the constant line.

For the vertex projective A e_u its image under T
is induction from M^{⊠I_u} at u. This follows on
each component, since the comparison takes the
assigned module to the assigned module. For an
A-module Z we therefore have

    Ext^q_Γ(T(A e_u), T(Z)) = Z_u ⊗ₖ 𝓔^q_u.

Use adjunction and tensor products of projective
resolutions. The maps between these groups induced
by arrows are precisely the comparison maps on Z
and 𝓔. Indeed one first applies the exact arrow
functor to extensions and then the given arrow on
the target. Applied to the elementary products of
extensions in the different factors, this is ε on
lost labels, the identity on retained ones and the
insertion of units elsewhere.

For A-modules Y,Z resolve Y by finite sums of vertex
projectives and apply T. The resulting exact resolution
and an injective resolution of T(Z) give

    Ext^p_A(Y,Z⊗𝓔^q) ⇒ Ext^{p+q}_Γ(T(Y),T(Z)).

The resolution of Y can be taken finite. For
Y=p*V and Z=p*W in (4) only the empty T term of
(6) contributes, in row q=0. Thus the dimensions
agree with [V,W]. The maps on Ext are injective,
since T has an exact left inverse given by evaluation
at e on all positions. Indeed evaluation after any
of the arrow operations is just evaluation on the
original positions. Pullback is fully faithful
by (4). This proves the first assertion of the
theorem, first for modules and then on 𝓛 by the
long exact sequences.

### Necessity

Assume (3). Within the diagram construction each
space of derived maps between assigned inductions
has Euler characteristic zero. Indeed its summand
on a comparison u≤v is E^{⊗I_v}, of Euler
characteristic (1−1)^{|I_v|}=0. This passes to
finite sums, shifts and cones in both arguments.
For I=0 the same calculation applies to singular
maps when every comparison retains a position, as
below. But for the induction in C of the constant
on one component of P_i, the self-map Euler
characteristic is just that component's Euler
characteristic by adjunction. Full faithfulness
therefore forces (1). This argument only uses
the original diagram of spaces and the specified
class of possible images.

## 5. High syzygies

Here are explicit bounds. Suppose E is bounded, put

    g=max(h,0,top E),        r=max |I_u|,

and suppose ΦV is written using the assigned
inductions with shifts in [s,t]. A shift [l] lowers
cochain degrees by l. For instance take a bounded
projective representative of p*V over A (after the
first change of posets) and apply T term by term.
A term in degree j contributes shift −j. For
a module V one can take [0,l] where l is the
longest strict chain length of D. For a complex
with cohomology in degrees [c,d] one may use
[−d,l−c] by the truncation triangles.

The finite-component comparison of [the rule for
partial injections](2026-12-25-182111-a-diagram-of-partial-injections-computes-the-maps-between-high-syzygies.md#4-what-changes-on-high-syzygies)
between two such inductions has on a comparison
u≤v with m common positions the obstruction complex

    I^{⊗m} ⊗ₖ RHom_R(M,M)^{⊗(|I_v|−m)}.

This formula uses only eM=k. Indeed it is computed
using maps with finite support between resolutions.
The tensor resolution at u retains a projective
resolution in each matched position, has a fixed M
in each new one, and evaluation at e of a resolution
on lost positions, contractible to the line. The
formula follows by separation of the factors using
direct sums on diagonals. The quotient by these
finite-component maps computes singular maps.
In our case m≥1. Thus (2) kills the obstruction on
all finite lists and gives full faithfulness also
in the singularity category.

For a fixed nonzero V with [V,V]^{>0}=0 one may
instead assume just

    top I ≤ −1−(r−1)g−(t−s).                                            (7)

Indeed the top in the displayed obstruction is at
most −1−(t−s), so after shifts and passage to cones
it is strictly negative. The map to singular
self-maps is then an isomorphism in all degrees ≥0.

The regular bound for each induction is at most rg.
By adjunction it suffices to test from M^{⊠I_v}
into tensor products of projectives and M, giving
this bound by the usual tensor formula. Thus
[ΦV,Γ] vanishes above rg+t. Use a bounded-above
projective representative P of ΦV and take

    n≥max(0,rg+t),         K=coker(P^{−n−1}→P^{−n}).

The complex is exact below −n. Dimension shifting
gives Ext^{>0}(K,Γ)=0. In the singularity category
K represents ΦV[−n]. Hence it has infinite pd, by
the identity in degree zero. The positive singular
self-maps of K are its ordinary positive self-Ext,
since maps of finite support from the resolution
of K have no positive cohomology by regular vanishing.
This follows also by filtering finite truncations
of the target resolution by projective terms and
taking their union. Thus K violates ARC.

For all fields and fixed V one can meet (7) with
the [two Kronecker blocks](2026-12-25-174132-multiplication-of-binary-forms-gives-the-ordinary-algebra-over-every-field.md) and
the [module at the bottom](2026-12-25-161333-one-map-of-complexes-and-a-module-in-the-lowest-degree.md#1-a-rule-for-an-arbitrary-complex-of-bimodules).
Their regular bound and E are independent of the
length d of the complex there, and top I≤h−d.
Choose d sufficiently long after fixing the scalar
diagram and V. This assertion does not give full
faithfulness in unboundedly negative degrees over
every field. The one twisted Kronecker differential
gives that stronger assertion with an infinite-order
unit.

## 6. The application to ARC is a calculation on three spaces

Take J to be the fork 0→2←1. Use polygonal circles
C₀,C₁ at 0,1 and a nonempty finite poset Z at 2,
with order maps

    C₀ ← Z → C₁,              denoted f₀,f₁.

Use the face posets of the circles. The opposite
directions in the two displays come from pulling back
a representation along a map of spaces. In the scalar
diagram category kC-mod let X be constant k at 0 only,
and Y constant on 1 and 2 with the identity arrow.
Both belong to 𝓛. The following formula involves
ordinary cohomology of the spaces with k coefficients,

    [X,X]=H(C₀,k),          [Y,Y]=H(C₁,k),          [Y,X]=0,
    [X,Y]^i=H^{i−1}(Z,k).

Indeed Y is induced from 1. To resolve X use
the exact sequence

    0 → J₂ k → J₀ k → X → 0.

These inductions and the triangle give all the
formulas. By naturality the end actions on the
last group are cup product with the two pullbacks
from the circles, up to the sign of the connecting
map. Equivalently identify cochains by the chain
resolution of the constant. Splitting a chain at
a vertex gives the usual diagonal, hence the cup
product for composition. Precomposition at 0
uses restriction of J₀ along f₀ and postcomposition
at 1 restricts Y along f₁.

Choose d≥1 and a nonzero z∈H^d(Z,k). Let x_i be
a generator of H¹(C_i,k). Form the triangle

    Y → V → X[−d] → Y[1]

with last map corresponding to z. Then V has no
positive self-maps **if and only if**

    H^d(Z,k)=k z,          H^{>d+1}(Z,k)=0,
    z f₀*(x₀), z f₁*(x₁) form a basis of H^{d+1}(Z,k).                  (8)

Indeed the self-map calculation for the cone uses
the difference of the two end actions

    H^j(C₀,k) ⊕ H^j(C₁,k) → H^{d+j}(Z,k).

In degree i it gives a short exact sequence with
the cokernel at i−1 on the left and the kernel at i
on the right. For example use projective representatives
of the two pieces. The reverse part of the matrix
of maps of the cone is an acyclic quotient because
[Y,X]=0. In the remaining triangular complex the
off-diagonal part is a subcomplex and the connecting
map is composition on the two sides by z with the
usual signs. This proves the assertion. The degree-zero
comparison hits just the line through z. The only
other nonzero domain occurs at j=1, giving (8).

The scalar complex is nonzero by restriction to 1.
Under (1) for Z and (8), §§1–5 therefore give ARC.
One can use the class Φz to form an ordinary nonsplit
extension of Ω^d ΦX by ΦY and take its n-th syzygy,
where t=l, s=−d in §5. This gives the same prescription
up to projectives. In detail Ext¹(Ω^d ΦX,ΦY) is the
indicated line by ordinary dimension shifting. The
triangle of the extension agrees with the image of
the displayed triangle in the singularity category
by the syzygy connecting maps. Its regular bound is
at most rg+l, by the bound for the two modules and
the source shift. Thus its n-th syzygy has zero
positive regular Ext, and the same calculation of
positive self-Ext applies. All nonzero classes in the
line yield isomorphic extensions up to changing the
identification of one end. The class can thus be specified already in ordinary
cohomology of Z.

With I=0 one can still see the geometry in the answer.
The negative singular self-maps of the resulting
module in degree j are H^{d+j−1}(Z,k), and in degree
zero there is the scalar identity and H^{d−1}(Z,k).
All the extra terms multiply to zero since the
off-diagonal maps factor through the quotient onto
X[−d] and the inclusion of Y.

### Choosing the spaces

Let W be any finite connected graph with two independent
cycles. Collapsing a spanning tree and projecting onto
the two individual circles supplies f₀,f₁ on W. For
a direct poset example take the wedge of two polygons
at a vertex and collapse the other polygon for each
projection. Work on face posets. Take the product

    Z = B × W,

where B is any connected finite poset of Euler
characteristic zero with cohomology supported at
degrees ≤d, H^d(B,k)=k and H^{d−1}(B,k)=0 for d≥2.
Use the two maps through W. By the tensor product
calculation the top two cohomology groups of Z
are k and k² in degrees d,d+1 and the actions give
exactly the coordinate basis. Condition (1) holds.
No other Betti numbers are prescribed.

For instance B may model any connected closed oriented
smooth odd-dimensional manifold of dimension d≥3
with H¹(B,k)=0, by [Poincaré duality](https://pi.math.cornell.edu/~hatcher/AT/ATch3.pdf#page=57)
(Hatcher, Theorem 3.30). Even dimensions
of the top class also occur, for instance B the
wedge of a four-sphere and two circles. Its Euler
characteristic is 1−2+1=0. It gives d=4 with the same
test (8). The space B need not itself arise by joining
two spaces. Nor is the product required in (8).

For a recipe requiring just finite posets, use the
three pieces C→C×E←E in [the elementary examples](2026-12-25-212134-covering-a-finite-space-when-its-euler-characteristic-vanishes.md#examples-that-avoid-any-existence-theorems)
for B. Keep those labels on B×W, independently
of W. The other two spaces C₀,C₁ use their polygon
labels. All the covers are now given, the diagram is
a fork, and §2 simply subdivides each of its two arrows
into three. This explains the alternating path on
seven vertices in the [construction with hereditary
quivers](2026-12-25-181147-three-quiver-diagrams-and-one-nonsplit-extension.md).
Here the subdivision works for all diagrams in the
theorem. In particular the relations between different
paths in a poset are respected.
