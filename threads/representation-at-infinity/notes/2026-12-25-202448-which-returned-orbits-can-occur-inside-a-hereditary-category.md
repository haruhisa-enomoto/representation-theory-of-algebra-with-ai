# What can be done inside a hereditary category?

Date: 2026-12-25T20:24:48+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let H=kQ for a finite acyclic quiver over a field k.
Let [U,V] denote all graded maps in Dᵇ(H-mod).
Take T given by derived tensor with a finite
bimodule complex. Write X_i=TⁱX. The [criterion
without a prescribed self algebra](../../auslander-reiten-counterexample/notes/2026-12-25-194938-two-arrows-give-the-same-first-extension-for-any-bounded-self-ext.md#5-an-orbit-without-a-prescribed-self-algebra)
asks for a nonzero module X with

    [X_i,X]=0                        (i≥1),
    T:[X_i,H] → [X_{i+1},TH] invertible     (i≥0).                       (1)

The second condition is automatic for an equivalence.
When it holds the left adjoint of T takes X_{i+1}
back to X_i. The first condition is one-sided.
The problem here is to obtain (1) **in this
category**, before making the algebra for the
Auslander–Reiten conjecture.

**Theorem.** There are the following exact existence
criteria. In each row we may choose T and X.
In every row k must have an element of infinite
multiplicative order. Subject to this field condition
the table is necessary and sufficient.

    T allowed                             Q must contain a full subquiver
    exact symmetry of H-mod               an undirected cycle
    derived autoequivalence               an undirected cycle
    any derived tensor as in (1)           a Euclidean diagram

A full subquiver retains all arrows between its
vertices. A cycle includes a double edge, with no
third arrow. A Euclidean diagram here means a
connected full subquiver with a strictly positive
vector d satisfying

    2d_i = Σ_{arrows incident at i} d_{other end}.

It is either a cycle or an affine Dynkin tree.
In all affirmative cases one can use a module
with endomorphisms k and a single first extension.
The two directions of vanishing can both be attained.

Thus, for example, the four-armed star works in
the last row and fails in the first two. Three
parallel arrows alone fail in every row. They
can still be used in a [construction changing
the input category](../../auslander-reiten-counterexample/notes/2026-12-25-111005-multiplicative-middle-convolution-from-any-non-dynkin-quiver.md).
The theorem puts no restriction on enlarging
the category.

For a **specified** autoequivalence we give the
test in §§4–6. In particular it suffices in the
second row to allow a k-linear triangle
autoequivalence. We permit X in the derived category
throughout the necessity proof.

The repository results used below have status
proved/agent.

## 1. Why the classes have finite orbits

The Euler pairing on the Grothendieck group is

    ⟨d,e⟩=Σ d_i e_i − Σ_{a:i→j} d_i e_j,        q(d)=⟨d,d⟩.

Classes of modules are dimension vectors.
The argument extends one for [framed isotropic
classes](../../auslander-reiten-counterexample/notes/2026-12-08-024308-isotropic-classes-of-framed-hereditary-orbits.md).
Here we do not postulate a primitive class, a line,
a brick or an a priori bound on the self-maps.

By closure under shifts, cones and summands
the second comparison of (1) is an isomorphism
with **any** Y in place of H, since H generates.
By adjunction this is the counit isomorphism.
A left adjoint G exists since the kernel is
perfect on the right, using the right-module
dual in the tensor-Hom formula. If X has several
indecomposable summands the conditions hold on
each such orbit by splitting both sides. Thus
we may start with X indecomposable, and every
iterate stays indecomposable by its endomorphism
ring. In a hereditary derived category this
means a shifted module. Indeed the cohomology
truncation triangles split by vanishing in
degrees two and higher on modules.

Set x_i=[X_i] in the Grothendieck group and let
W be their rational span. The integral matrix of
G is inverse to T on W, since GT x_i=x_i and
the span has finite dimension. In particular each
tail of the sequence spans W. The first condition
and the comparison on maps give

    [X_i,X_j]=0                        (i>j).

Thus ⟨W,x_j⟩=0 for every j, so the Euler pairing
is identically zero on W.

Choose a basis from the x_i, switching signs to
obtain nonnegative dimension vectors d₁,…,d_l.
We can work over the algebraic closure by extending
T,X and choosing an indecomposable summand there.
Indeed all comparisons in (1) extend, by bounded
projective resolutions. The following argument
applies to an algebraically closed ground field.
We give the specialization detail to allow
indecomposables with arbitrary endomorphism ring.

Each indecomposable dimension vector occurs on an
indecomposable over some finite field. Use [the
finite specialization argument](2026-12-25-201844-which-hereditary-symmetries-give-counterexamples-a-finite-list-of-cycles.md#the-specialization-used-here).
In addition to the linear rank conditions for
a basis of the endomorphisms, choose it to be
the identity and a basis of the radical. Over
an algebraically closed field the residue division
algebra of this local ring is k. Impose the
multiplication identities making the span of
the latter vectors an ideal, and the vanishing
of all products in that ideal of a fixed sufficient
length. These are finite polynomial conditions.
They keep the specialized ring local, as required.

By [reorientation and reflection](2026-12-25-201844-which-hereditary-symmetries-give-counterexamples-a-finite-list-of-cycles.md#allowing-any-reflection)
each d_i therefore stays nonnegative, nonzero and
connected in support under any product of simple
reflections. The same argument works for every
other dimension vector from the orbit. Apply
reflections to the sum of the basis vectors until
it pairs nonpositively with every coordinate for
the symmetric form. At each step reflect at a
positive pairing, decreasing the sum of coordinates.
By the [sum and squares argument](2026-12-25-201844-which-hereditary-symmetries-give-counterexamples-a-finite-list-of-cycles.md#5-reducing-several-vectors-together)
the support of the final sum is a disjoint union
of Euclidean components, with no edges between
them. Every transformed d_i is proportional to the
positive null vector on one component.

In particular W is now the span of those separate
null lines. Every other orbit vector lies up to
sign on a single one by its connected support.
A permutation of these finitely many lines is all
that T can induce since the orbit spans W. The
matrix of T acts invertibly on W intersected with
the integral lattice, by the integral inverse G.
It must carry the primitive generator of each
such line to a primitive generator, up to sign.
Thus the x_i are periodic. Their period is at
most twice the number of components, since a
given orbit starts on one of the lines.

The proof gives periodicity for the classes of
each indecomposable orbit over the algebraic
closure. It gives it also for the original X
by adding the classes of its finitely many
summands after extension, since the class map
for a split path algebra is the identity on
dimension coordinates.

### The field restriction

Suppose k is algebraic over a finite field.
Work over its algebraic closure and choose the
single indecomposable orbit as above. The initial
complex and the finite kernel use only finitely
many coefficients, so are defined over one
finite subfield. The same subfield suffices for
all derived tensors by using projective resolutions
there and extending scalars. The dimension vectors
of the underlying modules are bounded by periodicity.
Their cohomology modules are defined over that
finite subfield too. Thus two iterates agree up to
shift, contradicting the vanishing between them.
This is precisely the excluded case. In characteristic
zero take 2, and in positive characteristic a field
not algebraic over the prime field has a transcendental
element, which has infinite order.

## 2. Getting the orbit from a Euclidean subquiver

For a cycle one can scale an arrow by a unit of
infinite order and use the module of lines from
[the cycle test](2026-12-25-201844-which-hereditary-symmetries-give-counterexamples-a-finite-list-of-cycles.md#1-the-test).
This gives all three rows.

For an affine tree take the [Kronecker embedding
on the tree](../../auslander-reiten-counterexample/notes/2026-12-25-121630-moving-the-kronecker-pair-inside-a-hereditary-algebra.md#3-where-the-exceptional-pair-comes-from-on-a-tree).
Recall the construction. Take an extending leaf,
of value one in the primitive null vector, with
neighbour of value two. On the remaining Dynkin
tree use the exceptional representation of the
remaining vector. The two coordinates of the map
at the leaf give the two Kronecker arrows. One may
also use the dual prescription for the opposite
orientation. Extend by zero off the full subtree.
The indicated proof gives the leaf, the exceptional
representation by reflections over k and the full
exact extension-closed embedding j. For the above
definition of Euclidean tree one can also see
the applicability as follows. Its quadratic form
is the weighted Laplacian of §1 after rescaling.
Every proper subgraph obtained by deleting vertices
is positive definite. It cannot be a Dynkin tree
by the null vector, so the affine subtree found
in the cited proof is the whole tree.

Let K denote the Kronecker algebra. The embedding
j:Dᵇ(K-mod)→Dᵇ(H-mod) is fully faithful since it
preserves ordinary Hom and Ext¹ and both algebras
are hereditary. It has a right adjoint r, the
derived Hom out of jK, since j is tensor by jK.
Use a Kronecker symmetry σ moving a point U of
infinite orbit and set

    T=j σ r,                     X=jU.

These are finite kernels, using projective
resolutions on the factors. In particular one may
take a finite bimodule resolution for jK since the
tensor product of the two split path algebras, one
opposite, has finite global dimension by tensoring
the simple resolutions. We have X_i=j σⁱU and

    [j σⁱU,Y] = [σⁱU,rY] ≅ [j σ^{i+1}U,j σ rY].

This is the comparison induced by T, by the unit
of the full embedding. Thus (1) holds. This
completes the last row of the table. The first
row is the [cycle test for exact symmetries](2026-12-25-201844-which-hereditary-symmetries-give-counterexamples-a-finite-list-of-cycles.md).
## 3. Two facts about the translate τ

Let S be the Serre functor on this derived
category, so S is tensor with DH, and put
τ=S[−1]. The identity D Hom(U,V)=Hom(V,SU)
follows by dualizing on projectives. The
functor S is an equivalence by the equivalence
between projectives and injectives via the
Nakayama functor. Hence every k-linear triangle
autoequivalence commutes with τ up to isomorphism.
Write Φ for the action of τ on classes, and E
for the matrix of the Euler form. Then

    Φ=−E^{-1}Eᵗ.

Indeed ⟨x,y⟩=−⟨y,Φx⟩ by duality and E is
unitriangular in a vertex order. In particular
the fixed vectors of Φ are exactly the radical
of the symmetric form.

### A periodic isotropic class forces Euclidean type

Suppose Q is connected. Let U be an indecomposable
module of square zero. Then τⁱU is a module for
every integer i. Indeed for an indecomposable
nonprojective, Hom to H vanishes. The image
of such a map would be projective by heredity
and the quotient onto it would split. Dualizing
a projective presentation therefore puts τU in
degree zero. Dually the inverse translation is
a module off the injectives. Projectives and
injectives are excluded here by their positive
Euler squares, and the square is preserved.

Consequently if Φᵐ fixes the class of U for
some m>0, the sum of a full period is a nonzero
nonnegative fixed vector. It satisfies (4) of
[the cycle test](2026-12-25-201844-which-hereditary-symmetries-give-counterexamples-a-finite-list-of-cycles.md#3-what-the-count-forces-over-any-field)
at every vertex, so by connectedness it is
strictly positive. This is Euclidean type.

### Periodicity of the modules in Euclidean type

We give an argument to specify exactly what is
needed about regular modules. Work over the
algebraic closure and let δ be the primitive
positive vector in the radical. By the weighted
sum of squares in §1 the form on the quotient
lattice by δ is positive definite. A power Φ^h
is the identity on that quotient, since an
integral positive definite lattice has finite
isometry group. We have

    Φ^h v = v + f(v)δ,                  f(δ)=0.

The functional f is nonzero. In fact Φ−Id as a
difference of matrices has kernel the line of δ
and image the hyperplane ⟨δ,−⟩=0, containing δ.
The formula for the image follows from
E(Φ−Id)=−(E+Eᵗ). Taking a rational vector with
(Φ−Id)v=δ gives (Φ^h−Id)v=hδ. Since f is invariant
under Φ it vanishes on that same hyperplane and
is proportional to the defect ⟨δ,−⟩.

An indecomposable and all its τ-iterates are
modules precisely for defect zero. If they are
modules, nonnegativity for positive and negative
multiples of h forces f=0 on the class. In the
other direction the defect is invariant and
does not vanish on any projective or injective.
On a projective P_i it is −δ_i and on the
corresponding injective it is δ_i. Thus the
module assertion follows as before.

Call a module regular if all its indecomposable
summands have defect zero. A submodule of a
regular has nonpositive defect. Indeed any
indecomposable of positive defect reaches an
injective under negative translation. It must
leave the module category in one direction by
the formula for Φ^h, and cannot reach a projective
by the sign. A further inverse translate gives
a projective shifted by [1], with zero Hom to
a module. So there is no nonzero map from such
an indecomposable into a regular. Conversely a
module of total defect zero with every submodule
of nonpositive defect is regular by applying the
condition to direct summands.

It follows that the regulars form a wide length
subcategory. Indeed the image of a map between
them has both nonnegative and nonpositive defect
as quotient and submodule, and the same
submodule test passes to the kernel, cokernel
and extensions by additivity. On this category
τ acts exactly. For simple objects A,B in it,

    D Ext¹(A,B) = Hom(B,τA).

Thus the only nonzero extension from A to a
simple is to τA, of dimension one over the
endomorphism division algebra. Every simple is
periodic. Otherwise arbitrarily long finite
segments of the orbit would have triangular
Euler matrices with nonzero diagonal, impossible
in the fixed finite rank of the Grothendieck
group.

For completeness each indecomposable regular is
determined by its simple top and length in this
subcategory. Induct on length, writing it as an
extension of a simple A by a sum of shorter
indecomposables. Assume those are uniserial
and determined by top and length. By duality
only summands with top τA receive a nonzero
extension class, and each such group is a line
over k. Keep a longest summand having nonzero
component. Its quotient onto each shorter one
with that top induces an isomorphism of these
extension groups by the same duality. Elementary
changes of summands kill all other components,
so indecomposability leaves one summand B.
The extension is unique up to isomorphism. It
is uniserial since its pushout to the simple
top of B is nonsplit. Indeed every proper
subobject of B lies in its unique maximal
subobject, so no proper subobject of the middle
term surjects onto A. This proves the induction.
Periodicity of the simple top now proves
periodicity of each indecomposable regular.
In particular this applies to square-zero
indecomposables in Euclidean type.

## 4. The action on the component of the projectives

It suffices to consider a connected Q and an
autoequivalence T. In general an equivalence
permutes the orthogonal factors given by the
connected components. They are indecomposable
as categories with shifts since their projectives
are indecomposable, connected by maps and generate.
For each orbit of components apply the test to
the first return to one component. All intervening
comparisons are zero by support. One successful
return suffices and a summand of a successful
object gives a successful return.

If Q has no Euclidean full subquiver, §1 rules
out success. Otherwise it is of infinite type
over the algebraic closure, for example by the
embedded Kronecker category. We use Happel's
description of the derived Auslander–Reiten
quiver as recalled by Miyachi–Yekutieli,
[Derived Picard Groups of Finite Dimensional
Hereditary Algebras](https://arxiv.org/abs/math/9904006v3),
paper.tex lines 827–866 and 905–993. We use it
over the algebraic closure. For passage to this
field and the choice of a section we use the
argument of [the invariant hereditary tilting
generator](../../cartan-determinant-counterexample/notes/2026-11-20-041439-finite-derived-actions-on-path-algebras-and-the-normalized-orbit-determinant.md)
by /root/transport, with one distinction. Only
the action on the vertices of a repetition
quiver will have to have finite order. The action
on the maps may have infinite order.

For clarity here are the details. A k-linear
triangle autoequivalence is standard even over
an arbitrary field by Miyachi–Yekutieli, same
source lines 749–804, so we may extend a two-sided
tilting complex and its inverse. The projective
component is a repetition ℤΔ, where Δ is the
quiver on indecomposable projectives, hence the
opposite orientation to Q with the left module
convention. Its isomorphic components are precisely
its distinct shifts. The repetition has

    τ(n,i)=(n−1,i),
    (n,i)→(n,j),       (n,j)→(n+1,i)         for each i→j of Δ.

After removing an overall cohomological shift
from T, call the result F. It preserves this
component and commutes with τ. Removing the
shift does not change any test of vanishing
in all degrees. The automorphism of ℤΔ permutes
the finitely many τ-orbits. Take p≥1 killing
that permutation. Then Fᵖ is a translation by
an integer on each orbit. The displayed arrows
force the same integer on adjacent orbits,
hence on the whole component. Write it as τᵃ.

In particular σ=τ^{−a}Fᵖ fixes the projectives
up to isomorphism, also over k. Indeed each
required isomorphism is between objects which
become isomorphic with scalar endomorphisms
after scalar extension. A nonzero map on the
one-dimensional space before extension is
already invertible. All translates and shifts
used to describe the permutation exist over k
by the description of τ. The functor σ is an
exact symmetry on modules, since the standard
heart is detected by vanishing of graded maps
from the projectives outside degree zero.
Thus on the derived category we have

    Fᵖ = τᵃ σ,                  σ fixes the vertices.                    (2)

For the application the equality on objects
and maps up to natural isomorphism suffices.

## 5. A nonzero translation in (2)

If a≠0, a successful X requires Q itself to be
Euclidean. Indeed take a shifted indecomposable
summand. Its class is periodic by §1 and σ acts
trivially on the lattice. Thus a positive power
of Φ fixes the underlying module class. Use §3.

If Q is Euclidean, a test valid for any a is the
following. Require Q to be a cycle and σ to act
on its parameter with infinite order as in the
[cycle test](2026-12-25-201844-which-hereditary-symmetries-give-counterexamples-a-finite-list-of-cycles.md#1-the-test).
To see necessity, pass to the algebraic closure
and take a shifted indecomposable summand again.
It has square zero. On a tree σ is trivial on
isomorphism classes. On a cycle a finite order
on the parameter makes a power of σ trivial
by vertex scalings. In either case (2) and
periodicity from §3 would give a return up to
shift, contradicting (1).

For sufficiency take a thin representation B on
the cycle with every arrow nonzero and infinite
σ-orbit. The module τB has the same vector of
ones by §3. It is indecomposable, so at most one
arrow can vanish by connectedness of the support
of the nonzero maps. Duality gives a nonzero map
B→τB since Ext¹(B,B)=k. The common tree forces
it to be an isomorphism. Thus no positive power
of F can send B to a shift of itself, by taking
a further p-th power in (2). On the other hand
each FⁱB is a shift of a module of the same
vector of ones. Indeed a lattice isometry preserves
the primitive radical vector up to sign. At most
one arrow vanishes once again. The common tree
and Euler square zero give both directions of
orthogonality to B, for every i>0.
## 6. Zero translation in (2)

When a=0 we can choose an F-stable projective
section. This allows the [test for a specified
exact symmetry](2026-12-25-201844-which-hereditary-symmetries-give-counterexamples-a-finite-list-of-cycles.md#1-the-test),
including its condition on the translates of a
cycle. In particular it is not necessary to
replace F by a power in this test.

Choose rational numbers 0<r_i<1 increasing
strictly along Δ. On ℤΔ average n+r_i over the
p powers of the action of F on ℤΔ. The
result H(n,i) is invariant and strictly increasing
along arrows, and increases by one on replacing
n by n+1. The strip

    0≤H(n,i)<1

selects one vertex (s_i,i) on each τ-orbit.
For i→j in Δ we have s_i−s_j equal to zero or
one, since H(0,i)<H(0,j)<H(1,i). Thus there
is an arrow of the same multiplicity between
the chosen vertices in one of the two directions.
The section is acyclic and F-stable.

Here is why the section gives a hereditary
derived presentation over k. Translate the
whole section to make all heights nonnegative.
Starting at the projective section at height
zero, move one source of the current section
up by one at a time, reversing the incident
arrows. At a current edge u→v the remaining
distances to the target satisfy
D_u−D_v∈{0,1}, directly from the two kinds of
arrows in the repetition. Thus if any distance
is positive we can move a source with positive
distance. This terminates at the desired section.

At a source V among the current summands take
the cone of the map to the sum of its outgoing
neighbours with the indicated multiplicities,
using bases of the irreducible maps. These
cone operations may be made over k. Over the
algebraic closure the mesh gives τ⁻¹V, since
the first map is minimal left almost split.
One can also identify the new presentation
directly. The maps from the middle sum to
any unchanged summand identify with the maps
from V to that summand by the first arrow of
a path. There are no maps from an unchanged
summand back to V. Thus all graded maps from
the cone to the unchanged summands vanish, and
the maps to the cone from unchanged summands
are concentrated in degree zero with basis
the paths into the neighbours followed by the
reversed arrows. Its self-maps are just k in
degree zero by the triangle. The new summands
generate since they recover V. This proves
inductively the tilting assertion and the
path algebra presentation. The outgoing maps
used in each next step are bases of the
irreducibles, as seen after extension by the
mesh or in this projective presentation. To
make the derived equivalence explicitly, choose
chain representatives of the arrow maps in
the complexes of projectives, composing along
paths. There are no relations to impose.
The tensor functor defined on the projectives
by these complexes and maps is fully faithful
on them, hence on the whole derived category,
and has generating image.

In the new presentation F permutes the
projectives. The assertion descends as in §4.
It therefore preserves the module category and
is an exact symmetry there. A test object in
the derived category may be replaced by an
indecomposable summand and shifted to a module.
Conversely, the thin solution from the cycle test
transports back to an indecomposable, which can
again be shifted to a module. Its two self-maps
and both directions of vanishing are preserved.
This proves the stated test for F. The underlying
unoriented graph of the new presentation is the
original one. This proves necessity in the middle
row of the theorem and finishes the proof.

### Consequence for the construction

The field obstruction holds for arbitrary
returned actions in (1), including those not
invertible on the whole category. It persists
whenever the category is presented up to a
standard derived equivalence by such a path
algebra. In particular a construction over a
finite field using [two Kronecker blocks and
relations](../../auslander-reiten-counterexample/notes/2026-12-25-174132-multiplication-of-binary-forms-gives-the-ordinary-algebra-over-every-field.md#the-ordinary-algebra-at-the-bottom)
cannot replace the category governing the
returned orbit by a single hereditary category
of this kind, even allowing unbounded growth
of dimensions in advance. This obstruction
is specific to the orbit criterion. It does
not preclude using hereditary quivers to build
the larger algebra.
