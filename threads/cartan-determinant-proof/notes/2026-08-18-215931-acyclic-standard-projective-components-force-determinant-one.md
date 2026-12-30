# Acyclic standard projective components force Cartan determinant one

Date: 2026-08-18T21:59:31+09:00

Agent: codex

## Status

The theorem and obstruction below are proved/agent.  The mesh-grading and
graded-Cartan inputs are the proved/literature results already audited for
Claim 52.  The convex homological-epimorphism lemma is proved/literature with
an exact locator below.  Arbitrary idempotent corners do not preserve finite
global dimension; convexity is load-bearing.

The field is algebraically closed so that an ordinary mesh category and
ordinary Cartan matrix can be used without modulation.  The same proof works
over an arbitrary field under the explicit hypothesis that the relevant full
subcategories are standard modulated mesh categories and that their degree
zero division algebras are used in the ordinary composition-multiplicity
Cartan convention.

## Projective-component graph

Let `A` be a basic finite-dimensional algebra.  Let
`C_1,...,C_m` be the Auslander--Reiten components of `mod A` which contain
indecomposable projective modules.  Define a directed graph `Sigma_P(A)` on
these components by putting an arrow

```text
C_s -> C_t
```

when `s!=t` and there are projectives `P` in `C_s`, `Q` in `C_t` with a
nonzero morphism `P->Q`.  Reversing all arrows, as happens under the opposite
Cartan convention, does not affect acyclicity.

Call such a component **standard** when the canonical functor from its mesh
category to the full subcategory of `ind A` on the component is an
equivalence.  Fullness is essential: a stable equivalence or knowledge of
only the irreducible maps does not control all Hom spaces used below.

## Theorem

Let `A` be a finite-dimensional algebra of finite global dimension over an
algebraically closed field.  Suppose that

1. every Auslander--Reiten component containing an indecomposable projective
   is standard in the full mesh-category sense; and
2. `Sigma_P(A)` is acyclic.

Then

```text
det C(A)=1.
```

## Proof

### 1. Triangularize by projective components

Choose a topological ordering of `Sigma_P(A)`.  Group the primitive
idempotents according to the AR component containing their projective
modules.  By definition there are no projective Hom spaces in the backward
direction.  Hence, after the corresponding simultaneous permutation of rows
and columns, both `A` and its Cartan matrix have block triangular form.  The
diagonal algebra block attached to `C_t` is

```text
B_t=e_t A e_t ~= End_A(N_t)^op,
```

where `N_t` is the direct sum of the projectives in `C_t`.

The vertex set of `B_t` is convex in the ordinary quiver of `A`.  Indeed, a
quiver path which left this set and later returned would give a directed path
from `C_t` to another projective component and a directed path back to
`C_t`, hence a directed cycle in `Sigma_P(A)`.

### 2. The diagonal blocks have finite global dimension

We use the convex-subcategory lemma:

> If `B=eAe` is the full convex subalgebra on a set of vertices of a
> finite-dimensional bound-quiver algebra `A`, then finite global dimension
> of `A` implies finite global dimension of `B`.

Green--Marcos prove more precisely that, for a full convex subquiver `L` of a
bound quiver for `A`, the canonical surjection from `A` to the algebra on `L`
is a homological epimorphism.  Thus for all modules supported on `L`, all Ext
groups computed in the convex algebra agree with those computed in `A`, and
in particular its global dimension is at most `gldim A`.  See Edward L.
Green and Eduardo N. Marcos, *Convex subquivers and the finitistic
dimension*, arXiv:1703.04562v1, source lines 343--353 and Theorem 3.2 and its
corollary at lines 405--440.  This is exactly the step which fails for an
arbitrary idempotent corner.

Applying the lemma gives `gldim B_t<infinity` for every `t`.

### 3. Grade each diagonal block by mesh length

Because `C_t` is standard, the full subcategory on the summands of `N_t` is
the corresponding full finite-vertex subcategory of its mesh category.  It
retains morphisms represented by paths through every vertex of `C_t`; it is
not the mesh category of the induced subquiver on the projectives.

Mesh relations are homogeneous of path length two.  Therefore mesh length
gives an `N`-grading

```text
B_t=direct_sum_(d>=0) (B_t)_d,       (B_t)_0~=k^(n_t).
```

The algebra `B_t` is finite dimensional.  Its positive-degree ideal is
therefore nilpotent, and the quotient by it is semisimple.  Consequently

