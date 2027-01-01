# Full corner dimension of large grids and type A higher Auslander algebras

Date: 2027-01-01T02:39:51+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

Let d≥3 and put

    m(d) = 8d(d−1)(2^(d−2)−1)+4.

Over **every field**, a product of d chains each with at least m(d)
points has corner global dimension d. Consequently Iyama's type A
higher Auslander algebra A_{n,d}, in the convention of d-element
subsets of {1,…,n}, has

    c.gldim A_{n,d} = gl.dim A_{n,d} = d      for n≥d m(d).

This gives the eventual exact answer in each dimension in CGD-009
for grids and CGD-012(b) for higher Auslander algebras. No optimal
threshold is asserted. The key is to use a torus inside an
order-convex part of a grid and then transfer its cup product to
a family of **second syzygies**.

## A cup product criterion for posets

Write kP for the incidence algebra of a finite poset P, using covariant
diagrams. Let Q⊂P be order-convex. Suppose there are r≥1 integral
cohomology classes of degree one on the order complex |Q| whose
product is nonzero over k. Then c.gldim kP≥r. More generally for
s=1 or 2 one has

    c.gldim kP ≥ r+s

provided Extⁱ_{kP}(Sₓ,kP)=0 for every x∈Q and 0≤i<r+s, with Sₓ
the vertex simple. The field coefficients of the cup product are
obtained by the natural map from the integers.

### The family on Q

Represent the degree-one classes by integral simplicial cocycles
bᵢ(x,y), additive along x<y<z. Put D=k[t₁^{±1},…,tᵣ^{±1}]. On Q
place one free copy of D at each vertex and use the monomial

    ∏ᵢ tᵢ^{bᵢ(x,y)}

as transition on x<y. Extend by zero to P, possible by convexity,
and denote the resulting family by L. At any tuple a with all
coordinates nonzero consider the r self-extensions of the residue
field given by varying one tᵢ at a time by ε on k[ε]/(ε²).

Tensoring with L takes the Yoneda product of these extensions to a
nonzero element of Extʳ_{kP}(Lₐ,Lₐ). To see this, restrict to Q and
tensor pointwise with the inverse line diagram to the fiber. This
is an exact autoequivalence. It identifies the fiber with the constant
diagram and the transitions in the ith extension with multiplication
by 1+ε bᵢ(x,y)/aᵢ. These give precisely the cocycles bᵢ/aᵢ.

Here the self-Ext algebra of the constant diagram is simplicial
cohomology with its cup product. Indeed its normalized projective
resolution has one summand P_{xₚ} per chain x₀<⋯<xₚ and alternating
face maps. Evaluated at y this is the augmented simplicial chain
complex on the lower set of y, contractible because it has a maximum.
Applying Hom to the constant diagram gives simplicial cochains. In
degree one a choice of vertexwise splittings of an extension gives
the cocycle recording the differences along each arrow. To compute
products, the front and back faces of a chain give the usual
Alexander–Whitney diagonal on this resolution, with tensor product
taken pointwise. It is a chain map by cancellation of consecutive
faces and lifts the identity of the constant diagram. Evaluating a
cocycle on the front face gives a lift to the shifted resolution via
this diagonal, so composing with a second cocycle gives the cup
product, up to the degree sign convention. Nonvanishing follows also
after any extension of k.

### Passing to syzygies without losing the product

Take the first s steps of a functorial projective resolution of L
over the diagrams, with coefficients in D. For example the surjection
onto a diagram M from ⊕ₓ M(x)⊗ₖPₓ is split on each vertex over D,
and its kernel at y is isomorphic over D to ⊕_{x<y} M(x). Iterate
this construction. The successive families Lⱼ, starting with L₀=L,
are D-free and give projective syzygies on every fiber. Taking a
parameter extension to any of these families is exact.

Fix a nonzero tuple as above. Write Xⱼ=(Lⱼ)ₐ and let

    δⱼ ∈ Ext¹(Xⱼ,Xⱼ₊₁)

be the class of the corresponding projective presentation step.
Let ξⱼ be the product of the r parameter extensions on Xⱼ. Then

    ξⱼ₊₁ δⱼ = ± δⱼ ξⱼ.

Indeed for a single parameter extension, tensor the short exact
sequence of families with that extension. The resulting three-by-three
diagram with exact rows and columns identifies the two boundary
products up to sign. Equivalently the maps of complexes representing
the boundary of the short exact sequence commute with the derived
tensor of the parameter boundary up to its shift sign. Iterating
gives the displayed formula.

By the assumed vanishing and a composition series for X₀, the map

    Extʳ(X₀,X₀) → Extʳ⁺ˢ(X₀,Xₛ),    ξ ↦ δₛ₋₁⋯δ₀ ξ

is injective. At step j the preceding obstruction group is
Extʳ⁺ʲ(X₀,P) for a projective P, zero since j<s. Hence ξₛ is nonzero.
For s=0 we already proved this directly.

