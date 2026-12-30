# Stable objects at every charge and the full connected component

Date: 2026-12-16T12:18:04+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

Let 𝓥 be the category obtained by
[inverting the shifted Serre functor](2026-12-16-111239-inverting-the-embedding-gives-a-noncommutative-projective-scheme.md)
in the five-level example. Its bounded heart 𝓗 is the increasing union
of copies of A-mod, related by the exact fully faithful F. The same
argument below works in Dᵇ(𝓗) for the assertions about stable objects
and the stability component. Work over any field k with q≥13 line
vertices, a the common multiplicity on the line and a sufficiently large
matrix parameter as in the [stability theorem](2026-12-16-111239-a-pseudo-anosov-serre-functor-and-harder-narasimhan-filtrations.md).

Write p for the source and also its coordinate, b for the sum of all
coordinates away from it, and π for the projection to (p,b). On
K₀=ℤⁿ, n=q+4, the twist Φ acts by T₀ with

    σ=3+qa,                  π T₀=gπ,            g=[ 1    1  ],
    λ+1/λ=σ+2,  λ>1,                                [ σ  1+σ ].

T₀ is the identity on ker π. Put

    Z(p,b) = b+(1−λ)p + i(b+(1−1/λ)p),            ρ = Im Z.

We write s for the stability condition with this charge and heart 𝓗,
using π implicitly. The use of the rank-two lattice as opposed to full
K₀ below is essential.

**Theorem.**

* For **every** (p,b)∈ℤ² with ρ>0 there are absolutely stable objects
  of that charge. This includes all positive multiples. Keeping even
  the charge itself fixed, their first self-extension dimensions are
  unbounded. Each nonzero slice contains fully faithful exact images of
  the finite-dimensional representations of free algebras on arbitrarily
  many generators, taking simples to stable objects.
* Every stability condition at finite Bridgeland distance from s has
  central charge factoring through π. There is no support property on
  the full K₀ lattice at s, or anywhere in its component.
* In the space of all locally finite stability conditions in
  Bridgeland's original sense, the **whole connected component** of s
  is one free orbit of the universal cover of GL₂⁺(ℝ). Thus the result
  agrees with using the support property on the rank-two quotient.
  The quotient by complex rescaling and phase change is the upper
  half-plane with half the standard hyperbolic distance.
* For the original Euler form, the numerical action of all exact
  k-linear autoequivalences of 𝓥 is exactly the group ±⟨g⟩. Already
  those preserving this component realize the whole group. After
  removing complex rescaling and dividing by this action the resulting
  hyperbolic cylinder has primitive closed geodesic of length log λ.

Thus this component has the same metric geometry as in the example
of a complex elliptic curve, with very different categories at a single
phase. We do not assert uniqueness of the component.

## 1. Seven maps of vector spaces

Take two positive integers m,w with 1/2<w/m<4. There exist seven
linear maps kᵐ→kʷ with joint image spanning the target and such that
for every proper nonzero U⊂kᵐ,

    dim Σ_i f_i(U) > (w/m) dim U.                                    (1)

The maps can be taken over the prime field and work after any field
extension.

Partition [0,1] into m equal source intervals and also into w equal
target intervals. Join intervals with overlap of positive length. For
a set J of source intervals, its neighbors cover the same length or
more, so their number is at least w|J|/m. Equality requires that the
two unions agree up to endpoints. Changes of membership must therefore
occur at common cuts. Thus equality is possible only for unions of
entire consecutive blocks between common cuts.

The edges read from left to right in the common refinement have
nondecreasing source and target indices. An index occupies a consecutive
run of at most five edges: an interval meeting cells of the other
partition meets at most the ceiling of its relative length plus one.
Color the edges cyclically by five colors. Each color gives an
order-preserving partial injection. Add two more such injections if
there is more than one block. The first sends the last source of every
block except the last to the first target of the next block, and the
other does this from the last block back to the first. This breaks
equality for every partial nonempty union of whole blocks by adding
an outside neighbor.

Use the partial permutation matrices, filling with zeros up to seven.
For U take a row echelon basis with set J of leading indices. When a
matrix is defined at one of these indices the corresponding output
has leading index its image, by order preservation. Distinct neighbors
thus give independent outputs, proving (1). In particular this is a
stable Kronecker representation for the slope measured by target
dimension divided by source dimension, with smaller slope destabilizing.
Its endomorphisms are k: the same strict inequality works over an
algebraic closure, where stability gives only scalars.

## 2. The thin interval of slopes

For any vector (p,b) with ρ>0, write

    (m,l) = g^j(p,b).

For j large we have m→∞ and

    σ + 1/2 < l/m < σ+1                                             (2)

since the ratio tends to λ−1=σ+1−1/λ by the two eigendirections.
It suffices to construct stable objects with source kᵐ and total
remaining dimension l at stage zero, then apply Φ^{−j}. We will
simultaneously control the difference of the full K₀ classes of pairs
of these objects.

