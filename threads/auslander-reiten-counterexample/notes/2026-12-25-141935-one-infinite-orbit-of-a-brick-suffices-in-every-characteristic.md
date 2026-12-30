# One infinite orbit of a brick suffices in every characteristic

Date: 2026-12-25T14:19:35+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let C be any finite-dimensional algebra over a field k.
Take a finite left C-module X with finite projective
dimension, and assume

    End_C(X)=k,       dim Ext¹_C(X,X)=1,       Extⁱ_C(X,X)=0 for i>1.      (1)

Let σ be any exact k-linear autoequivalence of C-mod.

**If X has infinite orbit up to isomorphism under σ,
some positive power τ of σ has**

    Extⁱ_C(τ^a X,τ^b X)=0 for all i≥0 whenever a≠b in ℤ.                 (2)

Thus these data give a finite-dimensional ordinary algebra
and a nonprojective finite module U with

    Extⁱ(U,U)=Extⁱ(U,regular)=0        for i>0.

The infinite orbit under one symmetry is the only dynamical
hypothesis. In particular neither a derivative nor a power
comparison is needed in positive characteristic. The field
assumption has not disappeared from the supply of examples.
Over an algebraic extension of a finite field no such orbit
exists. Multiplication by a unit of infinite order on a
Kronecker parameter works in every field admitting that
unit. This covers characteristic zero without transcendence.

## 1. Why only finitely many returns can cause trouble

We may take a power of σ fixing the isoclass of each simple
and hence each indecomposable projective. Then σ preserves
the regular module. By identifying σ(C) with C and applying
σ to right multiplications, σ becomes twisting by an
automorphism. This gives the equivalence on all modules by
free presentations. Write σ also for this action on matrices.

Work temporarily over an algebraic closure. All twists of
X remain pairwise nonisomorphic. Indeed Hom and Ext commute
with field extension by linear equations. If two of these
scalar bricks became isomorphic, their Hom would be a line
already over k, and any nonzero member would be invertible
after extension and hence before it.

Let r=dimₖ X and G=GL_r. Consider the affine variety of
unital actions of the algebra on r-dimensional space.
Conjugation by G acts on it, commuting with σ. Fix an
irreducible component Y containing X. Every component is
G-stable since the closure of its image under the action
of the irreducible group G is irreducible and contains the
component. Replace σ by another power to fix Y, using the
finitely many components. We still have an infinite orbit.

We need the two elementary dimension bounds

    dim Y ≤ r²,            dim closure(G·Z) ≥ r²−1                       (3)

for every Z in our orbit of bricks. Here are their proofs.

* A tangent vector at X is a change of its matrices to
  first order preserving the algebra equations. It gives
  the upper right blocks of a self-extension of X, and a
  change of splitting adds a commutator with one matrix.
  The kernel in the space of such matrices is End(X)=k.
  Thus the space of solutions to the linearized equations
  has dimension r²−1+1. The tangent space to Y is contained
  in this space, giving the upper bound.
* For the lower bound, vary the conjugating matrix near
  the identity. The linear part of the resulting family
  of representations of Z has rank r²−1 by the same
  commutator calculation. Hence r²−1 of its coordinate
  functions are algebraically independent. Indeed subtract
  their constant terms and compare the lowest nonzero
  homogeneous part of any proposed relation.

For clarity the tangent upper bound works also in
characteristic p. At the generic matrix of Y a nonzero
minor at X stays nonzero. Differentiating along derivations
of the function field gives an injection of that space
of derivations into the space of linearized solutions,
since the matrix entries generate the field. Its dimension
is the transcendence degree. In characteristic zero use
a transcendence basis and separability. In characteristic
p, for a finitely generated field E of transcendence degree
b over the algebraically closed base, [E:Eᵖ]=p^b. Indeed
this holds for a rational function field in b variables,
and the degrees of a finite extension and its p-th power
extension coincide. Adjoin elements one by one over Eᵖ,
each new one of degree p, to obtain b generators with the
monomials of exponents below p as basis. Their derivatives
can be chosen arbitrarily, as all the relations setting
their p-th powers differentiate to zero. This proves the
upper bound in (3).

### The bad sets in this component

First the closed condition Hom_C(X,Z)≠0 is proper on Y.
If it held everywhere, the Hom space would be a line
on an open neighborhood of X. Solving the linear system
by a nonzero minor gives a rational generator, regular
and invertible near X since the solution at X is the
scalar identity up to scale. Thus there would be a
nonempty open set of objects isomorphic to X in Y.
Translating this open set by σ gives a disjoint nonempty
open subset of Y since σX is not isomorphic to X.
This contradicts irreducibility.

