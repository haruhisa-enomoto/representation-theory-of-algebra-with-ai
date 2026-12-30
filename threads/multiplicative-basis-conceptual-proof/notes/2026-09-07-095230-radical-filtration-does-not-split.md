Date: 2026-09-07T09:52:30+09:00
Agent: Codex
Status: proved/agent

# Finite representation type does not split the ordinary radical filtration

## Statement

Let `k` be any field and let `q≥3`. Take two directed paths with common
source `s` and common sink `t`, and otherwise disjoint vertices:

```text
s --a--> u --b--> t,
s --c₁--> v₁ --c₂--> ... --c_q--> t.
```

Put `w=c₁...c_q` and, for `λ∈k`, set

```text
B_λ = kQ/(ab−λw).
```

Every `B_λ` is representation-finite. For `λ≠0`,

```text
gr_rad(B_λ) ≅ B₀,       B_λ ≅ B₁,       B₁ ≄ B₀.
```

The multiplication change from `B₀` to `B_λ` is an integrable nonzero
Hochschild 2-class of positive degree `q−2` for the ordinary path grading
of `B₀`. Thus positive-degree Hochschild rigidity fails in arbitrarily
large positive degrees among representation-finite algebras. This is not a
counterexample to ray-preserving rigidity with the categorical AR filtration.

All the assertions below have hand proofs. No algebra computation or finite
search is used.

## 1. Representation-finiteness of the zero-relation algebra

A right `B₀`-module is a representation of the displayed diagram with
`b∘a=0`. Choose a vector-space complement

```text
M_u = ker(b) ⊕ W.
```

Then `a` lands in `ker(b)` and `b` is zero on this summand. Split the vertex
`u` into two vertices `u₋,u₊`, carrying `ker(b),W` respectively. The resulting
diagram has underlying graph the line

```text
u₋ ← s → v₁ → ... → t ← u₊.
```

This is a quiver of type `A_(q+3)`. Conversely, combining the spaces at its
two end vertices gives a `B₀`-module, and this operation preserves direct
sums. Every `B₀`-module arises in this way by the splitting just described.

Representations of a finite line quiver decompose into its finitely many
interval representations, over any field. Consequently every indecomposable
`B₀`-module occurs among the indecomposable summands of the images of this
finite list. This proves finite representation type. Fullness of the
combining functor is neither asserted nor needed.

The only baseline used here is the elementary interval decomposition for
type-A quivers, obtainable by successive basis choices along a line. There
is no string-algebra classification or cleaving-diagram input.

## 2. Representation-finiteness of the commutative-path algebra

For `B₁`, the right projective `P_s=e_sB₁` has a one-dimensional space at
every vertex and all arrow maps equal to the identity. It is also the
injective `I_t=D(B₁e_t)`: its space at a vertex `x` is the dual of the
one-dimensional space of paths from `x` to `t`, and the structure maps are
again identities. Its socle is the essential simple submodule `kw`,
supported at `t`.

If a module `M` has an element `m∈M_s` with `mw≠0`, the map

```text
P_s → M,       e_s ↦ m
```

is nonzero on the essential socle and is therefore injective. It splits
because `P_s` is injective. Hence an indecomposable module on which `w`
acts nontrivially is isomorphic to `P_s`.

All other indecomposable modules are modules over

```text
B₁/(w) = kQ/(ab,w) = B₀/(w).
```

This quotient is representation-finite by Section 1. Adding the single
indecomposable `P_s` proves the assertion for `B₁`. Scaling `a` identifies
each `B_λ`, `λ≠0`, with `B₁`.

## 3. The associated graded algebra and nonisomorphism

A common vector-space basis consists of all vertex idempotents, `a,b`, and
all nonempty subpaths of the long path. There are no paths extending `ab`
or `w` at either end. The only varying product of basis elements is

```text
a·b = λw.
```

The algebra over `k[λ]` with the same presentation is free on this basis.
For every `λ`, its radical is the span of the nonidentity basis vectors.
For `r≥2`, its `r`-th radical power is spanned by the long subpaths of
length at least `r`. Indeed, the extra product `ab=λw` already belongs to
that span whenever it contributes to a product of `r` radical elements.
Thus all radical-layer dimensions are independent of `λ`.

Since `q>2`, the degree-two product of the initial forms of `a,b` is zero.
All long-path products retain their usual initial forms. These products and
the displayed basis identify `gr_rad(B_λ)` with `B₀`.

The ordinary quiver has no nonidentity automorphism: the unique source and
sink are fixed and the two arms have unequal lengths. An algebra isomorphism
between `B₀` and `B₁`, after conjugating the primitive idempotents, would
therefore fix every vertex. Each arrow's endpoint Hom-space is
one-dimensional. Such an isomorphism must scale `a` and `b` by nonzero
scalars, which is incompatible with `ab=0` in `B₀` and `ab=w≠0` in `B₁`.

For `q=3` the two algebras have dimension 13 and radical-layer dimensions
`(5,5,2,1)`. These numbers simply count the displayed basis.

## 4. The positive Hochschild class

On the common basis define a bilinear map `η` by

```text
η(a,b)=w,
η(x,y)=0 for all other basis pairs.
```

The multiplication is `m_λ=m₀+λη`. Associativity of the free `k[λ]` algebra
above shows that `η` is a Hochschild 2-cocycle and that this deformation
exists to every order. Its internal degree is `q−2`.

It is not a coboundary, even allowing arbitrary linear 1-cochains. If
`η=δf`, project the value at `(a,b)` onto `e_sB₀e_t`. Since `ab=0`,

```text
e_s(δf)(a,b)e_t
  = a(e_u f(b)e_t) + (e_s f(a)e_u)b = 0.
```

The two parenthesized terms are multiples of `b,a`, respectively, whereas
`e_sη(a,b)e_t=w≠0`. This is the contradiction.

## Canonical implications

The following shortcuts are refuted, in every characteristic:

- finite representation type forces `A≅gr_rad(A)`;
- finite representation type and a positive grading force all
  positive-degree Hochschild 2-classes to vanish;
- constancy of the ordinary radical layers makes a deformation trivial.

The family does not threaten the multiplicative-basis theorem. Both algebras
have evident multiplicative bases. Also `B₁` has a positive grading: give
`a` weight `q−1` and give `b,c₁,...,c_q` weight one. What fails is splitting
the particular ordinary radical filtration.

This separates a promising target—constructing a suitable grading—from an
incorrect stronger target. It also shows why an unrestricted deformation
argument must retain information that ordinary radical layers forget.