Use the ordinary order p,o, the line 0,…,q−1, then q_out,t. For each
vertex v other than p,o construct **two** auxiliary A-modules B⁺,B⁻
with source k. All their entries away from p are spanned by images of
individual arrows from p, using just labels p,t. Their dimension
vectors differ by the unit vector at v. Their respective total
dimensions away from p are integers c⁺,c⁻ with

    σ−3 ≤ c⁻ = c⁺−1 < c⁺ ≤ σ.

Here is the construction. A truncation through v means retain that
vertex and everything before it and discard the rest by a quotient.
To remove one coordinate at the last retained vertex take a further
quotient by a line there. These operations are allowed by directedness.

* For v=t take F(S_p), and then remove one coordinate at t.
* For v=q_out take F(S_p) truncated through q_out, then remove one
  coordinate there.
* For a line vertex i take F(S_p) truncated through i, then remove
  one coordinate at i. If i≤q−2 add to **both** the truncation of
  F(S_t) through the line vertex q−i−2, using the same source k
  diagonally in the sum of the two sources. This is a submodule since
  p is a source.

Indeed the label p has precisely the common multiplicities, and t does
too before the last vertex. The two totals before removal in the line
case are 2+qa if there is a second label, 1+qa otherwise. Incoming
units, one for each label and coordinate in the
[five levels](2026-12-12-gorenstein-symmetry-simplified-proof.md#five-levels),
give the asserted span separately on each label.

Choose either B, with total c away from p, and let w=l−cm. Then
1/2<w/m<4 by (2). Add to B⊗ₖkᵐ a representation supported on p,o,
with spaces kᵐ,kʷ and the seven maps of §1 on seven of the arrows
p→o on labels other than p,t. As before identify the two sources
diagonally. We may put arbitrary further maps on other unused labels.
These are actual A-modules. There are no relations supported on p,o,
and the diagonal choice is made by a submodule of a direct sum.

For every source subspace U the submodule generated by it is spanned
by U and the single-arrow images from it. It has the B contributions
tensored with U and at o additionally the span of the images of U by
the chosen linear maps. This follows because different sets of labels
supply those spaces separately. For proper nonzero U, its total away
from the source is strictly greater than l dim(U)/m by (1). A submodule
with the whole source is the whole module, and a nonzero one with zero
source has strictly smaller phase. As phase increases with source
dimension divided by total dimension, the resulting module is stable
at this stage. The [single-arrow criterion](2026-12-16-111239-a-pseudo-anosov-serre-functor-and-harder-narasimhan-filtrations.md#4-stable-objects-from-the-finite-stages)
shows that it remains stable in 𝓗 and that equal-phase subobjects of a
semistable object satisfying the criterion descend to stage zero.
All arguments persist under scalar extension.

For the two choices B⁺,B⁻, the adjustment w compensates exactly at o.
Their full class difference, also after applying Φ^{−j}, is

    m(e_v−e_o).                                                      (3)

Indeed T₀ acts trivially on this vector. The coefficients m are
unbounded while both twisted objects have the original fixed charge.

## 3. What happens at one fixed phase

Keep the data m,w and the seven maps. There is still at least one
unused arrow p→o on an unused label. For a vector space V with mw
specified endomorphisms, tensor all fixed data of the construction
by V. On the unused arrow take the matrix of these w by m arbitrary
endomorphisms, with output in the additional space kʷ⊗V at o.
This is an exact functor from the finite-dimensional representations
of the free algebra on mw generators.

To see full faithfulness, a module map must preserve the two parts
at o since each is spanned using separate arrows. It is determined
on the remaining vertices by its source map, since the source generates.
On the seven arrows the map is between sums of the fixed stable
Kronecker representation, so it is identity on that representation
tensored with a linear map of multiplicity spaces. The last arrow
requires precisely simultaneous intertwining of the mw operators.
Conversely these maps always work.

The outputs are semistable. For any source subspace, the fixed seven
maps give at least the required expansion since a direct sum of
semistable Kronecker representations of a single slope is semistable.
Equality implies that this subspace is kᵐ⊗V′ and the span under the
seven arrows is kʷ⊗V′ for the same V′⊂V. Indeed an equal-slope
subrepresentation of a sum of copies of one stable object is a sum
of copies in the abelian category of semistables of that slope.
Here this also follows by induction projecting to one copy: a nonzero
projection is onto the stable copy by the slope inequalities, and
after splitting off the kernel inside the other copies the remaining
subobject is the graph of a map from the stable copy. All these maps
are scalar matrices on the multiplicities. Adding the extra arrow
keeps equality exactly when V′ is invariant under all the operators.
The earlier single-arrow criterion again gives semistability and
descent of equal-phase subobjects. Thus simples go to stable objects.

Apply Φ^{−j}. The one-dimensional representations give absolutely
stable objects of the original prescribed charge. Their first
self-extension dimensions are at least mw: already the trivial
one-dimensional representation of a free algebra on mw generators
has this many independent extensions by itself, by varying the upper
right entries of two-dimensional triangular representations. A fully
faithful exact functor injects first extensions since it reflects
splittings. The first extensions in a heart agree with maps in degree
one. Taking j large proves unboundedness. One can use any smaller
number of free generators by requiring the others to act by zero.
Since every nonzero semistable has a lattice charge, shifts give the
assertion on every nonempty slice.

## 4. The component, including its restriction on deformations

Let s′ be at finite Bridgeland distance from s, with charge Z′. On each
s-stable X,

    |Z′(X)| ≤ mass_{s′}(X) ≤ exp(dist(s,s′)) |Z(X)|.

Apply this to the pairs in (3). Their differences force
Z′(e_v−e_o)=0 for every v distinct from o,p. These differences span
ker π. Thus every central charge in the component factors through π.
Already at s no support inequality using a norm on full K₀ can hold:
the fixed-charge pairs have unbounded class difference. At s we have
the support property relative to π since Z is a real-linear isomorphism
on that lattice tensored with ℝ.

The orbit under the universal cover of GL₂⁺(ℝ) is open. Indeed the
charge map is locally injective, and postcomposing the charge with
nearby orientation-preserving real-linear maps, with the induced
phase change, gives all nearby charges factoring through π. For
local injectivity see [Bridgeland](https://arxiv.org/abs/math/0212237v3),
local `arxiv-source.tex` lines 1414–1425, and for the metric and
group action lines 1772–1783 and the following discussion. One may
also argue directly. A nearby stability condition has central charge
close on a fixed basis by the stability topology. The preceding
factorization realizes it by a small rescaling and reparameterization
of the given slicing. Two slicings of the same charge within distance
less than one agree. This applies at each point of the orbit.

The phases of stable objects are dense since we have all the nonzero
lattice directions. By [Woolf, Proposition 4.1](https://arxiv.org/abs/1108.2668v1)
(local `arxiv-source.tex` lines 351–401), the orbit is free and complete
for the restricted metric, hence closed, and modulo the complex action
its metric is half the usual hyperbolic distance. In particular it is
the whole connected component. To recall the metric calculation, on
this orbit the semistables and the Harder–Narasimhan factors do not
change. The extremal log mass and phase differences can therefore be
tested on semistables, hence on all directions by density. For a
relative real-linear change with singular values s₁≥s₂, the minimum
log mass bound modulo scaling is (log s₁−log s₂)/2. After the polar
rotation and balanced scaling, the phase change satisfies this same
bound by the diagonal calculation of the
[stability line](2026-12-16-111239-a-pseudo-anosov-serre-functor-and-harder-narasimhan-filtrations.md#3-the-hyperbolic-action).
This gives precisely the indicated metric. The same unbounded pairs
remain stable after reparameterization with bounded charges, so the
support obstruction on full K₀ holds on the entire orbit.

For comparison see [Bridgeland on the elliptic curve](https://arxiv.org/abs/math/0212237v3),
local lines 1910–1944. The assertion here concerns a connected component.
The bounded heart has no simple objects and it is the **stable** objects
in its different phases that were constructed above.

## 5. The numerical automorphism group

For the original Euler parameters of 𝓥 the numerical lattice is πK₀.
Indeed the Euler matrix there is a nonzero integer multiple of

    J + ε(Jg)ᵗ = J(I−εg⁻¹),        J=[ 0  −1 ],       ε=(−1)^d,
                                    [ 1   0 ]

by the [initial Euler calculation](2026-12-16-103736-prescribing-the-euler-form-and-the-ordinary-cartan-group.md#3-original-parameters)
and the [zero-action pairing](2026-12-16-104618-a-tensor-algebra-for-a-fully-faithful-functor-and-the-conormal-of-a-flag.md).
The matrix is nonsingular and its difference from its transpose is
(2−ε tr g)J, also nonsingular. Thus numerical autoequivalences have
determinant one. They commute with g since Φ is the Serre functor
shifted by −d. In this paragraph autoequivalences mean k-linear
exact autoequivalences.

Every integral matrix commuting with g is aI+bg for integers a,b:
the rational centralizer has this form by the distinct eigenvalues,
and g has upper right entry one. The eigenvalues are u=a+bλ and
u′=a+b/λ, with uu′=1. Changing sign and multiplying by a power of g
put 1≤u<λ. Then

    0≤b(λ−1/λ)=u−1/u<λ−1/λ,

so b=0 and the resulting matrix is the identity. The shift and Φ
realize −I and g and preserve the component. A numerically trivial
action preserving the component can only change a lift of the phase
by an even integer, since the orbit is free and the linear charge
has full real rank. This disappears after the complex action, as
does −I. The effective action on the half-plane is therefore cyclic.
The hyperbolic element g has translation length log λ for the half
metric, with the axis supplied by the stability line. Quotienting by
its powers gives the claimed cylinder.