For i≥2 the closed condition Extⁱ_C(X,Z)≠0 is proper
since it fails at X. Only finitely many i occur, by
finite projective dimension. Closedness follows by
applying Hom into the varying matrices to a fixed
projective resolution of X. In detail the terms are
images of idempotents on fixed sums of the underlying
space. Their ranks are locally constant, since the
ranks of the idempotent and its complement sum to a
constant and each is lower semicontinuous. In local
bases exactness is an open rank condition.

The union of these bad sets is a proper G-stable closed
subset of Y. It has dimension at most r²−1. By (3)
the closure of **each** conjugacy orbit from our sequence
that it contains is an irreducible component of the bad
set. Two distinct such orbits cannot have the same
closure. Indeed Hom from one representative is nonzero
on its orbit closure by closedness, and the same minor
argument gives a nonempty open subset consisting solely
of its isoclass. Two such opens must meet.

This proves finiteness of the set of bad integer times.
At all remaining times the first Ext also vanishes.
Indeed the Euler pairing from X to any twist of X equals
the pairing from X to X, since σ fixes the simple classes.
By (1) this is zero. With Hom and all higher terms zero,
Ext¹ must vanish as well. Take a power larger than the
absolute values of all nonzero bad times. Acting on both
modules by an inverse power then gives (2). All vanishings
descend by the same linear equations.

## 2. Using the orbit over the original field

Take s=pd_C X≥1. The [successive sinks](../../representation-at-infinity/notes/2026-12-25-141834-one-new-sink-per-syzygy-and-one-twist-at-the-end.md)
with the twist τ give an algebra R and a module M obtained
by extending X by zero. Then

    Ω^{s+1} M is the image of τX,
    [M,M]=k·1⊕k·x,                    |x|=1,
    Ext^{>0}_R(M,R)=0,                Tor_i^R(Hom_R(M,R),M)=0   (i≥0).

Indeed all later self-Ext segments in (1) of that proof
vanish by one direction of (2), and (10) there vanishes
by the other. The last condition just means exactness of
the row of maps from M to its projective resolution,
stopping before the augmentation to M.

If eX is a line for some idempotent, so is eM. Apply
[the square and one inclusion](2026-12-25-141041-delete-one-corner-of-a-square-and-take-one-inclusion.md#4-the-inclusion-from-three-copies-of-m)
with the fixed syzygy indices 5 and 7. With no given
line the [divided power and determinant](2026-12-25-132001-a-circle-supplies-its-own-line-over-any-field.md)
provide one while preserving the displayed Ext and Tor
properties. For the Tor assertion use vanishing of
RHom_R(M,R)⊗ᴸ_R M and the zero positive regular Ext.
All constructed algebras and modules are defined over k.

If a passive ambient algebra H is desired, use instead
an embedding j as in (2) of the successive sinks proof,
with s large enough for the orbit. A line on jX suffices.
In particular this includes [the extending leaf of a tree](../../representation-at-infinity/notes/2026-12-25-135029-two-syzygies-on-a-hereditary-category-and-all-the-modules-they-give.md#the-input-from-a-tree).

## 3. The role of the hypotheses

* A return to the isoclass of X rules out (2) for every
  power and forces unbounded self-Ext after the sink
  construction, since every multiple of that return
  contributes an endomorphism. Thus the orbit condition
  is exact for this choice of X and twist.
* In characteristic zero, already infinitely many
  isoclasses of twists by the entire automorphism group
  suffice. The [derivation argument](2026-12-25-121258-a-brick-moved-by-algebra-automorphisms-gives-an-ordinary-construction-of-arc-witnesses.md#5-why-an-infinite-orbit-suffices)
  and [specialization](2026-12-25-121258-a-brick-moved-by-algebra-automorphisms-gives-an-ordinary-construction-of-arc-witnesses.md#4-from-a-derivation-to-a-single-automorphism-in-characteristic-zero)
  give one symmetry with an infinite orbit under (1).
  In the present proof only the existence of such a
  symmetry is used. It need not act nontrivially to
  first order through any specified parameter. For
  instance in characteristic p, scaling b by tᵖ on
  Kronecker has zero derivative and gives an infinite
  orbit of (1,1) for t of infinite order.
* Over an algebraic extension of a finite field every
  individual automorphism has finite order since its
  finitely many matrix entries lie in one finite field.
  The reduction to an automorphism after taking a power
  applies over k. Over the algebraic closure of a finite
  field all the Kronecker parameters still form an infinite
  group orbit. This illustrates the distinction between
  the two versions of the hypothesis.
* For the bare Kronecker point none of the dimension
  arguments is needed. Hom and Ext¹ between two points
  are kernel and cokernel of the two scalar equations.
  Every nonzero step already gives (2) for an infinite
  orbit, so there is no power to choose.
