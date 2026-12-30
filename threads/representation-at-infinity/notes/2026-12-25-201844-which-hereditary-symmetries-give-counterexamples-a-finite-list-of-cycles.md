# Which hereditary symmetries give counterexamples? A finite list of cycles

Date: 2026-12-25T20:18:44+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let Q be any finite acyclic quiver over a field k.
There may be parallel arrows. Let σ be any exact
k-linear autoequivalence of its finite-dimensional
representations. We give a finite list of projective
linear transformations deciding the following question,
up to tests of multiplicative order in the field or
quadratic extensions.

    Is there a nonzero Z such that for all large m
    both Hom(σᵐZ,Z) and Ext¹(σᵐZ,Z) vanish?                              (1)

A positive answer always gives a representation with
just zeros and lines at the vertices. The reduction
to such representations is a necessity theorem even for
**wild** quivers. We use it for the Auslander–Reiten
conjecture in §7. Section 8 treats a hereditary
algebra split by a finite Galois extension.

Here is the idea of the proof. Over a finite field,
count the isomorphism classes of indecomposables
**fixed by a simultaneous linear change of the
parallel arrows**. The count is unchanged when we
reverse any bundle of arrows and use the inverse
transpose change. Thus we may arrange for a vertex
to be a sink whenever we want to apply a reflection.
At the end we will only have to consider trees and
cycles. We use finite fields for the counting step
even for an initial question over the complex numbers.

## 1. The test

Let π be the permutation of vertices induced by σ on
simples and b its order. It preserves arrow counts by
Ext¹ of simples. Write θ=σᵇ. Up to natural isomorphism
θ is a change of arrows fixing the vertices. One can
specify it by replacing each arrow i→j by a linear
combination of paths i→j. The matrix on arrows of
length one in each parallel class must be invertible.

Indeed an equivalence fixing the simple classes fixes
their projective covers up to isomorphism. Choose
isomorphisms on these, apply the functor to maps
between them, and use presentations. This gives the
claimed description, with inverse substitution if
using the opposite action convention. Conversely
invertibility in length one suffices by the path
length filtration. We use the convention of the
actual change of representation matrices. Choosing
different isomorphisms of the projectives only gives
vertex scalings, since each vertex projective has
scalar endomorphisms.

Consider the **full subquivers J which are cycles
when the directions are forgotten**. Include the
case of exactly two parallel arrows between two
vertices. Full means retaining every arrow between
the chosen vertices. In particular there are no
chords, and a third parallel arrow excludes the
two-vertex case. Require

    different members of the π-orbit of J have disjoint
    vertex sets and no arrow between their vertex sets.                   (2)

Only the different subquivers count here. An orbit
of size one automatically passes.

Restrict θ to J by setting all entries outside J to
zero. This is well defined since θ preserves modules
supported on J. It gives the following transformation
of a parameter.

* For two parallel arrows, take the projective action
  of the invertible two-by-two matrix on the pair of
  arrow values.
* On a longer cycle there may be an arrow a for which
  all the other edges form a directed path with the
  same start and end as a. In this case normalize
  those other arrows to one on a representation with
  a line at each vertex. Take the value u on a.
  The transformation is u↦αu+β with α≠0. Indeed a is
  the only arrow admitting a longer path in its
  place, and the product of the new values on this
  path is an invertible constant by which to divide.
* Otherwise only nonzero scalar multiples are
  possible on J. Traverse the cycle and multiply
  the arrow scalars, inverting when walking against
  an arrow. The action on the product u of the arrow
  values with these signs is u↦αu for the resulting
  scalar α. Use u≠0 in this case.

These are elements of PGL₂(k). In every case the
transformation is the identity exactly when the
substitution on J is by vertex scalings. This follows
by normalizing along a spanning tree, or by testing
whether the two-by-two matrix is scalar.

