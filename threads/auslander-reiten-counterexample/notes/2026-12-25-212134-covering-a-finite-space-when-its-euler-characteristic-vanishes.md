# Covering a finite space when its Euler characteristic vanishes

Date: 2026-12-25T21:21:34+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

The question comes from changing coefficients in a
representation of a poset. At a point carrying several
labels we put one copy of a module for each label.
On a comparison keep the copies common to the two
points. We want two things.

* Every comparison should keep at least one copy,
  including comparisons obtained by composing arrows.
* All extra terms in the Ext calculation should vanish
  on local systems. One term occurs for each nonempty
  set of labels present at the same time.

We give an exact criterion, allowing replacement of
the poset by one with the same homotopy type. It is
**Euler characteristic zero on every component**.
In fact we can return to the given poset by an
order-preserving retraction. This extra assertion
makes it possible to use the construction on diagrams
without having to make compatible choices of covers.

## 1. The finite condition

A poset is finite and regarded as a category with
one arrow x→y when x≤y. A representation over a field
k is covariant. Write |P| for its order complex,
with simplices the nonempty chains. Write H(P,F)
for all Ext from the constant representation k to F.
These are cohomology groups of the cochains with
one value in F(x_j) on each chain x₀<⋯<x_j, with
the alternating deletion maps and the last value
transported forward. This follows by resolving k
with one projective at x_j per such chain. Evaluation
at x contracts the augmented chains by appending x.
A local system is a representation with invertible
structure maps. It is equivalently a local system
on |P|, by transport along edges and their inverses,
with the triangle relations.

For a convex subset D of P let k_D be the constant
line on D extended by zero. Convex means that x≤y≤z
with x,z in D implies y in D. Take a family of
convex subsets D_s indexed by a finite label set.
We require

    (i)  for all x≤y, some D_s contains both,
    (ii) H(P,F ⊗ k_D)=0 for every local system F
         and D=⋂_{s∈T}D_s with T nonempty.                              (1)

Tensors here are pointwise. We allow empty
intersections as subsets when T is nonempty.
The word cover below includes both conditions.
The constructions give (ii) simultaneously over
all fields, using the same finite sets.

**Theorem.** For a finite poset P the following
are equivalent.

1. Every component of |P| has Euler characteristic zero.
2. There is a finite poset Q with a cover (1) and an
   order map r:Q→P inducing a homotopy equivalence.
3. The same holds with r admitting an order-preserving
   section s:P→Q, so rs=1 strictly.

In 2 the test with just constant coefficients over
one field suffices to imply 1.

Indeed for necessity apply inclusion-exclusion to
the vertices with weights

    w(x)=Σ_{chains ending at x} (−1)^{length},

where length counts strict inequalities. The sum
over each D is the Euler characteristic of H(P,k_D)
on a covered poset. Do this separately on each
component. The sum over all its vertices must be
zero. This proves necessity even just requiring
coverage of vertices.

### Examples that avoid any existence theorems

On the face poset of a polygonal circle with at least
five edges, take as D_s the half-open arcs consisting
of two successive edges, including the initial and
excluding the final vertex. Use one starting at each
vertex. Each incidence is covered. Every nonempty
intersection is a disjoint union of half-open arcs.
In (ii) the cochains for each arc are the relative
cochains of an interval modulo one endpoint. This
also follows by eliminating the successive vertex
values in the two-term calculation on the polygon.

Taking a product with any finite poset and using the
inverse images of these arcs again works. For the
cohomology, first take the cochains along the circle
at every point of the other factor. Tensoring the two
projective resolutions of the constants justifies this
order of calculation, with arbitrary coefficients.

One can also take two polygonal circles C,E and form
the poset with pieces

    C   →   C×E   ←   E,

