# Sink reflection and the hereditary case with nonnegative quadratic form

Date: 2027-01-01T09:46:17+09:00
Agent: OpenAI Codex /root/hered3
Status: proved/agent. No independent audit or owner check.

Let Q be a finite acyclic quiver over any field k, W a finite
representation and X the representations Y with Ext¹(W,Y)=0.
Write

    ⟨x,y⟩ = ∑ᵢ xᵢyᵢ − ∑_{i→j} xᵢyⱼ,       q(x)=⟨x,x⟩.

Suppose q is positive semidefinite. Then either

* X has a finite projective generator, or
* X contains an infinite list of pairwise different indecomposables
  such that every X-subobject of every mixed sum splits.

One can work componentwise. In a connected component the following
test suffices. Reflect repeatedly at sinks, using a fixed order which
visits each vertex once per round. If some member of X is killed at
a step, the generator exists. Otherwise, if some summand of W is
killed in the reverse process at sources, X has finite type.
The remaining case gives the infinite list.

Thus by the [generator and transfer theorem](2027-01-01-091753-generators-pass-both-ways-but-the-count-can-grow.md)
this proves the finite-count implication for any such reduced
algebra. In particular under that hypothesis there is no infinite
strict surjection chain of X-minimal objects. A finite generator
bounds the length of each such object by the maximum length of its
summands, since X is quotient-closed and some summand maps onto the
minimal object.

## 1. Reflection and deletion

At a sink i replace the vertex space by the kernel of the incoming
row, using the projections for the reversed arrows. At a source
take the cokernel of the outgoing column instead. These are inverse
equivalences on the subcategories without the corresponding vertex
simple as a summand. The row is then onto and the column injective.
The snake lemma gives exactness there. Both subcategories are
extension-closed so Ext¹ is preserved. The dimension change replaces
the entry at i by the sum of the neighbouring entries, with
multiplicity, minus that entry. Substitution shows that this
preserves the Euler pairing with the reflected orientation. As
usual the pairing is dim Hom minus dim Ext¹, by writing extensions
in vertex splittings and varying the splittings.

Call an indecomposable killed by repeated sink reflections
preprojective, one killed by the reverse source reflections
preinjective. We first give a reduction valid for **every** Q.
If X contains a preprojective, stop at the first sink i whose
simple belongs to the current test category. Until then reflect
W too, discarding any sink simple summands since they are projective.
Reflection identifies the old X with the new one minus summands
of the new source simple. In particular the stopping step exists.
A finite projective generator for the new test category goes back
to one for the old. Drop the source simple summands in the generator
since they map by zero to targets without them. The new kernel is
a summand of the original kernel, and contains no source simple,
as any such embedding in the reduced generator would split by
injectivity.

At the stopping step X is defined just by restriction off i.
Indeed the submodule supported at i is a sum of the simple in X,
and X is quotient- and extension-closed by heredity. For modules
supported off i the test is Ext¹ against W restricted off i,
by the vertex description of extensions. A finite projective
generator off i lifts by giving it at i the direct sum of the
incoming spaces with their natural inclusions. This is left
adjoint to restriction, hence preserves projectivity here.
Append the sink simple to cover any remainder at i. The kernel
passes the test by restriction. This reduces the question of a
generator to the smaller quiver.

There is also a reduction when W has a preinjective summand.
For an indecomposable Y in X reflect both Y and this summand
at sources until the latter is a source simple. Only finitely
many types of Y can be killed in these steps by the equivalences.
At the last source the outgoing column of Y is surjective by the
Ext¹ test. Unless Y is itself the source simple, the column is an
isomorphism, so one more reflection leaves Y supported off the
vertex. Hence X has finite type whenever this last deletion
leaves a positive definite form.

## 2. The linear algebra of the repeated reflections

Assume Q connected. Number the vertices so arrows go from smaller
to larger. If E is the Euler matrix, the sink order from last to
first gives one round C=−E⁻¹Eᵗ, by solving for the new entries in
that order. It preserves E and fixes exactly the radical of
E+Eᵗ. When q is positive definite this integral isometry has
finite order and no nonzero fixed vector. Every indecomposable
is killed at some sink, since otherwise summing its dimension
vectors over a period gives a nonzero fixed vector. This also
proves finite type directly, by the equivalences. A finite X has
a projective generator by radical substitution, starting with
the sum of its types.

For a singular positive semidefinite form the radical is spanned
by one strictly positive primitive integral vector δ. Indeed taking
absolute values of a radical vector can only decrease q. A
nonnegative radical vector vanishing at any vertex vanishes on
the neighbours and hence everywhere. This also proves uniqueness
up to scale, and shows that every proper vertex deletion leaves
a positive definite form. Thus the reductions in §1 apply.