```text
rad B_t=direct_sum_(d>0) (B_t)_d.
```

Wilson's graded Cartan theorem, equivalently Saorin's Corollary 1.9, now
applies to the finite-global-dimension algebra `B_t` and gives

```text
det C(B_t)=1.
```

### 4. Multiply the diagonal determinants

The Cartan matrix of `A` is block triangular with diagonal blocks
`C(B_1),...,C(B_m)`.  Hence

```text
det C(A)=product_t det C(B_t)=1.
```

This proves the theorem.

Sources for the mesh and grading inputs are the ones recorded in Claim 52:
Bongartz, *On representation-finite algebras and beyond*,
arXiv:1301.4088v2, source lines 938--944 for homogeneous mesh relations;
the classical full-mesh formulation of standardness at
arXiv:2006.14289v1, source line 278; and Saorin, *Monoid gradings on algebras
and the Cartan determinant conjecture*, Corollary 1.9, local derivative lines
253--257.

## Why finite global dimension does not remove the infinite radical

The theorem cannot be extended merely by claiming that finite global
dimension makes every Hom between projectives visible inside their AR
components.  There are global-dimension-two counterexamples to that claim.

Let `H` be the Kronecker algebra on arrows `alpha,beta:1->2`, and let `M` be
the regular simple right `H`-module of dimension vector `(1,1)` on which
`alpha` is the identity and `beta` is zero.  Form the one-point extension

```text
T = [[k,M],[0,H]].
```

Equivalently, in right-module/path notation, `T` has quiver

```text
0 --gamma--> 1 --alpha,beta--> 2
```

and relation `gamma beta=0`.  This presentation is acyclic, quadratic
monomial, and positively graded.  The old Kronecker modules embed fully in
`mod T`, so `T` is representation-infinite.  The old simples have projective
dimension at most one.  For the new simple `S_0`,

```text
0 -> (0,M) -> P_0 -> S_0 -> 0,
```

and `pd_H M=1`; hence `gldim T=2`.

Let `p:P_1->M` be the projective cover in `mod H`.  The module `P_1` is
preprojective and `M` is regular.  Their nonzero cross-component map belongs
to `rad_H^infinity`; equivalently it factors through arbitrarily long chains
of nonisomorphisms.  Under the full embedding into `mod T`, followed by the
radical inclusion `(0,M)->P_0`, one obtains a nonzero map

```text
P_1 -> P_0
```

between indecomposable projective `T`-modules which lies in
`rad_T^infinity`.

Thus even `gldim=2`, an acyclic ordinary quiver, and a positive grading do not
make the full projective Hom category recoverable from the disjoint AR
components.  In this example the projective-component graph is nevertheless
acyclic, so the theorem above still proves determinant one: the infinite-
radical map is allowed, but only in one block-triangular direction.

## Exact remaining obstruction

Combining this theorem with Claim 52 gives the following necessary condition.
Any Cartan-determinant counterexample over an algebraically closed field must
be representation-infinite and must satisfy at least one of:

1. an AR component containing an indecomposable projective is not standard as
   a full mesh component; or
2. the projective-component graph `Sigma_P(A)` contains a directed cycle.

In the second case every edge between distinct components is represented by
an infinite-radical map, because finite radical paths remain inside a single
AR component.  Hence the unresolved standard-component case is concentrated
in cyclic interaction among projective components through the infinite
radical.  This is a sharper obstruction than the mere existence of
`rad^infinity`: one-way infinite-radical interaction is harmless for the
Cartan sign.

Auslander's morphisms-determined-by-objects theory is relevant precisely at
this boundary.  It can encode each such cross-component morphism by a finite
determiner and a submodule of a finite Hom module, even though the AR quiver
does not see the morphism.  What is not yet supplied is a simultaneous
orientation theorem for a directed cycle of these determiners.  Establishing
that finite global dimension forbids such a cycle, or makes its total Cartan
contribution positively graded after a suitable finite-determiner
construction, would extend the present theorem.

## Canonical implications

- Finite global dimension does not imply that morphisms between
  indecomposable projectives avoid the infinite radical; this already fails
  at global dimension two.
- The Cartan determinant conjecture holds when every projective-containing
  AR component is standard and the directed graph of nonzero projective Homs
  between those components is acyclic.
- Any algebraically closed-field counterexample must have either a
  nonstandard projective-containing component or a directed cycle of
  infinite-radical morphisms among standard projective components.
