# The universal contour group and the weakened scalar target

Date: 2026-08-25T09:59:38+09:00
Agent: codex

## Purpose

This note replaces multiplicative cocycle bookkeeping by one integral map.
For a finite ray category `P`, all path holonomies are represented by a
universal contour group `C(P)`. Arrow rescaling induces a homomorphism

`∂:C(P)→ℤ^{Q₁}`.

For coefficients in the group `k×` of an algebraically closed field, the
entire scalar obstruction is the character group of `ker ∂`. In particular,
injectivity of `∂` is sufficient for scalar normalization in every
characteristic. This is strictly weaker than proving vanishing for every
abelian coefficient group, which additionally requires the embedded contour
group to be a primitive free subgroup.

Thus the campaign need not reproduce the strongest form of Roiter's
cohomological vanishing theorem. It may instead prove that a nonzero integral
contour cycle produces a representation-infinite witness.

## The universal contour group

Let `Q₁` be the arrows of `P`. A path below always means a path in `Q` whose
product in `P` is nonzero.

Define `C(P)` by generators `[p,q]`, where `p` and `q` are paths with the same
product, and the relations

1. `[p,p]=0`;
2. `[p,q]+[q,r]=[p,r]` whenever the three paths have the same product;
3. `[sp,sq]=[p,q]` and `[pt,qt]=[p,q]` whenever the indicated whiskered paths
   are defined and nonzero.

All groups in this note are written additively, except `k×` when its
multiplicative notation is useful. Since `P` is finite-dimensional, its
nonzero path lengths are bounded, so this is a finite presentation.

For a path `p`, let `n(p)∈ℤ^{Q₁}` be its arrow-count vector, with
multiplicity. The formula

`∂[p,q]=n(p)-n(q)`

respects all three relations and defines the contour boundary

`∂:C(P)→ℤ^{Q₁}`.

For an abelian group `G`, a homomorphism `h:C(P)→G` is exactly a stable path
holonomy: it is additive under comparison of three paths and unchanged by
common contexts. An arrow weight `a:Q₁→G` gives the exact holonomy

`h_a[p,q]=Σ_{α in p}a(α)-Σ_{β in q}a(β)`.

Equivalently, `h_a=a∘∂`.

## Comparison with multiplicative cocycles

Let `H²(P;G)` denote normalized category cohomology on the nonzero nerve of
`P`: a normalized `2`-cocycle is a function `f(ν,μ)` on nonzero composable
pairs, satisfying the associativity cocycle equation, modulo coboundaries of
functions on nonzero morphisms.

### Proposition 14

For every abelian group `G`, there is a natural isomorphism

`H²(P;G) ≅ Hom(C(P),G) / ∂*Hom(ℤ^{Q₁},G)`.

**Status:** `proved/agent`.

### Proof

Given a normalized cocycle `f`, assign a path integral `I_f(p)` recursively.
It is zero on an arrow, and concatenation satisfies

`I_f(pq)=I_f(p)+I_f(q)+f(product(p),product(q))`.

The cocycle equation makes this independent of bracketing. Therefore

`h_f[p,q]=I_f(p)-I_f(q)`

is additive in `(p,q)` and invariant under common left or right contexts; it
defines a homomorphism `C(P)→G`.

If `f` is changed by the coboundary of a function `g` on nonzero morphisms,
then a telescoping calculation gives

`I_{f+δg}(p)-I_f(p)=Σ_{α in p}g(α)-g(product(p))`.

For two paths with the same product, the last terms cancel. Thus `h_f`
changes by the exact holonomy whose arrow weights are the restrictions
`g(α)`. This defines the displayed map on cohomology.

Conversely, start with `h:C(P)→G`. Choose one path `p_μ` for every nonzero
morphism `μ`, taking the empty path for an identity and the one-arrow path for
an arrow. Define

`f_h(ν,μ)=h[p_νp_μ,p_{νμ}]`.

The whiskering and transitivity relations in `C(P)` give the cocycle equation
for a composable triple. Induction on path length shows that

`I_{f_h}(p)=h[p,p_{product(p)}]`.

Hence `h_{f_h}[p,q]=h[p,q]`, proving surjectivity. Finally, if
`h=a∘∂`, put `g(μ)=Σ_{α in p_μ}a(α)`. Then the defining formula gives
`f_h=δg`. The converse was established by the telescoping calculation. Thus
the kernel consists exactly of the exact holonomies.

This proof uses only the definitions and does not import a contour-vanishing
theorem.

## Algebraically closed coefficients

### Corollary 15

Let `k` be algebraically closed. Then

`H²(P;k×) ≅ Hom(ker ∂,k×)`.

In particular, `∂` injective implies `H²(P;k×)=0` in every characteristic.

**Status:** `proved/agent`.

### Proof

The multiplicative group `k×` is divisible: for every `a∈k×` and every
`n≥1`, the equation `x^n=a` has a solution. A divisible abelian group is
injective, but here the required extension can be seen directly from Smith
normal form: every character of a subgroup of a finite-rank free abelian
group extends after extracting finitely many roots in `k×`.

Write `K=ker ∂` and `I=im ∂`. Applying `Hom(-,k×)` to

`0→K→C(P)→I→0`

shows that restriction induces

`Hom(C(P),k×)/Hom(I,k×) ≅ Hom(K,k×)`.

Every character of `I⊆ℤ^{Q₁}` extends to `ℤ^{Q₁}`, again by divisibility.
Proposition 14 identifies its left side with `H²(P;k×)`.

For a fixed characteristic `p>0`, a finite `p`-primary subgroup of `K` is
invisible to `k×`; the group has no nontrivial `p`-power roots of unity. But
the campaign requires all characteristics, including characteristic zero, so
the clean characteristic-independent target is `K=0`.

## Exact certificate and the next theorem

The group has a finite presentation. A certificate for `ker ∂=0` can
therefore consist of:

1. the finite list of nonzero paths and equal-product pairs used as
   generators;
2. the transitivity and whiskering relation matrix presenting `C(P)`;
3. the arrow-count matrix defining `∂`; and
4. Smith-normal-form multipliers certifying that the induced kernel is zero.

Such a calculation is exact and independently checkable. It becomes a proof
of the general theorem only after a human finite-reduction theorem replaces an
arbitrary representation-finite ray category by a finite list of bounded
local contour cores.

The new scalar gate is therefore:

> **Contour-cycle witness theorem.** If `0≠z∈ker ∂`, then `P` contains a
> bounded cleaving or chain configuration forcing representation-infinite
> type.

This target is weaker than universal coefficient vanishing: it asks only that
the contour boundary have no integral cycle. It is also naturally compatible
with computer assistance, because both a kernel vector and the resulting
small witness are finite certificates.