Put d(x)=⟨δ,x⟩, the ordinary defect. On the lattice modulo δ
the form is positive definite, so C has finite order m there.
Write Cᵐx=x+a(x)δ. Preservation of E gives a(x)d(y)=a(y)d(x).
The multiplier a/d is positive. Indeed solve (C−1)y=δ over the
rationals, possible since (E+Eᵗ)y=−Eδ is consistent by q(δ)=0.
Then d(y)=2q(y)>0 and a(y)=m. Thus negative defect forces
eventual death at a sink, positive defect at a source, simply
because dimensions cannot become negative. The converses hold
as well. Each reflection transports δ to the positive primitive
radical vector, and a sink simple has negative defect, a source
simple positive defect. Call the remaining indecomposables regular
and allow their finite sums.

There are no maps from a regular object to a preprojective or
from a preinjective to a regular object. Reflect to the last
step for the object that dies and use the surjective row or
injective column on the regular one. Likewise Ext¹ from a
preprojective to a regular object vanishes, by reflecting to the
projective sink simple. Hence subobjects of regular objects have
nonpositive defect and quotients have nonnegative defect. In
either case equality means all their summands are regular.
It follows at once by looking at images that the regular objects
form an abelian length category with ordinary kernels and cokernels.

## 3. A supply of simple regular representations

It remains to consider X containing no preprojective and W with
no preinjective summand. We give the existence argument to avoid
using a classification of the regular representations. First
work over an infinite field.

In the space of arrow entries of dimension vector δ one may
avoid every proper nonzero subrepresentation of vector u with
d(u)≥0. In fact prescribing the vertex subspaces imposes

    ∑_{i→j} uᵢ(δⱼ−uⱼ)

independent linear equations. Their subspaces use at most
∑ᵢ uᵢ(δᵢ−uᵢ) parameters. The excess of equations is
−⟨u,δ−u⟩=d(u)+q(u)>0, by primitivity. Explicitly write the
subspaces as graphs over coordinate subspaces. In those bases
the arrows have one zero block and the other entries are free.
Thus the bad tuples lie in finitely many polynomial images
with fewer parameters than entries, each killed by a nonzero
polynomial by algebraic dependence. This leaves a nonempty
open set. Its members are indecomposable by additivity, hence
regular, and simple in the regular category.

Infinitely many different types occur there. For any fixed member
M the condition Hom(M,N)=0 is open and nonempty there. Otherwise
minimize the dimension of Hom there. A nonzero map to that N is
an isomorphism by simplicity. It continues over every first-order
variation of the arrows of N, since one can solve the linear
map equations with a maximal minor and fixed free entries, all
larger minors vanishing identically. Identify M with N at the
initial point. The first-order equations would then express
every tuple of arrow variations as changes of vertex splittings
in a self-extension of N. This would give Ext¹(N,N)=0, impossible
by q(δ)=0. Intersect finitely many of these opens to continue.

Discard the finitely many simple regular factors of the regular
part of W. Each remaining member receives no map from that part,
so Euler and defect zero give vanishing of Ext¹ from it too.
The preprojective part causes no extensions by §2. Thus the
remaining list belongs to X. Every X-submodule of a mixed sum
is regular, because it has no preprojective summand and maps
from preinjectives to the sum vanish. It splits by semisimplicity
of the sum in the regular category.

For a finite field perform this construction over the algebraic
closure. The description of W persists there by the reflection
formulas, since the surjective rows and injective columns
remain so under extension of scalars. Restrict each chosen object
from a finite field of definition. It belongs to X by the
ordinary linear equations for Ext¹. Over the closure it is a
sum of conjugate simple regular objects. An X-submodule of a
mixed sum over the original field is regular by the same
vanishing of maps, and stays regular over the closure by the
reflection formulas. Its inclusion therefore splits after scalar
extension and hence before extension by linear equations.
Taking all indecomposable summands gives infinitely many types,
since extending a finite list could yield only finitely many
indecomposable summands.

## Scope

In the first reduction of §1 a preprojective in X suffices to
reduce the generator question even for wild Q. To transfer the
finite-count hypothesis in this reduction one can use the
following observation. An infinite list splitting on mixed sums
off the deleted sink also splits when extended by zero there,
since all subobjects are supported off it. At any earlier sink
reflection discard the new source simple from the list. An
X-subobject in the old category goes to a subobject by left
exactness of the kernel construction, and a splitting comes
back by the equivalence. Thus for arbitrary acyclic quivers a
smallest counterexample to this elementary dichotomy would
have to contain no preprojective in X. The positive definite
deletion and the radical calculation are specific to the
nonnegative quadratic form.