**Theorem.** Condition (1) holds if and only if some J
satisfying (2) has parameter transformation of
**infinite order**. Whenever this happens one can
choose a Z over k supported on J, of dimension one
at its vertices, with

    End(Z)=k,                Ext¹(Z,Z)=k,
    Hom(σᵐZ,Z)=Ext¹(σᵐZ,Z)=0            for all integers m≠0.             (3)

There is no search through dimension vectors in this
criterion.

For a nonscalar two-by-two matrix with distinct
eigenvalues over the algebraic closure, use the order
of their ratio. With one eigenvalue use the
characteristic, with infinite order in characteristic
zero. This follows by taking powers of a diagonal
or a Jordan matrix. In either infinite-order case
every periodic projective point is fixed, and the
field is infinite.

### Examples

* When there are no parallel arrows and σ just
  scales arrows, a closed walk with product of
  infinite order suffices. A shortest one is a
  cycle without chords. A repeated vertex would
  split the walk into two shorter ones and a chord
  would split the cycle into two shorter cycles.
  In either case their products multiply to the
  given product.
* Take 1→2→3 and 1→3. Add the composite to the
  direct arrow. The parameter moves by u↦u+1.
  This works in characteristic zero, although every
  diagonal multiplier is one.
* On three or more parallel arrows alone, no
  symmetry works. Even an infinite-order ratio
  on two of the arrows does not suffice. One can
  see this particular case from the Euler form
  alone. There is no nonzero nonnegative integral
  solution of x²+y²=mxy for m≥3, since m²−4
  lies strictly between (m−1)² and m².
* Take two copies of a Kronecker quiver and a
  symmetry exchanging them, with an infinite-order
  change of parameter after two steps. Disjoint
  copies work. If instead the two Kronecker pairs
  share just their source and the symmetry exchanges
  the sinks, condition (2) fails. There is no
  witness for this symmetry even though there is
  one for its square.

### Sufficiency

Choose a nonperiodic parameter on J with all arrow
values nonzero, possible by the preceding description.
For any nonzero m a return of σᵐZ would give a return
of θᵐZ. If the support has changed, (2) gives zero
Hom and Ext¹. Otherwise the representations are
nonisomorphic bricks of the same vector of ones
on J. They have all arrows nonzero except possibly
one on the transformed representation. Indeed a
vertex permutation only relabels the arrows and the
remaining operation is as in the three cases above,
since we can remove a quiver isomorphism first.
In the two-arrow case the pair is nonzero.

Along the common nonzero tree, the vertex scalars
of a map are determined by any one of them. A
nonzero map would be an isomorphism. Thus Hom
vanishes, and so does Ext¹ by the Euler form.
For Z itself the endomorphisms are just the common
scalars. This proves (3).

## 2. Counting the fixed classes

Use a finite field for this section. For each
pair of adjacent vertices choose an invertible
matrix A on the arrows between them, acting on
the column of representation matrices. For
reversal of the whole parallel class take A^{−t},
the inverse transpose. Write g for all these
changes together. They act on isomorphism classes.

**Counting lemma.** In every dimension vector d,
the numbers of indecomposable classes fixed by each
power g^m are unchanged by reversing any of the
parallel classes with the stated rule. The same
is true on all classes of representations.