where a point on an end is below a pair exactly when
it is below its corresponding coordinate. Use the
labels of that circle at each end, both sets by
projection in the middle. Every comparison keeps a
label. In the middle any nonempty selection of labels
restricts to at least one half-open arc condition.
Its cohomology there vanishes by the preceding
calculation, also with any local system. On each
end the restriction is zero or has the arc condition
again. The same vanishing therefore holds on the
whole poset. Indeed the two representations induced
from the ends cover the constant, with kernel the
constant supported on the middle. Mapping that
sequence into the coefficients uses the three
cohomology lists just calculated.

For the constant line the same sequence compares
H(C,k)⊕H(E,k) with H(C×E,k) by the difference of
the two pullbacks. The kernel is one common constant,
the cokernel the product of the two degree-one
classes. Thus this poset has the cohomology of S³.
These examples suffice for the elementary application
to Auslander–Reiten. The rest of this note proves
the general existence assertion.

## 2. From half-open sets to finite diagrams

Let K be a finite simplicial complex, with P_K the
poset of nonempty faces. A subset D of its realization
that is the difference of two closed subcomplexes
determines a convex set of faces by taking the open
simplices in D. For any local system F, the cochains
of §1 with coefficients F⊗k_D are relative cochains
of the two subcomplexes, after barycentric subdivision.
Indeed a chain belongs to the difference exactly when
its maximal face belongs to D. Equivalently one can
compute cohomology with compact supports on D.

We will use only the following case. Suppose D is
contained with its closure in a contractible chart
and is homeomorphic to

    U × [0,1)

for U locally compact Hausdorff. All the relative
cohomology vanishes. To see it, pass to the closure
of D, removing its closed complement of D. The
relative complex is unchanged by the chain description.
Coefficients there are constant since the chart
trivializes F. Collapsing the complement gives the
one-point compactification of D, using a disjoint
basepoint in the compact case. This pointed space
contracts by moving the interval coordinate t to
(1−s)t+s for 0≤s≤1 and collapsing at s=1. Continuity
at infinity follows since the inverse image of a
compact subset of D during this deformation has
U coordinate in a compact set and t bounded away
from 1. The relative cohomology is the reduced
cohomology of this quotient by the subcomplex
calculation. The assertion includes the empty D.

### A nowhere-zero direction supplies the sets

Let N be a compact smooth semialgebraic submanifold
of Euclidean space, possibly with boundary. Suppose
it has a continuous unit tangent field u, tangent
also to the boundary. No definability of u is needed.
Write ξ_ν for the ambient coordinate functionals.
For a centre x in N take the following half-open set
of points y in N, using all ν and both signs,

    −δ ≤ ⟨u(x), y−x⟩ ± ξ_ν(y−x)/2 < δ.                                 (2)

The diameter tends uniformly to zero with δ since
each coordinate difference from x is at most 2δ.
The strict interiors cover N as x varies. We show
that for all sufficiently small δ, **all** nonempty
finite intersections have the form in §2.

Around a point p choose smooth coordinates (z,t)
whose last coordinate direction in the ambient space
at p is u(p). At the boundary use a half-space in
the z variables. After shrinking, the t derivative
of every expression in (2) is strictly positive,
bounded below by 1/4, throughout the chart for all
centres sufficiently close to p. Indeed at the
centre p the derivatives at p are at least 1/2.
Use product charts with a closed t interval and
a smaller open core. Finitely many cores suffice.
There is a uniform small δ for which a point of
intersection in a core puts all centres in the
chosen neighbourhood and the closure of the
intersection inside the larger chart. This follows
from the diameter estimate and compactness, using
cores with closures in the respective neighbourhoods.

For fixed z every inequality now cuts out a lower
closed and an upper open bound in t. Solve for their
two endpoints, clipping to the chart interval if
needed. The endpoints are continuous by strict
monotonicity and the derivative bound. Take the
maximum a(z) of lower bounds and the minimum b(z)
of upper bounds. Wherever the intersection is
nonempty it is away from the ends of the chart
interval. Thus the intersection is precisely

    a(z) ≤ t < b(z),         z∈U={z : a(z)<b(z)}.

Rescale these intervals to [0,1). The set U is
relatively open in the transverse chart, hence
locally compact. This proves the required assertion.
This argument uses no compatibility of the coordinate
systems of different charts.