Now use the [parameter-family bound for projective presentations](2026-12-05-010919-lifting-parameter-families-in-projective-presentations.md).
For s=1 take the first syzygy as the image of a map between free
families of projectives, and for s=2 take the kernel of that map.
These matrices lift coefficient by coefficient over any host. On
a nonempty open set, generic freeness of image, kernel and cokernel
ensures that taking the corresponding image or kernel upstairs still
works after specialization and on the parameter extensions. Thus the
nonzero r-extension lifts to modules of projective dimension at most
the host global dimension minus s whenever the host dimension is
at least s. A smaller dimension makes the lifted syzygy projective
and is likewise impossible. For s=0 one uses induction and generic
freeness in the same way. The Laurent parameter ring makes no change
since it is a localization. Over a finite field take a point in the
open set over a finite separable extension, as in the
[incidence-algebra lifting argument](2026-12-05-001113-incidence-algebras-and-subspace-flags.md#every-level-occurs-on-a-finite-poset).
This proves the criterion.

## A convex part of a grid carrying the torus cup product

Take r=d−2. We construct a finite order-convex part Q of a d-grid
such that an r-torus T is a retract of |Q|. All topology in this
construction is over the real numbers, independently of k.

First embed T in ℝ^{r+1} with coordinates bounded in absolute value by
2ʳ−1 and with a retraction onto T on the open Euclidean neighborhood
of radius one. For r=1 take the unit circle. Given the j-torus, add
2ʲ to its first coordinate and replace this positive coordinate by
a pair of coordinates of that radius and arbitrary angle. This gives
the product with a circle and the required new bound. The radius
map is 1-Lipschitz, so any point at distance less than one has positive
radius and maps, after subtracting 2ʲ, within distance one of the
previous torus. Apply the old retraction and restore the angle to
obtain the new retraction.

Embed this torus into ℝᵈ by appending the negative sum of its
coordinates. Denote the image by T′. Set η=1/(4d). In the lattice
ηℤᵈ take the vertices V of all closed mesh cubes of side η meeting
T′. Take Q to be the order-convex hull of V in the coordinate order,

    Q = {z : v≤z≤w for some v,w∈V}.

In each mesh cube use the usual triangulation by chains of cube
vertices, obtained by ordering the fractional parts of the coordinates.
The triangulations agree on faces. Thus T′ maps continuously into |Q|
using the simplices in the cubes it meets, with affine evaluation back
to ℝᵈ recovering T′ pointwise.

Evaluate the whole of |Q| affinely in ℝᵈ and project to the first
d−1 coordinates. The image lies in the open unit neighborhood of T.
Indeed the vertices of every chain in Q lie between some v,w∈V with
v≤w, by using the bottom and top of the chain. Both coordinate sums
have absolute value at most dη since T′ lies in the zero-sum hyperplane.
Therefore every evaluated point in the simplex is within Euclidean
distance at most ∑ᵢ(wᵢ−vᵢ)≤2dη of v, which itself is within √d η
of T′. The sum of these bounds is less than one. Following projection
by the retraction constructed above gives a map |Q|→T whose composite
with T≅T′→|Q| is the identity.

The r integral circle classes have product a generator in the top
cohomology of T by the product formula for circles. Pulling back
along the retraction gives the required nonzero product on |Q|
in every characteristic.

Scale by 4d and translate the lattice. All coordinates before the
translation are integers of absolute value at most

    b=4d(d−1)(2ʳ−1)+1.

Thus Q fits order-convexly in {1,…,2b+1}ᵈ. Keep one further point
in each chain, making the size 2b+2=m(d).

## Global dimension and the application to higher Auslander algebras

Let P be the product of d chains each of size at least m(d). Each
simple of kP is a tensor of chain simples and has projective dimension
at most d by tensoring resolutions. At each vertex x of the indicated
copy of Q no coordinate is maximal. In each chain that coordinate
simple has zero Hom into every projective, since all structure maps
of the projectives are injective. Künneth gives Extⁱ(Sₓ,kP)=0 for
i<d. The criterion with r=d−2 and s=2 therefore gives

    d ≤ c.gldim kP ≤ gl.dim kP ≤ d.

For the application use the
[description by weakly increasing tuples](../../self-orthogonal-pathologies/notes/2026-12-04-000321-boolean-lattices-and-type-a-higher-auslander-algebras.md#serre-periodicity-and-the-higher-auslander-algebra).
The algebra A_{n,d} is the quotient of that incidence algebra by the
idempotents at tuples with repeated coordinates, up to opposite. Its
global dimension is at most d. See
[Dyckerhoff–Jasso–Lekili, arXiv:1911.11719v2](https://arxiv.org/abs/1911.11719v2),
master.tex lines 261–305, 354–365 and 449–452.

For n≥d m(d), constrain coordinate i to lie in the ith successive
block of m(d) letters. The resulting product of chains is an interval,
all of whose tuples are strictly increasing. No morphism between two
of its vertices factors through a deleted idempotent. Thus the
corresponding idempotent corner is the entire grid algebra. Corner
global dimension cannot increase on taking a further corner, so the
higher Auslander algebra has value d as well.
