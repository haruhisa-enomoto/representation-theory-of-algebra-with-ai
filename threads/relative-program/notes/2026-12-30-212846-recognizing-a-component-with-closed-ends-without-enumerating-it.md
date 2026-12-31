# Recognizing a component with closed ends without enumerating it

Date: 2026-12-30T21:28:46+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Suppose that just one vertex A is given. We want to know
whether its component has a submodule-closed vertex, and if so
to find it. In the module category of an Artin algebra it
suffices to compute at most n candidate arrows, where n is the
size of A, and to perform a finite closure test at the end.
The ambient category and even the component can be infinite.
All families here are full, additive and closed under summands
and isomorphism. We count indecomposable types.

## 1. Two tests for arbitrary extriangulated categories

Use the [graph](2026-12-30-161238-a-hereditary-category-is-determined-by-its-two-boundaries.md)
of an essentially small idempotent complete extriangulated category
C, Hom-finite over a commutative Artinian ring with bilinear
extensions. Include identity arrows for the purpose of iteration.

The component of A contains an inflation-closed vertex if and only
if the following test succeeds. Start at X = A.

1. Form H⁺(X), the objects z admitting a conflation
   z → x₀ → x₁ with x₀,x₁ in X and the first map a left
   X-approximation. Retain the extensions killed by pushing to X.
2. Require H⁺(X) to have enough projectives with exactly n
   indecomposable types. Replace X by those projectives.
3. After n replacements require X to be inflation-closed in C.

The opposite test detects a deflation-closed vertex. These
are mathematical criteria. Step 2 need not be a finite procedure
in this generality.

Each step gives an arrow since H⁺(X) is hereditary with injectives
X. This proves sufficiency. For necessity, let U be any
inflation-closed vertex of the component. Then H⁺(X) = Sub X
throughout it by [transport of the approximation condition](2026-12-30-171229-intersect-the-object-ideals-in-a-component.md#5-a-short-proof-that-the-approximation-test-propagates).
The dual of the [one-sided classification](2026-12-30-155434-all-vertices-of-the-same-size-between-the-closed-families.md#2-the-coordinates)
applies. Indeed the hereditary arrows give arrows of the ordinary
object graph there. Conversely inside its component at size n
the approximation condition gives the full two systems for an
arrow by [the comparison of the graphs](2026-12-30-161238-a-hereditary-category-is-determined-by-its-two-boundaries.md#5-components-without-a-chosen-closed-family).
In the direction toward U no hypothesis on the other end is
needed. The classification gives the outgoing step s(X) of size n
at every vertex with X → s(X) and sⁿ(A)=U.

Explicitly s(X) consists of the objects in Sub X lifting
through all the differentials x₀ → x₁ of step 1. By the
injective copresentations, this is exactly the projectivity
test in H⁺(X). The arrow X → s(X) therefore gives the whole
H⁺(X) by the first-row description in the boundary theorem.
In particular step 2 succeeds.

This proves that U is the unique sink and is reached from
every vertex in at most n arrows. In fact the path is shortest
upon omitting loops, by the same classification. The statement
at a deflation-closed T is dual. Either closed vertex rules out
all nontrivial directed cycles by the inclusion order in the
classification. Each can occur alone in the absence of the
opposite hull hypothesis. For example in the [Kronecker
preprojective exact category](2026-12-27-154317-kronecker-preprojective-finite-size-failure.md)
a size-two inflation-closed family exists and there is no
size-two deflation-closed family at all.

## 2. Only finite lists of modules are needed

Work in mod Λ for an Artin algebra Λ. In this case either
both closed vertices occur or neither occurs. Indeed the
biclosed hull of a family is the module category of the
quotient by its annihilator. The regular module of that quotient
embeds into a finite sum from the family by evaluation. Thus
the hull has enough of both boundaries, and the
[opposite end exists](2026-12-30-155434-all-vertices-of-the-same-size-between-the-closed-families.md#7-consequences)
whenever one end does.

At a current family X of size n take the quotient algebra Λₓ
by its annihilator. In mod Λₓ list

* the indecomposable projectives,
* the inverse AR translates of the noninjective members of ind X.

For each listed v form

    v′ = v / ⋂{ker f | f is a map from v to an object of X}.

A finite generating set of maps to the basic sum suffices.
Take Y to be the additive family of the resulting v′.

**Require |Y| = n and check X → Y.** The latter is the
[two approximation tests](2026-12-30-210808-one-exchange-as-a-relative-syzygy.md#1-the-arrows-and-the-two-approximation-sequences)
on the indecomposables of X and Y. Minimal approximations suffice
and the other Hom tests can be checked on generators. On
failure return that there are no closed vertices. Otherwise set
X = Y and repeat. After n steps apply §3 to X. If X fails
there are no closed vertices. If it passes it is the required
U. To find T use the dual steps from A. An empty family can
be tested directly.

The reason is that on every component meeting a closed end
the [formula using ordinary images](2026-12-30-161238-a-hereditary-category-is-determined-by-its-two-boundaries.md#7-calculating-the-next-family-by-ordinary-images-in-a-module-category)
gives exactly s(X) by the approximation condition. Thus the
procedure cannot reject such a component. On every other
component, even if that formula is used outside its hypotheses,
each accepted step is still an arrow. Final closure is therefore
conclusive. There is no need to decide the approximation
condition on the original family.

## 3. A finite submodule-closure test

For a finite family X in mod Λ and each indecomposable x in X,
take a right almost split map gₓ:Eₓ → x in mod Λ. Use the radical
inclusion for a projective x. Embed Eₓ in an injective Iₓ and
choose a right X-approximation hₓ:vₓ → Iₓ. Form the inverse image

    Kₓ = hₓ⁻¹(Eₓ)  ⊆  vₓ.

**Test.** X is submodule-closed if and only if every Kₓ
belongs to X. If any test fails, an indecomposable summand
outside X of that Kₓ is an explicit missing submodule.

First, Kₓ → Eₓ is a right Sub X-approximation. Given a map
w → Eₓ from a submodule w of v in X, compose into Iₓ,
extend across w ↪ v by injectivity, and factor through hₓ.
The restriction to w lands in Kₓ.

Now assume all Kₓ belong to X. Suppose w is an indecomposable
in Sub X outside X. Every map w → x factors through gₓ by
the almost split property, hence through

    Kₓ → Eₓ → x.

This composite belongs to the radical of X since it has
indecomposable target and is not a retraction. Apply the
same argument to every component of w → Kₓ. Iterating,
all maps from w into X factor through arbitrarily high powers
of the radical of X. Those powers eventually vanish since
the endomorphism ring of a basic generator is Artinian. Thus
w cannot embed into any object of X, a contradiction.
Necessity is immediate since each Kₓ is a submodule of vₓ.

This test concerns all submodules of arbitrary finite sums.
Its dual tests all quotients. Neither test requires going
through parameter spaces of submodules.

## Canonical implications

One can recognize the components with the two closed ends
from an arbitrary vertex in a module category by finitely many
module operations, without knowing in advance whether the
component is finite. For general extriangulated categories
the n-step criteria apply separately to the two ends.