For the untwisted count compare V. G. Kac,
[Root systems, representations of quivers and invariant
theory](https://math.mit.edu/~kac/not-easily-available/montecatini.pdf),
§1.13, especially the Burnside calculation with
R. Stanley and passage to indecomposables on
p. 90. We give the argument incorporating g.

Let G be the product of the base change groups
in dimension d, acting on the vector space of
all arrow matrices. A fixed isomorphism class
contributes exactly |G| pairs (h,X) with h∈G
and h g^m X=X. This is orbit-stabilizer, since
g commutes with G. All other classes contribute
zero. Thus we may count fixed vectors of h g^m
one h at a time and divide the sum by |G|.
On a reversed bundle of arrows the new space
is the dual of the old one by the sum of trace
pairings. Both the base change action and the
action g are contragredient. An invertible matrix
and its inverse transpose have fixed spaces of
the same dimension. This proves the assertion
for all classes, for every m at once.

To pass to indecomposables induct on total
dimension, retaining the counts for every power.
On each smaller vector the numbers of fixed
classes of the powers determine the numbers of
cycles of each length of the permutation g on
indecomposables. Indeed a cycle of length l
contributes l exactly at multiples of l. The
same holds for g^m. By Krull–Schmidt a fixed
decomposable is precisely a multiset of smaller
indecomposables with multiplicities constant
around each cycle of g^m. Its count is therefore
unchanged. Subtract to finish the proof.

### Allowing any reflection

Write

    q(d)=Σ_i d_i² − Σ_{a:i→j} d_i d_j,
    (d,e_i)=2d_i−Σ_{a incident with i} d_{other end},
    s_i d=d−(d,e_i)e_i.

Here e_i denotes the ith basis vector and ( , )
the polarization of q. Fix d≠0 with q(d)=0
and an indecomposable of that vector. Orient
the arrows so i is a sink, using the counting
lemma. The reflection functor gives a bijection
on indecomposable classes to vector s_i d for
the reflected orientation. Indeed the map from
the direct sum of incoming spaces to the sink
space is onto, or a vertex simple splits off.
The simple itself is excluded by q=0. Replace
the sink space by the kernel with its projections.
The reverse procedure uses the cokernel of the
combined outgoing map at the new source. These
are inverse operations off the corresponding
simple summands and preserve direct sums, and
q(s_i d)=q(d) by substitution. This is the
Bernstein–Gelfand–Ponomarev reflection, see also
H. Krause, [Representations of quivers via reflection
functors](https://arxiv.org/abs/0804.1428v2),
source lines 674–778.

The bijection intertwines g with the prescribed
change on the new arrows. In the incoming sum
changing one column of arrows by A means
precomposing the combined map by Aᵗ on its
multiplicity space. The new kernel is obtained
by applying A^{−t} on that space, which gives
exactly that change of the outgoing projections.
Consequently we can keep the orientation fixed,
apply **any** s_i to d, and retain both the number
of indecomposables and the number fixed by g,
by changing orientation back. Nonnegativity and
existence at the new vector follow at the same
time. The intermediate orientations for counting
need not be acyclic. All the spaces are finite,
and the kernel and cokernel argument at a sink
or source still applies.
## 3. What the count forces over any field

Let d be the dimension vector of a scalar brick
over some field. A scalar brick is a representation
with just scalar endomorphisms. Assume q(d)=0.
For **any** product of the simple reflections,
the resulting vector is nonzero, nonnegative
and has connected support. Indeed a scalar brick
with this initial dimension vector exists over
a finite field by the specialization below. Apply
§2 with the identity and use the connected support
of every indecomposable. The reflected vector need
not support a brick for the original orientation.

Take any such product reducing d to a vector
d′ which satisfies

    (d′,e_i)≤0                   for all i.

One can do this by reflecting at positive entries
of the pairing as long as there are any. Each
step decreases the sum of coordinates. Since
2q(d′)=Σ d′_i(d′,e_i)=0, all these pairings
on the support J are zero. At each i in J we have

    2d′_i = Σ_{j adjacent in J} m_{ij} d′_j,                             (4)

where m_{ij} is the arrow multiplicity. Thus J
is either a tree with single edges or exactly
a full cycle of §1. Indeed if there is an
undirected cycle, sum (4) along it. The two
neighbours around the cycle already account
for the entire sum, including a repeated
neighbour on a two-cycle. No additional arrow
can be incident there. Use connectedness.

**Restriction lemma.** On scalar bricks of vector
d the action on isomorphism classes of all linear
changes of parallel arrows factors through their
restriction to J modulo vertex scalings. In
particular it is trivial if J is a tree.

Over a finite field, take a change g whose
restriction to J is by vertex scalings. On
vector d′ it fixes every class since the
representation is zero outside J. By §2 the
number of fixed indecomposables and the total
number of indecomposables are preserved under
the same chain of reflections. They coincide
at d′ and hence at d. This works for all
indecomposables over the finite field.
On a tree every choice of nonzero edge scalars
is given by vertex scalings by starting at any
vertex and working outwards.

### The specialization used here

All that is needed is that a finite list of
polynomial equations and inequations over the
integers having a solution in a field has a
solution in some finite field. Here is an
elementary proof. Adjoin the coordinates and
inverses at the nonzero tests to the prime field.
The resulting field is finite over a rational
function field in finitely many variables over
the prime field, by taking a transcendence basis.
Use a vector space basis beginning with 1.
Record the multiplication table, the coordinates
including the inverses, and the identities for
a commutative associative algebra with unit and
the required equations. Clear the finitely many
denominators of these rational functions. In
characteristic zero first reduce modulo a prime
which does not make any denominator identically
zero. Over a large enough finite extension
specialize the variables avoiding these zeros,
by polynomial interpolation. This gives a nonzero
finite commutative algebra with the specified
identities. Take a residue field. The inverse
identities keep all inequations valid.

The existence of a scalar brick is such a rank
condition by the usual linear equations for
endomorphisms. So too is a failure of the
restriction lemma. Include the invertible arrow
changes and the vertex scalars on J among the
variables. For a scalar brick B the isomorphism
condition with gB reduces to linear equations
for a map. If the dimension of this map space
differs from one, the objects are not isomorphic.
If it is one, test singularity of a generator
on the direct sum of the vertex spaces. Ranks
and a choice of generator are finite polynomial
conditions. A counterexample would therefore
give one over a finite field, a contradiction.

## 4. Allowing longer paths in place of arrows

Keep d,d′,J as in §3. The restriction lemma
holds for **all** substitutions fixing the vertices.
Here the restriction is the substitution on the
full subquiver J modulo vertex scalings. Indeed
restriction is a group homomorphism, since paths
visiting other vertices still do so after
substitution. We must show that its kernel acts
trivially.

We may extend scalars to the algebraic closure.
A scalar brick stays a scalar brick. If it becomes
isomorphic to a given twist, the original space of
maps to the twist is a line by base change and any
nonzero member is invertible after base change,
hence before it.

By §3 we may first divide out the whole linear
part of a substitution in the kernel. The result
is the identity in length one and restricts to
the identity on J. It is a product of changes

    a ↦ a+c p,                  all other arrows unchanged,            (5)

where p is a path of length at least two with the
same endpoints as a and the arrows in a,p are
not all on J. To see this remove the coefficients
in increasing order of path length. Each removal
is invertible by acyclicity, and all new terms
have greater length. No term supported on J is
introduced in the restriction.

For an arrow in a,p outside J, scale just that
arrow by a nonidentity scalar. By §3 this fixes
every scalar brick of vector d. Conjugating (5)
by this scaling multiplies c by some λ≠1, since
each arrow in the path occurs once and a does
not occur there. Thus on isoclasses the changes
with parameters c and λc agree for every c.
By the additive law of (5) the changes with
parameters (λ−1)c are trivial. These exhaust
all parameters. This proves the assertion. In
particular any finite order on J modulo vertex
scalings bounds every orbit in dimension d by
the same order on the scalar bricks.

## 5. Reducing several vectors together

We need to account for (2). Here is a useful
slightly more general observation. Let Π be a
finite group of permutations preserving the
oriented graph with multiplicities. Suppose the
Π-orbit of a scalar brick vector d satisfies

    ⟨u,v⟩=0              for all u,v in the orbit,                       (6)

where ⟨u,v⟩=Σ u_i v_i−Σ_{a:i→j}u_i v_j.
Every vector in the orbit supports a scalar
brick by relabelling. Put D equal to the sum
of the orbit vectors. Its square is zero.

If (D,e_i)>0, apply s_j simultaneously at all
j in the orbit of i. There are no edges within
this orbit. Indeed an arrow from a vertex to
a translate would, by iteration, give a directed
cycle. Thus the reflections commute and their
product commutes with Π. The sum of the entries
of D decreases strictly. Each individual vector
remains nonnegative with connected support by §3,
even at reflections which increase its size.
Repeat. The symmetric pairings remain zero and
the final D satisfies (4) on each component of
its support.

On such a component the quadratic form satisfies

    q(v) = ½ Σ_{edges i,j} D_i D_j (v_i/D_i−v_j/D_j)²,

for v supported there, counting multiplicities.
This is an identity of rational numbers by (4).
In particular every reduced vector in the orbit,
having square zero and connected support, is
proportional to D on one whole component and
zero elsewhere. The reduced vector d′ from d
therefore satisfies the hypotheses of §§3–4
on that component J. Different translates of J
are disjoint with no arrow between them.

## 6. Necessity

Suppose (1) holds. We recall the short argument
giving the needed scalar brick, as in [the wide
subcategory argument](2026-12-25-150237-recovering-the-moving-bricks-from-a-hereditary-category.md#1-late-vanishing-determines-a-length-category).
Extend scalars to an algebraic closure, using the
arrow description of σ after factoring out the
vertex permutation. Vanishing survives by the
quiver presentation.

Write U ⟂ V if Hom and Ext¹ from U to V vanish.
Close all integer translates of Z under sums,
kernels, cokernels and extensions. In the resulting
full subcategory any U,V satisfy

    σᵐ U ⟂ V             for all sufficiently large m.                   (7)

Indeed the assertion holds on the translates and
the perpendicular classes are closed under these
operations in either variable by heredity. For
example the image of a map between objects
perpendicular on the right to a fixed object
receives zero Hom by inclusion and zero Ext¹
as a quotient. Use the two short exact sequences
for the kernel and cokernel. For eventual vanishing
take the maximum of finitely many bounds, closing
first in one variable and then in the other.

This is a nonzero abelian subcategory of finite
length, so choose a simple object B in it.
It is a scalar brick over the algebraically
closed field. Applying (7) to translates and
taking large multiples of b gives (6) for its
dimension vector d with Π generated by π. Also
the θ-orbit of B is infinite by (7).

Reduce as in §5. By §4, finite order of the
restriction of θ to J modulo vertex scalings
would give a finite orbit of B. A tree is
therefore impossible and the full cycle J has
the required infinite order by §1. Its translates
are separated by §5. Together with the elementary
sufficiency proof this proves the theorem over k.
## 7. What the test constructs for the conjectures

Use the algebra R whose modules are representations
U of Q with

    d:σU→U,                 d σ(d)=0.

The [classification of syzygies for one
differential](2026-12-25-151939-one-twisted-differential-also-on-a-hereditary-subcategory.md#3-every-high-syzygy-in-the-hereditary-case)
shows that R violates generalized ARC exactly
when (1) holds, and R satisfies ordinary ARC.
The same existence test works in the hereditary
[construction with one extra sink](2026-12-25-135029-two-syzygies-on-a-hereditary-category-and-all-the-modules-they-give.md#1-one-extra-sink-removes-the-orientation-issue).
The new point is that we know exactly which
subquivers and which arrow changes to use.

For an ordinary ARC counterexample over a further
algebra, take the Z of §1 with d=0 and call this
R-module M. The [resolution for the differential](2026-12-25-151939-one-twisted-differential-also-on-a-hereditary-subcategory.md#2-both-tests-from-one-projective-resolution)
and (3) give

    [M,M]=k in degrees zero and one only,      Ext^{>1}(M,R)=0.

Here brackets mean all Ext. Each row of maps
Extⁱ(M,P_•) for a projective resolution of M is
exact by the reverse test in the same proof,
since [Z,σᵐZ]=0 for m>0. Choose any vertex of J
for the required line. Use the [three quiver
diagrams](../../auslander-reiten-counterexample/notes/2026-12-25-181147-three-quiver-diagrams-and-one-nonsplit-extension.md#2-drawing-the-algebra-and-its-two-modules)
on M, with their [exact row version](../../auslander-reiten-counterexample/notes/2026-12-25-181147-three-quiver-diagrams-and-one-nonsplit-extension.md#7-one-differential-arbitrary-regular-bound-and-the-exact-row).
Their extension of Ω⁸X by Ω⁵Y is nonprojective
with all positive self and regular Ext zero.

One can also discard the rest of Q at this point.
For example in characteristic zero, if one is free
to specify the symmetry, choose **any** full cycle,
multiply one of its arrows by 2 and leave all
other arrows unchanged. This works also over any
field with an infinite-order unit in place of 2.
Conversely if there are no full cycles no exact
k-linear symmetry of this entire hereditary
category can satisfy (1). This last assertion
leaves open the use of a symmetry on a subcategory,
as in the [corner construction](2026-12-25-151939-one-twisted-differential-also-on-a-hereditary-subcategory.md#4-how-to-expose-a-corner-in-any-hereditary-ambient-category).
All repository results invoked here have status
proved/agent.

## 8. Descent when the hereditary category splits

Let C be a finite-dimensional hereditary k-algebra
such that over a finite Galois extension L/k it is
Morita equivalent to LQ. Let σ be k-linear exact
and invertible on C-mod. Transport its extension
to LQ, and let Π be the permutation group on
vertices generated by π and the Galois action.
Use the same b,θ over L as in §1. Then (1) over
k holds exactly when there is a full cycle J
with the indicated infinite order over L and
with (2) for **Π**. Here we do not assert descent
of a thin brick as a brick.

Here are the details. An exact equivalence is
tensor by its value on the regular module with
the action of right multiplications, by taking
presentations. Its inverse tensor identities
extend to L. Thus the Galois action on the split
category commutes with σ up to natural isomorphism.
It is semilinear, so respects the arrow counts
and after a permutation and field change is again
given by substitutions as in §1. These assertions
can also be checked on the chosen projectives.
All permutation actions and their representatives
extend to the algebraic closure, using any field
extensions of the Galois automorphisms.

If (1) holds, the representation obtained from
Z over the algebraic closure is preserved up to
isomorphism by these semilinear operations. Thus
the full subcategory used in §6 is preserved as
well. The translates of its scalar brick under
all these operations still satisfy (7) with one
another. This proves (6) for Π and the necessity
argument is unchanged.

Conversely choose the thin B over L from §1 and
transport back along Morita equivalence. Take Z
to be its restriction to k. Extending Z to L
gives the sum of the Galois conjugates of B by
the decomposition of L⊗ₖL into the copies of L
indexed by the Galois group. For any two such
conjugates and any residue of m modulo b, either
the supports in a comparison from the σᵐ-translate
are separated or they coincide. In the second
case the source has infinite θ-orbit by commutation
and the original choice, so equality with the
target can occur at most once in the residue.
On coincident supports all other comparisons
are zero in Hom and Ext¹ by the tree calculation
in §1. Indeed the only possible vanishing arrow
on a longer cycle is the unique one with a
longer path in its place. On a double edge both
pairs are nonzero. Thus (1) holds over L and hence
over k by applying scalar extension to projective
resolutions.

For ordinary ARC over an algebra over k one may
also perform §7 over L and regard that algebra
as a finite-dimensional k-algebra. Its modules
and projectives are the same and the vanishing
tests are unchanged.
