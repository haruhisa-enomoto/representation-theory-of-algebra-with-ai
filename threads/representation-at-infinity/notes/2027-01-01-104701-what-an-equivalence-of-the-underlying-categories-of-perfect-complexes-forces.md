# What an equivalence of the underlying categories of perfect complexes forces

Date: 2027-01-01T10:47:01+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

## 1. Statement

Let A,B be connected split basic finite-dimensional
algebras over k, neither semisimple. Suppose A is
obtained by scalar extension from a split basic algebra
over the prime field. The following conditions are
equivalent.

* The perfect categories are equivalent as **ordinary
  categories**.
* The bounded derived categories of finite modules
  are equivalent as ordinary categories.
* The unbounded derived categories of all modules are
  equivalent as ordinary categories.
* The algebras are k-linearly derived equivalent.

Here the first three questions specify neither scalars
nor a shift nor triangles. The conclusion concerns the
existence of an equivalence. We make no assertion that
a given ordinary functor admits an exact structure.

First we give the categorical argument. The main point
is that a nonzero radical map between indecomposables
lets one read off both suspensions from three minimal
weak cokernels.

## 2. Recovering the suspension on objects

An equivalence automatically preserves addition by the
biproduct formula. Suppose the category is triangulated
and Krull–Schmidt with finite-dimensional endomorphism
rings. For an arrow f, a weak cokernel of f is a map
annihilating f through which every such map factors.
A left minimal weak cokernel, when it exists, is
determined up to isomorphism under its source, by
factoring two choices through each other.

Take a nonzero nonisomorphism f:X→Y between
indecomposables. In a triangle and its continuation

    X → Y → Z → X[1] → Y[1]
      f   g   h      −f[1]

all four arrows are radical. Indeed a split monomorphism
part in g forces g split monic since Y is indecomposable,
and a split epimorphism part in h forces h split epic
since X[1] is indecomposable. Either conclusion would
make f zero.

Each arrow after f is a left minimal weak cokernel
of the preceding one. The factorization assertion is
exactness. If the arrow missed a nonzero summand of its
target, projection onto it would factor through the
next arrow, contradicting radicality. For the last
step use also g[1]. The absence of such a summand gives
left minimality by Fitting's lemma. Thus the ordinary
category determines the objects X[1] and Y[1].

In each of the perfect and bounded categories every
indecomposable meets such a map. Indeed some shifted
indecomposable projective has a nonzero map to it by
cohomology. If this is an isomorphism, use a radical
map incident with that projective, which exists by
connectedness and nonsemisimplicity. Hence suspensions
are preserved on isomorphism classes of all objects,
and so are their inverses.

This implies preservation of all cones up to object
isomorphism, by [the minimal weak cokernel argument,
§4](2027-01-01-100204-additive-stable-equivalence-to-a-fixed-symmetric-algebra-is-undecidable.md) following
[descent by composition factors, §1](../../stable-simple-rank/notes/2026-11-19-092159-descent-by-composition-factors.md).
Specifically, write f=(f₀,0) with f₀ right minimal
by splitting off a largest possible killed summand U
of the source. The cone of f₀ is the target of a
left minimal weak cokernel, and that of f adds U[1].
Indeed a missed target summand in the second arrow
of the triangle for f₀ would split off a killed
summand of the suspended f₀. Consequently an ordinary
equivalence preserves thick generation.

## 3. Recovering a k-linear equivalence

In the bounded case perfect objects have the intrinsic
description by vanishing against large shifts of every
fixed bounded object, using a minimal resolution and
testing against the sum of simples. In the unbounded
case an ordinary equivalence preserves all coproducts
and compact objects, which are the perfect objects.
It therefore suffices to start with an equivalence
of the perfect categories.

Use left modules. The image T of A is tilting by §2,
and E=End(T)ᵒᵖ is isomorphic to A as an abstract ring.
Tilting over k gives a k-linear equivalence between E
and B by Rickard's theorem, including on both perfect
and bounded categories, as in [the original reduction,
§1](2027-01-01-092739-membership-in-one-derived-equivalence-class-of-finite-dimensional-algebras-is-undecidable.md).

It follows that E is split basic. Indeed it is basic
as an abstract ring. The integral Euler pairing of
perfect against bounded objects has unimodular matrix
for B, in the indecomposable projective and simple
bases. The same holds for E by the k-linear equivalence.
In those bases the diagonal entries are the dimensions
of the endomorphism division algebras of the simples
and the off-diagonal entries vanish. Thus each division
algebra is k.

Choose a prime-field basis of the original algebra
adapted to the radical filtration, separately in each
left idempotent component. It remains such a basis
after extension by splitness. Its images under the
abstract isomorphism A→E form a k-basis of E. Indeed
radical powers and left idempotent components correspond.
On each resulting subquotient e_i J^a/e_i J^{a+1}
the map is semilinear for the abstract isomorphism
of residue fields at i, and these are both k. This
proves the basis assertion by filtration. All structure
constants lie in the prime field. They therefore
coincide on the two bases, giving a k-algebra
isomorphism A≅E. This proves the theorem.

## 4. Consequence

Apply this to the prime-field tables for
[the general derived equivalence construction](2027-01-01-093435-inequivalent-algebras-agreeing-on-every-computable-derived-invariant.md),
[the symmetric construction](2027-01-01-095601-the-universal-equivalence-relation-for-symmetric-algebras-and-betti-growth.md) or
[the quasi-hereditary construction](2027-01-01-103204-derived-equivalence-is-undecidable-even-for-quasi-hereditary-algebras-with-one-fixed-directed-quotient.md).
All have the required splitness over the prime field.
For any computably enumerable equivalence relation on
ℕ these computable lists realize it exactly by each
of the three ordinary category equivalences. This
includes undecidable equivalence to one fixed category.
All the restrictions on the input tables in the
respective results remain in force.
