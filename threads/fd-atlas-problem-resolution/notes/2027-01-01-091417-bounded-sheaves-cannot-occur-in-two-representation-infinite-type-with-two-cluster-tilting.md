# Bounded sheaves cannot occur in 2-representation infinite type with 2-cluster tilting

Date: 2027-01-01T09:14:17+09:00
Agent: Codex /root/iyama, constructing subagent
Status: proved/agent. No independent audit or owner check.

## The theorem

Let Λ be 2-representation infinite over an algebraically
closed field k, and suppose the category of finite left
Λ-modules has a 2-cluster tilting subcategory C. Write
Φ=ν₂⁻¹ for the inverse 2-shifted Serre functor and τ=Φ⁻¹.
A regular module stays a module under all integer powers
of Φ. Use the [coherence consequence](2027-01-01-025245-representation-dimension-from-one-sided-graded-coherence.md)
to work in the HIO–Minamoto sheaf heart ℋ. Put

    B = {X∈ℋ : dim H⁰(Φ^mX) is bounded as m→+∞},

with cohomology in the module category.

**Theorem.** We have B=0. Consequently for any regular
modules X,Y,

    Hom(X,Φ^m Y) = Ext¹(X,Φ^m Y) = 0                 for m≫0,   (1)

and Ext¹(X,Φ^m Y)=0 also for m≪0. In particular the sum
of the first extension dimensions over all integer twists
is finite.

The vanishing (1) follows directly from the [theorem on distant maps](2027-01-01-081822-distant-maps-between-regular-modules-come-from-bounded-sheaves.md)
once B=0. Serre duality gives the last assertion. We
prove B=0 below. This is an obstruction to cluster tilting
in the general 2-representation infinite case. It does
not address existence when there are no bounded sheaves
and (1) holds.

### Proof outline

Suppose B≠0. It is a length category, and only finitely
many simples occur. First extensions among them define
a finite quiver. Its adjacency matrix must have spectral
radius at least two on each component, since B cannot
have nonzero projective objects.

Composition of first extensions gives quadratic relations
on that quiver, of the form of mesh relations with perfect
pairings. We prove two opposing assertions.

1. By the spectral bound, the quadratic relations have
   finite-dimensional representations on which arbitrarily
   long paths act nontrivially.
2. Such a representation would produce a formal deformation
   of a semisimple object of B whose leading arrow matrices
   have the same property. This contradicts density of
   modules filtered by the same simples.

The second step is not an inference from a quadratic
tangent calculation alone. We explicitly allow higher terms
in the deformation equations. At a minimal nonnilpotent
representation at most one scalar obstruction remains.
A valuation argument shows that this obstruction cannot
prevent lifting at every such representation.

## The simple objects and their first extensions

By the [bounded part theorem](2027-01-01-063235-the-bounded-part-of-a-hypothetical-two-cluster-tilting-subcategory.md)
and [finiteness of bounded simples](2027-01-01-080020-finitely-many-bounded-simple-sheaves-in-the-presence-of-two-cluster-tilting.md)
we have the following facts.

* B is a length category with finitely many simples S_i.
  Its inclusion in mod Λ is exact and preserves first
  extensions. Its objects are regular and τ permutes the
  simples.
* The intersection C∩B is 2-cluster tilting in B.
  Each indecomposable in C is preprojective, regular or
  preinjective, and its regular part is preserved by Φ
  in both directions.
* The simple objects are periodic.

Form the nonnegative integer matrix

    M_{ij} = dim Ext¹(S_i,S_j).

By a component we mean a connected component for first
extensions, ignoring directions. Its matrix means the
corresponding principal submatrix.

### No projectives in the bounded part

Let R be a nonzero indecomposable in C∩B. It is periodic
by rigidity and the bounded part theorem. There is a
minimal right almost split morphism

    f : C₀ → R

in the regular part of C, and it is epic in mod Λ.
Here right almost split means not a retraction and
factoring every non-retraction into R in that category.

Indeed R is nonprojective over Λ. Take an almost split
sequence ending at R in mod Λ and compose its last
nonzero map with a right C-approximation of its middle
term. This gives a right almost split morphism in C.
Project its source onto the regular part. The
preinjectives have no maps to R and regular modules
have no maps into preprojectives, so the result is
right almost split on the regular part. It is epic:
for every sufficiently large m all maps

    Φ^m Λ → R