Fix finitely many centres whose strict interiors
cover N. The sets (2) are semialgebraic because the
numbers u(x) at these centres are fixed real scalars.
Use a finite triangulation compatible with the
closed and open conditions, by Masahiro Shiota,
[Whitney triangulations of semialgebraic sets](https://www.impan.pl/shop/publication/transaction/download/product/84789#page=1),
the theorem on p. 237. A closed union of open
simplices in a finite triangulation is a subcomplex.
Each intersection here is closed conditions minus
a closed subset. Subdivide further until each
closed simplex lies in some strict interior, by
compactness and the mesh bound for barycentric
subdivision. All comparisons of faces are then
covered, and the preceding argument proves (ii).

## 3. Finding such a thickening for any Euler-zero complex

We give details to avoid restrictions on the local
structure of the starting complex. It need have
neither manifold neighbourhoods nor a circle action.
Take a connected nonempty finite simplicial complex
K with χ(K)=0. We will construct a compact connected
smooth domain N in Euclidean space of **even**
dimension, homotopy equivalent to K.

### An explicit semialgebraic neighbourhood

Use the standard realization in coordinate space
ℝᵐ by barycentric coordinates. Increase m by
unused coordinates if necessary to be even and at
least four. Treat the unused indices as outside
the vertex set, so their singletons are nonfaces.
Put t₊=max(t,0) and set

    f(x) = (Σ_i x_i−1)² + Σ_i (−x_i)₊²
                       + Σ_F ∏_{i∈F} (x_i)₊²,                          (3)

summing over minimal nonfaces F. This is C¹,
nonnegative and vanishes exactly on K. Its bounded
sublevels are compact, by the sum and negative
part bounds.

Choose ε>0 small enough that mε<1/(4m). In a
sufficiently small closed positive sublevel f≤2c
the indices with x_i>ε form a nonempty face, by
the last sum and the bound on Σx_i. Thus we have
a continuous map to K,

    r_i(x)=(x_i−ε)₊ / Σ_j(x_j−ε)₊.

On K it stays in the same closed simplex as x.
Moreover r_i(x)≤(1+1/m)(x_i)₊ by taking c smaller,
since the denominator is at least 1−√(2c)−mε.
On the segment x(s)=(1−s)x+s r(x) the derivative
of f is **strictly negative** for 0≤s<1 whenever
f(x)>0. Indeed the first term and each negative
part term scale by (1−s)². In a nonzero product
some factor has r_i=0 because F is a nonface.
Before squaring it has logarithmic derivative
−1/(1−s), while each other positive coordinate
has logarithmic derivative at most 1/m. A zero
product stays zero. This proves the assertion,
including strict descent at s=0.

One can take a smooth semialgebraic domain by
replacing every t₊ in (3) by

    (t+√(t²+η²))/2

for a sufficiently small η>0. Denote the resulting
function by g. The squares converge in C¹ on
compact sets to t₊², directly by differentiation,
so g tends to f in C¹ there. Also g≥f. Use
N={g≤c}. For small η this contains K in its
interior. At all points on the preceding segments
where c/2≤f(x(s))≤c, the derivative of g along
the segment is still strictly negative, uniformly
for f(x)≤2c. Indeed the pairs (x,s) in question
form a compact set on which the derivative for f
is strictly negative. Every point g=c has f in
this band. Taking s=0 gives regularity of the
boundary. A segment starting in N cannot leave
it, since every crossing of g=c is strictly
inward. The segments thus give a homotopy from
the identity of N to inclusion after r, and on K
the same homotopy stays in K. This proves the
claim about the homotopy type. The expressions
with square roots define semialgebraic sets, for
instance by eliminating the square roots using
signs and squaring.

### The field at the boundary and in the interior

Let n be the outward unit normal along ∂N. Choose
a constant orthogonal complex structure J on ℝᵐ,
rotating consecutive coordinate pairs by a right
angle. Then Jn is nowhere zero and tangent along
∂N. Extend this field along a collar by the product
coordinates, extend to N using a cutoff and make
it transverse to zero by a perturbation away
from the collar. For the latter one can use a
small generic constant vector on the compact
part containing the zeros with a cutoff in the
nonvanishing region.

The sum of the interior indices is zero. To see
it, double N along its boundary. The product field
on the collar gives a smooth doubled field. Each
index occurs twice, since changing the orientation
changes both the coordinates and the vector basis.
The double has Euler characteristic
2χ(N)−χ(∂N)=0, since ∂N is closed orientable of
odd dimension. Apply Poincaré–Hopf on the double.

Enclose the finitely many zeros in a smooth closed
ball in the connected interior. For example take
small disjoint balls and connect them by thin
tubes along an embedded tree. The normalized
field on the boundary of this ball has degree
zero, the sum of the indices. It extends over
the ball as a map to the unit sphere by the
degree theorem for maps of spheres of the same
dimension. Replace the normalized field there.
This gives the required continuous unit field
tangent to ∂N. For the two standard facts used
in this argument see Peter Petersen,
[Manifolds, Transversality, and de Rham Cohomology](https://www.math.ucla.edu/~petersen/manifolds.pdf#page=112),
Theorem 5.4.26, the proof of Theorem 5.4.36
and §8.2 for Euler characteristic. Doubling lets
us keep the prescribed boundary field in the
index argument.

Together §§2–3 give a finite face poset Q₀ with
a cover and with |Q₀| homotopy equivalent to |P|,
applying the construction to each component of
the order complex of P. After subdivision we may
take the homotopy equivalence to be induced by
an order map f:Q₀→P. Indeed approximate by a
simplicial map from a subdivision to the order
complex and send each nonempty face to the
maximum vertex of its image chain. On realizations
this last choice is homotopic to the given map
by straight lines in the image simplices. All
subdivisions used here preserve the closed sets,
the half-open intersections and the comparison
condition from §2.

## 4. A strict retraction

Take three copies of Q₀ and the original P, with
the following comparisons between pieces,

    Q₀ → Q₁ ← Q₂ → P.

On either identity arrow compare x to y when x≤y
in Q₀. On the last arrow compare x to p when
f(x)≤p. Call the resulting poset Q. The map r to P
is f on the three copies and the identity on P,
with the evident section. It induces a homotopy
equivalence. Indeed the first three pieces form
the product with a contractible fork. The last
two pieces retract onto P, by the identity on P
and f on Q₂. The composite of this retraction with
inclusion is pointwise above the identity, giving
a homotopy. The two subcomplexes meet in Q₂,
whose inclusion into each is a homotopy equivalence.
They cover since every chain lies in one of them.
Gluing along subcomplexes proves the assertion.
In particular Q₀→Q is also a homotopy equivalence.

Keep the old labels on Q₀,Q₁ only. Give one extra
label to all points of Q₁,Q₂,P. Each comparison is
covered and all label sets are convex.

* For just the extra label take the exact sequence
  of a local system on Q with its quotient supported
  on Q₀. Restriction is an isomorphism on cohomology
  by the homotopy equivalence with Q₀, also with
  local coefficients. Thus the kernel has zero
  cohomology.
* If any old label occurs, all chains with nonzero
  terminal value lie in the product of Q₀ with
  the fork. Its local systems are pulled back from
  Q₀ up to isomorphism, by transport on the fork.
  The coefficient condition is a nonempty set of
  old labels on Q₀ times a condition on the fork,
  allowing just its middle point if the extra
  label also occurs. Cohomology vanishes by (1)
  on Q₀ and the tensor product resolution.

This proves 3 and finishes the proof. The empty
poset can be left empty.

The retraction is useful even for a family of
order maps satisfying relations. Given f_ij:P_j→P_i
with f_ij f_jk=f_ik for i<j<k, use s_i f_ij r_j
between the covered posets for strict comparisons
and the identity for equal indices. These new
maps still compose strictly. The equality rs=1
at the intermediate index is what makes this work.