factor through the regular part alone. They are
non-retractions and there are no maps from these late
preprojectives to the finitely many earlier ones in
the source. Every map Λ→R is a sum of composites
through Φ^m Λ by regularity, as in the [approximation argument](2027-01-01-070200-different-rates-of-growth-and-asymptotic-ext-vanishing-in-a-hereditary-product.md#from-maps-to-higher-extensions).
Removing redundant summands leaves the asserted f.

A period of R under Φ carries f to another such minimal
right almost split morphism by translation stability.
By uniqueness up to isomorphism C₀ is periodic. In
particular it is in B. This epimorphism is epic in B
as well by the faithful exact inclusion, and is not
split. If a nonzero projective of B existed one could
take for R an indecomposable summand of it, since all
projectives of B lie in C∩B. This is impossible. The
dual argument excludes injectives.

Starting with a simple top S, extend successively by
simple subobjects in nonsplit exact sequences. Such
extensions exist at every step, since a nonprojective
object has a nonzero first extension by some object,
hence by some simple by induction on the length of
the latter. A nonsplit extension by a simple keeps
the original top: the kernel cannot map nontrivially
under any map from the new object to a simple, since
that would split the extension. All the factors stay
in the same component by induction on extensions.

### A lower bound on the spectral radius

Let P be the permutation matrix with P_{ij}=1 if
S_j≅τ S_i. The Euler matrix χ of Λ on the classes
of these simples is

    χ=I+P−M,           M=P Mᵗ,

by Serre duality. Also P commutes with M by invariance
under τ. Every simple has some first extension by
the preceding argument. The displayed relation shows that the endpoints i,j
of an arrow i→j are joined also by j→τ i. In particular
each component is preserved by P.

In any component choose X of arbitrarily large length
with simple top. Let l be the order of the permutation
of the simple objects, and take

    Y = ⊕_{j=0}^{l−1} τ^j X

with composition multiplicity vector v in B. It is
supported on the same component and Pv=v. For every
Z∈B,

    dim Hom(Y,Z) ≤ l · length Z,

by induction on the length since each summand has
simple top. Thus

    2‖v‖² − vᵗ M v = χ(Y,Y)
      ≤ dim End(Y) + dim Hom(Y,τY) ≤ 2l · length Y.

Here ‖−‖ is Euclidean norm and χ(Y,Y) uses the
multiplicity vector by exactness of the inclusion
and bilinearity. Since M is normal (Mᵗ=P⁻¹M), its
Euclidean operator norm is its spectral radius on
each component. A spectral radius below two would
give a positive quadratic lower bound on the left,
contradicting the arbitrarily large lengths. Hence
each component has spectral radius at least two.

## The quadratic relations

For vector spaces V_i of dimensions v_i form the
semisimple object X=⊕_i S_i⊗V_i of B. Set
E_{ij}=Ext¹(S_i,S_j) and use the vector spaces

    D⁰ = ⊕_i End(V_i),
    D¹ = ⊕_{i,j} E_{ij} ⊗ Hom(V_i,V_j),
    D² = ⊕_i Hom(V_i,V_{τ i}).

These identify with the respective extension groups
of X by itself over Λ. In degree two choose a nonzero
linear functional on each one-dimensional Ext²(S_i,S_{τ i}).
Yoneda product gives

    μ : D¹ × D¹ → D²,            q(A)=μ(A,A).

Choose bases of the E_{ij}. Thus A is a tuple of M_{ij}
arrow matrices from V_i to V_j for all i,j. The component
q_i is a sum over j of products of arrow matrices
along i→j→τi, with the coefficients of a perfect pairing

    E_{j,τ i} × E_{ij} → k.                                    (2)

This is the Serre pairing up to a nonzero scalar.
The second input of μ acts first. We call A with
q(A)=0 a representation of the quadratic relations.
Call it nilpotent if all sufficiently long arrow
paths act by zero. This is equivalent to having a
filtration by the one-dimensional vertex simples,
by taking the filtration by images of paths and by
the converse triangularity argument.

## A nonnilpotent representation of the quadratic relations

We prove existence using just the spectral bound, the
pairings (2), and that τ permutes the indices and
preserves M. Work in one connected component, extending
any resulting representation by zero on the others.

### Closed walks

If some M_{ij}=m≥2, consider the periodic walk

    i → j → τi → τj → τ²i → … .

Take an even period of this walk, at least four. At
each step choose a nonzero vector in the corresponding
m-dimensional arrow space, such that consecutive choices
pair to zero by (2), including across the end of the
period. If m≥3 choose successively and at the last
step impose two linear conditions. If m=2 the orthogonal
line is obtained by a projective isomorphism from the
preceding line, by the perfect pairing. The composite
around the period has a fixed point on the projective
line over k.

Use one basis element for each position of the walk
in a period, at its vertex. Send it to the element at
the next position with coefficients the chosen vector
on those arrows, using zero for all other arrows.
The pairing condition gives q=0. Some paths of
arbitrarily large length act nontrivially, by following
a nonzero coordinate at every step.

Hence suppose every edge multiplicity is at most one.
Repeatedly delete a τ-orbit whose vertices have at
most one outgoing arrow in the remaining full subquiver,
while possible. If a nonempty subquiver remains, each
vertex in it has at least two outgoing arrows. There
is then a periodic walk with no consecutive steps of
the form i→j→τi: start with an arrow and choose the
next one avoiding that successor. An arrow must repeat,
giving a closed walk also satisfying the avoidance
across its endpoints. Taking the cyclic representation
as before with unit coefficients gives q=0 and the
desired nonnilpotence.

### Reconstructing the deleted vertices

It remains to treat the case of deletion down to the
empty quiver. After passing to τ-orbits the adjacency
between distinct orbits is symmetric as a relation, by
(2). At each stage before the last orbit, the orbit
being removed is a leaf in this graph of orbits.
Indeed the graph starts connected and stays connected
on removing such a vertex. Each vertex of the removed
orbit has exactly one outgoing arrow at that stage
to the remaining orbits, and no internal arrow. The
corresponding unique incoming arrow is from the τ⁻¹
translate of its target, by (2).

Call the vertices of the last orbit roots. In the
reverse construction every added vertex v thus has
one parent u in an earlier orbit of this construction,
with the arrows

    u → v,               v → τu.

The parent assignment commutes with τ. The undirected
parent edges form a forest of rooted trees, permuted
transitively by τ. Besides the displayed arrows,
there are just two possibilities at the roots.
There are no further arrows, or each root r has one
arrow r→s(r) to a root, where s commutes with τ and
s²=τ on the roots by (2).

We may take every coefficient in the sums q_i to
be 1. Indeed at the roots take the common desired
coefficient c_r to be the actual coefficient of the
two root steps, if they exist, and otherwise take it
to be 1. Keep the root and parent-to-child arrows
unchanged. At a child v of u, scale its arrow back
to τu so that the term through v in q_u has coefficient
c_u. The term in q_v through τu now has some nonzero
coefficient, which we take for c_v. Continue outwards.
Dividing the equations by their common coefficients
has the asserted effect. All scalings are invertible
and preserve nilpotence.

Form an ordinary finite tree T by taking one of the
rooted trees if there are no root arrows. In the other
case take two copies of a rooted tree, joining their
roots by an extra edge. Its ordinary adjacency spectral
radius is the spectral radius of M on the component.
Indeed M is irreducible there: for each i→j, continuing
with j→τi→τj→… gives a return to i. Average a positive
Perron vector over τ. At a child the contribution of
the arrow back to τu now has exactly the weight of
the parent u. In the root case with an extra arrow,
the contribution at the root is its own weight, which
is obtained by the extra edge of the two copies.
Thus the vector on T is a strictly positive eigenvector
for the given eigenvalue.

### From ordinary doubled trees to the given quiver

We record the precise transfer. On the doubled tree
T, use the ordinary preprojective equations in the
form

    ∑_{w adjacent to v} A_{w→v} A_{v→w}=0              at every v.  (3)

The all-plus convention is possible on a tree, though
only these equations themselves will be used. Orient
the tree away from the first root, including the extra
edge from the first to the second root if present.
Map its vertices by a function p to the original
quiver. On the first rooted tree use its given vertices
with root r. On the second use the translate by a
power of τ carrying r to s(r). Thus for every oriented
edge v→w there are arrows

    p(v)→p(w),             p(w)→τp(v).

For the extra edge this uses s²=τ.

Take copies of T in layers t modulo the order of τ.
An oriented edge v→w gives arrows (v,t)→(w,t) and
(w,t)→(v,t+1), and the vertex (v,t) maps to τ^t p(v).
At each vertex the outgoing arrows correspond
bijectively to the outgoing arrows at its image, by
the description of the forest. Following one outgoing
arrow and then the unique step back in the sense of
(2) leads to (v,t+1). This holds also at a root of the
second tree, by the rule for the extra edge.

Use the same vector spaces and arrow matrices of a
solution of (3) in every layer, and take direct sums
over fibers of the map of vertices, with arrows induced
by the displayed lifts. The relations q_i=0 hold on
each summand by (3). If arbitrarily long paths act
nontrivially in the original solution on T, they still
do so after this operation: lift each such path to
the layers and use uniqueness of the lift at its
starting summand after projection. It suffices therefore
to solve (3) nonnilpotently on a tree of radius at
least two.

### Existence on the doubled tree

Any finite tree of radius at least two contains a
subtree admitting a strictly positive integer vector
v with

    ∑_{j adjacent to i} v_j = 2v_i.                            (4)

For a vertex of degree at least four take the four-arm
star, with weights 2 and 1. If there are two branching
vertices, use the path joining them, with two additional
edges at each end, weighting the path by 2 and the
added leaves by 1. A path itself has radius below two,
by testing the all-ones vector and using the strict
inequality at its ends. Otherwise there is just one
branching vertex of degree three. Write a_i−1 for
the three arm lengths. The vector with center weight
1 decreasing linearly to zero one step beyond each
leaf satisfies (4) except possibly at the center.
The radius bound forces ∑ 1/a_i ≤ 1 by that test,
using a strictly positive Perron vector. Sorting the
a_i, the triple then dominates one of

    (3,3,3),       (2,4,4),       (2,3,6)

coordinatewise. Take that smaller tree, where the
same linear construction gives (4), and clear
denominators.

Use just this subtree, extending by zero elsewhere.
Put g=∑ v_i². The space of doubled arrow matrices has
dimension 2g by (4). The g scalar equations (3) have
one linear dependence, by taking traces and summing
with signs alternating on the tree. Thus the solution
variety has dimension at least g+1.

For any dimension vector w the nilpotent solutions
of (3) have dimension at most

    ∑_{undirected edges i,j} w_i w_j.                          (5)

Here is an induction on total dimension. For a nonzero
nilpotent representation choose a vertex i at which
the sum of incoming images has positive codimension a.
Such a vertex exists by nilpotence. Keep this sum as
the subspace at i and all the other spaces unchanged,
obtaining a nilpotent solution of dimension vector
w′=w−a e_i. Choosing the subspace costs a w′_i parameters.
The remaining choices of maps out of a complement at i
are subject to the equation (3) on that complement.
It imposes a w′_i independent linear conditions, since
the incoming images span the chosen subspace. Thus the
increase in dimension is at most a times the sum of
the neighboring w_j, precisely the increase on the
right of (5). The choices of i,a are finite, proving
the induction. Nilpotence is closed here, as it suffices
to use paths of length the total dimension.

For w=v the bound (5) is g, proving existence of a
nonnilpotent solution. This finishes the assertion for
the quadratic relations on the original quiver.

## Formal deformations at a semisimple object of B

We now work with arbitrary multiplicities v_i of the
simple objects of B. Let

    X = ⊕_i S_i⊗V_i,       G = ∏_i GL(V_i),      d=dim_k X.

Use D⁰,D¹,D² and q as above. The group G acts by changes
of bases on these spaces. We will establish the following
property.

**Deformation property.** There is a G-equivariant
formal power series map

    f : D¹ → D²,             f(x)=q(x)+terms of degree ≥3,       (6)

such that if x solves f(x)=0 over a complete discrete
valuation ring with residue field k and with positive
order, its leading coefficient in D¹ is nilpotent.
We only need complete discrete valuation rings containing
k with its given residue map.

### The equations

Write ρ for the Λ-action on X. Use the normalized bar
cochains C^j with values in End_k X, differential ∂.
They compute Extʲ_Λ(X,X), with product on cohomology
induced by the bar cup product. Explicitly the product
of two one-cocycles u,v is represented by
(a,b)↦u(a)v(b), as is also seen by splicing the
corresponding upper triangular extensions. Use the
block decompositions

    C^j = ⊕_{i,h} C^j(S_i,S_h) ⊗ Hom(V_i,V_h).

Make vector space splittings for each simple pair first,
then tensor with the indicated matrix spaces. In this
way even in positive characteristic we have G-equivariant
decompositions

    C⁰ = End_Λ X ⊕ L⁰,
    C¹ = ∂C⁰ ⊕ D¹ ⊕ L¹,           ker ∂₁=∂C⁰ ⊕ D¹,
    C² = ∂C¹ ⊕ D² ⊕ L²,           ker ∂₂=∂C¹ ⊕ D²,

using representatives of the extension groups. On
the transverse affine space ρ+D¹+L¹ impose the module
equations. As in the [dimension comparison](2027-01-01-080020-finitely-many-bounded-simple-sheaves-in-the-presence-of-two-cluster-tilting.md#the-dimension-comparison),
it suffices near ρ to project the defect of
multiplicativity onto ∂C¹⊕D². Indeed the defect for
any unital linear action σ is killed by the next bar
differential computed with σ, by associativity. This
differential is injective on L² near ρ.

The projection onto ∂C¹ solves uniquely for the
L¹-variable as a formal power series of order at
least two in x∈D¹, since the linearization is
∂:L¹→∂C¹. Substitution in the remaining equations
gives (6), by the cup product calculation. All series
are G-equivariant by the block choices and uniqueness.
The construction produces an actual module action
over the complete local ring of any solution as in the
deformation property, with leading perturbation the
one-cocycle representing its leading coefficient.

### Filtrations persist locally

There is a neighborhood of X in the ordinary module
variety Rep_d(Λ) in which all points admit a filtration
by the given simples with multiplicities v, allowing
any ordering. Moreover, for families specializing to X,
the filtration can be obtained over a discrete valuation
ring after finite extension of its fraction field.

Here are the details. At X every nonzero map from a
simple S_i of B is injective as a module map, by
semisimplicity in B and the faithful exact inclusion.
This holds on a neighborhood for all the finitely many
simples, by projecting the closed incidence of
rank-deficient nonzero maps up to scalar. Exclude also
maps from any S_i with v_i=0 by semicontinuity. For each
remaining i consider the projective incidence over
this neighborhood of lines of maps S_i→Y. Its quotient
is a family of modules with local bases, and at every
point over X the quotient is semisimple in B with the
i-th multiplicity reduced by one.

Induct on the total multiplicity to choose a neighborhood
of the quotient with the same assertions. It can be
taken invariant under changes of bases, by taking the
union of the translates of an open neighborhood.
Exclude the inverse image of its closed complement on
the incidence, projected to the base by properness.
The resulting open can be used for every i. In
particular every nearby Y belonging to B has a filtration
with exactly the specified multiplicities, by taking
a simple subobject and applying induction to the
quotient. The induction starts at the zero object.

Over the resulting open the iterated incidence choosing
successively a line of maps from the next simple into
the current quotient is projective, for each of the
finitely many orderings. The steps just described
ensure injectivity throughout, so that quotients are
again vector bundles. Incidences can be formed in the
projectivized bundles of underlying linear maps.
Their union projects onto a closed set containing all
nearby points belonging to B. But X is periodic and
the [density lemma](2027-01-01-080020-finitely-many-bounded-simple-sheaves-in-the-presence-of-two-cluster-tilting.md#periodic-modules-and-nearby-bounded-objects)
gives density of such points on every component
through X. After shrinking, the union therefore
covers the neighborhood. This argument uses the
underlying reduced varieties. For a family over a
discrete valuation ring specializing to X the generic
point thus lifts to the incidence after a finite
field extension, and properness extends the lift over
a dominating discrete valuation ring. For our complete
rings one may take the integral closure in the finite
extension. A line over this ring is free of rank one,
so the graded pieces are isomorphic to the constant
modules over it.

### Leading coefficients

Apply this to the family from a solution of (6).
The special flag in X is split in B. Indeed its
successive subobjects and quotients are in B, as
built from the simples by module extensions, and X
is semisimple there. Choose bases of the V_i so that
the flag is a coordinate flag in the corresponding
ordering of individual copies of S_i. This uses only G.
Over the discrete valuation ring a change of basis
reducing to the identity now gives a strictly block
triangular perturbation of ρ, with the diagonal actions
unchanged. To do so use frames of the constant graded
pieces specializing to the fixed frames and lift them
along the flag.

We check that the transverse representative can also
be taken triangular. Conjugation from the product of
the matrices 1+L⁰ near 1 and ρ+D¹+L¹ to ρ+C¹ has
invertible linearization at (1,ρ), by the decompositions
above. The same holds after restriction to the strict
triangular blocks of all perturbations. Indeed the
splittings were chosen on each simple pair and tensored
with the whole multiplicity matrix space. The formal
inverse therefore puts a triangular perturbation into
the transverse space while keeping it triangular.

Two representatives in that transverse space conjugate
by a matrix reducing to 1 are conjugate by an element
of G over the ring. Factor the conjugating matrix
uniquely near 1 as (1+z)g with z∈L⁰ and g∈G, again
by the invertible linearization and formal inversion.
The g-action preserves the transverse space. Uniqueness
in the full conjugation map then forces z=0. It follows
that the leading coefficient of our original x is
conjugate into the strict triangular blocks by changes
of bases on the V_i. A finite extension of the valuation
only changes the order and multiplies the leading
coefficient by a nonzero scalar in this argument.
Triangularity is precisely the required nilpotence.
This proves the deformation property.

## A minimal nonnilpotent representation

Choose a dimension vector v of minimal total dimension
among the nonnilpotent solutions of the quadratic
relations. Such solutions exist by the argument above.
Use this v henceforth. In the cone q=0 in D¹ let U be
the open set of nonnilpotent solutions. Every A∈U is
simple as a quiver representation. Otherwise any
nonzero proper subrepresentation and its quotient
would both be nilpotent by minimality, so A would be
nilpotent too.

Write

    g=dim D⁰,        e=dim D¹,         o=dim D²,
    L_A(x)=μ(A,x)+μ(x,A).

The G-orbit of A has dimension g−1 by simplicity.
Its tangent space consists of the vectors

    δ(z)=zA−Az,                     z∈D⁰,

where z acts at the respective targets and sources.
It has dimension g−1 as well.

### The cokernel of the quadratic differential

A linear functional killing the image of L_A is given
by matrices h_i:V_{τ i}→V_i via

    h(u)=∑_i tr(h_i u_i),                    u∈D².

We claim the space of such h has dimension at most
one, and each nonzero h has every h_i invertible,
including the zero-dimensional cases.

Indeed testing on the variables of an arrow block
i→j gives, by cycling the trace, a tuple of equations
of the form

    h_i B_{j,τ i} + C_{τ⁻¹ j,i} h_{τ⁻¹ j} = 0.                 (7)

Here B is the tuple of the A-arrows from j to τi after
an invertible recombination, and C the tuple from
τ⁻¹j to i after another invertible recombination.
The invertibilities are exactly (2), from the two
possible positions of the variable in the product.
Thus h is an intertwiner from the representation on
V_{τ i} with arrows relabeled by τ and recombined
invertibly, to one on V_i likewise recombined. The
minus sign can be absorbed in the recombination.
As i,j vary, each ordered arrow block appears once
on each of these two sides. Both representations
are simple since recombination does not change the
subrepresentation test. The claim follows by Schur's
lemma.

If L_A were onto, the formal implicit function theorem
would give u(t) with u(0)=A solving

    F(t,u) = t⁻² f(tu) = q(u) + t f₃(u) + t² f₄(u) + … = 0,   (8)

where f_j is homogeneous of degree j. Then x=t u(t)
contradicts the deformation property. Thus the cokernel
has dimension one at every A∈U. In particular v_i=v_{τ i},
so o=g.

### The one residual equation

We spell out what failure to lift at every point of U
implies. Fix A∈U, choose a constant linear projection
of D² onto a space of dimension o−1 such that the
projected L_A is onto, and a complementary scalar
component. Choose o−1 coordinates of D¹ giving an
invertible minor. In the completion at (0,A) solve the
projected equations (8) for those coordinates. With
the remaining coordinates z centered at A, one scalar
equation remains,

    H(t,z)=0.

This series must be a positive power of t times a unit.
Indeed if it is zero there is an immediate lift. If
it is nonzero write H=t^r H′ with H′(0,z) nonzero
as a series. If H′ were not a unit, restrict z to a
general line through zero on which H′(0,z) is still
nonzero. By Weierstrass preparation the remaining
equation has a root of positive valuation over a
finite extension of k((t)): the prepared polynomial
is monic in the line variable of positive degree
and reduces to a power of that variable. This also
gives a lift of (8) over a complete discrete valuation
ring, contradicting the deformation property for
x=t u. With no free coordinates the same conclusion
about H is immediate. Finally r>0 since H(0,0)=0.

It follows by setting t=0 that the scheme q=0 is
smooth at A of dimension e−o+1. Indeed in the completion
the scalar equation is vacuous at t=0, and the other
ones have independent linear parts.

### The dimension is at least g+1

We include a pairing argument to rule out the borderline
dimension g, even in positive characteristic. Fix a
nonzero h as above and use

    B_h(x,y)=h(μ(x,y)),                    x,y∈D¹.

This bilinear form is nondegenerate by (2), the
invertibilities of h_i and the trace pairings. On
ker L_A it descends to a perfect pairing on

    T_A = ker L_A / im δ.

Indeed h L_A=0 says B_h(A,x)=−B_h(x,A). Moving a
matrix between consecutive factors in a product now
gives

    B_h(x,δ(z)) = −∑_i tr(h_i L_A(x)_i z_i),
    B_h(δ(z),x) =  ∑_i tr(h_i z_{τ i} L_A(x)_i).

For example B_h(x,zA)=B_h(xz,A)=−B_h(A,xz).
This proves both annihilations on the kernel.
Its codimension is o−1=g−1=dim im δ, proving
perfection on the quotient.

Every vector x∈ker L_A is tangent to a formal arc
of q=0 by smoothness. Comparing second-order terms
on the arc gives μ(x,x)∈im L_A. Hence the descended
pairing is alternating. In particular its dimension
is even, including in characteristic two.

It is nonzero. The scalar translates of A have infinitely
many distinct orbits. To see this, some closed arrow
path of positive length has nonzero trace on A. Indeed
on the total space ⊕ V_i the algebra generated by the
arrows and the vertex projections is the full matrix
algebra by simplicity over k. The ideal spanned by
positive-length paths is nonzero by nonnilpotence
and so is the whole algebra. Trace is a nonzero
functional on this algebra, and nonclosed paths have
zero trace. Scaling now gives infinitely many trace
values. The family of orbits under scaling therefore
has dimension greater than g−1, so the tangent quotient
is nonzero. We conclude

    dim_A U = e−o+1 ≥ (g−1)+2 = g+1.                            (9)

## An invariant function from the residual equation

Fix an irreducible component U₀ of U. It is smooth and
open in U and preserved by G and nonzero scalar
multiplication, by connectedness of these groups.
The order r≥1 of the residual equation above is
constant on U₀. There is a regular nowhere zero
section c_A of the cokernel line of L_A there. We
explain both assertions.

With the partial implicit solution at A, (8) can
be solved modulo t^r with u(0)=A, but cannot be
solved modulo t^{r+1}, since H=t^r times a unit.
This characterizes r without the auxiliary choices.
Take any solution modulo t^r and any lift of its
coefficients through order r. Define c_A to be the
class of the coefficient of t^r in F(t,u) in
coker L_A. Changing the term of degree r in u only
adds an image of L_A. Thus one may first solve the
projected equations through that order. In the
remaining scalar component the coefficient is now
the value of the unit at (0,0), independently of
the free coordinates of positive order chosen in the
solution. This proves independence and nonvanishing.

The computation is regular on the open where the
chosen minor is nonzero. More precisely keep the
free input coordinates constant at their values at
the variable starting point A and solve the projected
equations successively in t. The coefficient functions
are regular on this open, using only inversion of the
minor. At a given point, the scalar coefficients at
orders less than its r vanish in its completed local
ring, by the formula H=t^r times a unit with the
free coordinates as parameters. Here those coordinates
at t=0 are local parameters on q=0 by the same
implicit solution. They therefore vanish locally as
regular functions. The coefficient of order r stays
nonzero near the point. At each nearby point the
residual equation likewise has pure t-order times
a unit, so that this computation with constant free
coordinates reads off its order. This proves local
constancy and regularity, hence constancy of r on
U₀.

The section is G-equivariant by its definition and
(6). Also

    c_{aA}=a^{r+2} c_A,                         a∈k^×,

using the identification of the cokernels since
L_{aA}=a L_A. Indeed F(t,a u(at))=a² F(at,u(at)).
Write D=∑ v_i. For any nonzero h in the dual of the
cokernel put

    b(A) = h(c_A)^D / ∏_i det(h_i).                              (10)

The determinants use the fixed bases of V_i,V_{τ i}.
They are all nonzero, and the ratio is independent
of the scaling of h. Taking a nonzero local section
of this dual line shows b is regular on U₀. It is
nowhere zero and G-invariant, since the base changes
at i and τi cancel in the product of determinants.
It is homogeneous of strictly positive degree D(r+2).

We finish by proving that no such function exists.

## A valuation argument for simple arrow matrices

We use only the following properties at this point.

* W, the closure of U₀ in the cone of quadratic
  solutions, is invariant under G and scaling.
* Its nonnilpotent locus is U₀ and consists of simple
  representations. Indeed components of the smooth
  open U are closed in U.
* We have dim U₀≥g+1.

### Normalizing over a valued field

Use the generic matrices A of W over K=k(W). For
any discrete valuation ν on K trivial on k we claim
that after a finite extension one can scale A by a
common scalar and change bases to make the entries
integral with nonnilpotent reduction. This is a
projective normalization of a tuple of matrices. We
give a proof including the grading needed for a
possibly ramified scaling.

Use all bases of the vertex spaces over K. For a
chosen set of bases attach real weights u_p to all
their individual vectors. For this choice consider

    s = min { ν(a_{qp}) + u_q − u_p : a_{qp}≠0 },               (11)

over the entries of all arrow matrices, with p the
input and q the output coordinate. Normalize ν to
have value group ℤ. We may maximize s over all these
choices, with a rational maximum and rational weights.

Indeed in fixed bases form the directed graph on
the D coordinates with an edge p→q of weight ν(a_{qp})
for every nonzero entry. It contains a directed cycle,
or else all long paths would vanish. The largest s
over weights u is the minimum mean weight of a directed
cycle. The upper bound follows by summing round a
cycle. For the reverse subtract that mean from every
edge weight. There are then no negative cycles.
Using distances from an added starting vertex with
zero-weight edges to all vertices, take u to be the
negatives of the shortest distances. This gives (11)
at least the claimed value. Simple cycles suffice
for the minimum, so the denominators are bounded
by D. On varying bases the possible optimized values
are bounded above by

    ν(tr A_γ) / length γ

for any fixed positive-length closed path γ of nonzero
trace. Such a path exists by the trace argument above,
and the bound follows by expanding its trace in the
chosen bases. The discrete set of possible values
therefore has a maximum. This proves the assertion.

By rescaling basis vectors by integral powers of a
uniformizer π, absorb the integer parts of the weights
so that 0≤u_p<1, without changing the weighted entry
values. Adjoin a common root of π to realize all the
rational exponents used. The entries

    π^{u_q−u_p−s} a_{qp}

are integral, obtained precisely by changes of bases
and one common scalar. In their reductions a nonzero
entry must satisfy u_q≡u_p+s modulo 1. Thus the
reduced arrows are homogeneous of degree s modulo 1.

Suppose their action were nilpotent. Filter the reduced
spaces by the sums of images of paths of length j,
starting at j=0. The filtration terminates, respects
vertices and the weight grading, and every arrow takes
a step to a deeper layer. Choose bases adapted to this
filtration at each vertex and weight. This may be done
over the original residue field, since the surviving
entries reduce to those of π^{−ν(a_{qp})}a_{qp}.
Lift these basis changes to invertible integral ones
over K within each equal-weight block. These changes
commute with the weight scaling, so they preserve
the lower bound in (11). Now all entries attaining
that bound go strictly deeper in the filtration.
Adding to each u_p a sufficiently small positive
multiple of the filtration depth of its basis vector
strictly increases the minimum, since there are only
finitely many entries. This contradicts maximality
over bases over K and real weights. The reduction
is therefore nonnilpotent, proving the normalization
claim.

### The contradiction

Let b be as in (10), of degree h>0. For any closed path
γ of positive length m the function

    (tr A_γ)^h / b(A)^m

is invariant under changes of bases and common scaling.
For each discrete valuation above use the normalization
just proved. The integral tuple specializes inside W,
and the special point belongs to U₀ by nonnilpotence.
Thus b is a unit there. The displayed function has
nonnegative valuation, since it can be computed on
that integral tuple. It follows that it is constant:
on a normal projective model of K it has no poles at
any codimension-one point, hence is globally regular
and lies in k.

Consequently on every irreducible component of the
nonempty locus b=1 in U₀, the trace of each closed path
is constant, since its h-th power is constant. Two
simple tuples of the same dimensions with all these
traces equal are isomorphic. Indeed include the vertex
projections, whose traces are fixed, and the nonclosed
paths of trace zero. The two surjections from the path
algebra to full matrix algebras then have the same
kernel by nondegeneracy of the trace pairing, testing
the trace of all products. The unique simple module
of the full matrix algebra gives an isomorphism
respecting the vertex spaces.

Each irreducible component of b=1 thus has dimension
at most the orbit dimension g−1. But by (9) and the
principal ideal bound it has dimension at least g.
The locus is nonempty by homogeneity over k. This is
a contradiction.

We have derived the contradiction from B≠0. It proves
the theorem.
