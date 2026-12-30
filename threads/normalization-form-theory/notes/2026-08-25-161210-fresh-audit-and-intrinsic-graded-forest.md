# Fresh evidence audit and the intrinsic graded-forest theorem

Date: 2026-08-25T16:12:10+09:00
Agent: codex

## Purpose

The owner has started the clean normalization/form-theory campaign. Earlier
records in this directory were deliberately noncanonical at activation. This
note audits the strongest reusable part of that route and proves one new
statement which removes a qualification from the previous frontier.

No normalization, contour-classification, standardness, or characteristic-two
form theorem of BGRS is used below. BGRS remains an idea and boundary-model
source only.

## Independent source audit

Two external inputs survive exact source checking.

1. James P. Jans, *On the Indecomposable Representations of Algebras*,
   Annals of Mathematics (2) 66 (1957), 418–429. The page-delimited derivative
   `references/derived/text/jans-on-the-indecomposable-representations-of-algebras.txt`
   contains Lemma 1.2 and Corollary 1.3 on published page 419, Theorem 2.1 on
   published pages 420–422, and Lemma 2.3 on published pages 422–423. Together
   they show independently that a representation-finite algebra over an
   algebraically closed field has a finite distributive ideal lattice and that
   its endpoint ideal components form chains.

2. A. V. Roiter and V. V. Sergeichuk, *Existence of a multiplicative basis
   for a finitely spaced module over an aggregate*, Ukrainian Math. J. 46
   (1994), 567–579, author source arXiv:0709.2455. The theorem is stated at
   `references/items/arxiv/0709.2455v1/source/arxiv-source.tex`, lines 95–97.
   Reducedness is defined at lines 127–134; Proposition 1 constructs the
   reduced scalarly multiplicative basis, and Proposition 2 plus the final
   elimination at lines 1017–1229 normalizes it. BGRS is cited only for the
   separate historical algebra theorem and is not used in this proof.

The Gabriel–Roiter ideal-extension reduction used for the minimal-socle Ext
flag was also rechecked against the page-delimited derivative
`references/derived/text/gabriel-roiter-finitely-spaced-chapter4.txt`, lines
92–127, corresponding to §4.2 of *Representations of Finite-Dimensional
Algebras*. It supplies the finitely constrained flag, not a multiplicative
basis or a BGRS structure theorem.

## Internal proof audit

The following mechanisms were checked directly from their proofs rather than
admitted from their former catalog status.

- The depth-three bound for a finitely spaced module uses an explicit
  four-line cross-ratio family on two copies of one indecomposable. Its
  leading-layer functor reflects zero objects, so indecomposability and the
  parameter really lift.
- A reduced rank-two action basis closes under composition when endpoint
  cyclic bimodules form chains: the only alternative is a sum of two ordered
  matrix units, whose two endpoint-generated bimodules are visibly
  incomparable.
- One-line constrained graph fibers have the exact affine quotient by radical
  translations. Scalar units cancel between the domain and object component;
  they were not accidentally omitted.
- Quotienting a constrained flag preserves finite constrainedness because a
  nonzero direct summand cannot disappear: quotienting changes the structure
  map but leaves both its domain and object component unchanged.
- The separated correction matrix problem is realized by admissible graph
  lifts. Its projection has nilpotent endomorphism kernel because all
  source–target off-diagonal blocks are radical. It therefore reflects
  indecomposability.
- Passing to a quotient correction bimodule preserves finite type by the same
  lifting argument. A two-dimensional radical-trivial endpoint would give the
  infinite orbit set `{0} ⊔ ℙ¹(k)`, so every graded endpoint is a line.

These checks validate the compact live claims recorded with this note. They do
not validate every assertion in the preserved inactive catalog.

## Intrinsic incidence graph

Let `𝒜` and `𝒴` be finite Krull–Schmidt `k`-aggregates whose indecomposable
residue division algebras are `k`, and let `C` be a finite `𝒴`–`𝒜` bimodule.
Assume that its category of elements `El(C)` has a finite spectroid. Put

`F⁰C=C`,

`Fⁿ⁺¹C=(rad 𝒴)FⁿC+FⁿC(rad 𝒜)`,

and `Lₙ=FⁿC/Fⁿ⁺¹C`.

The quotient and projective-orbit arguments give

`dimₖ Lₙ(X,Y)≤1`                                  `(88.1)`

for every indecomposable `X∈𝒜`, `Y∈𝒴`.

Define the bipartite graph `Γₙ` intrinsically as follows. Its vertices are the
indecomposable objects of `𝒜` and `𝒴`; it has the edge `X—Y` exactly when
`Lₙ(X,Y)≠0`. Equation `(88.1)` makes this a graph rather than a multigraph.

### Proposition 88 — Intrinsic graded-forest theorem

Every graph `Γₙ` is a forest.

More generally, on any connected one-dimensional support in one graded layer,
all nonzero coefficients can be normalized to one by endpoint scalings. No
choice of a quotient-action basis or correction-action basis is needed to
define this support.

**Status:** `proved/agent`.

### Proof

The element category of `Lₙ` is the full subproblem of
`El(C/Fⁿ⁺¹C)` consisting of entries in the invariant subbimodule `Lₙ`.
Quotients of `C` have finite type, so this subproblem has finite type as well.

Suppose `Γₙ` contains a cycle. Take one copy of every vertex on that cycle and
choose a nonzero generator of every one-dimensional edge component. For each
`λ∈k×`, form an element `H_λ` having coefficient one on all cycle edges except
one distinguished edge, where the coefficient is `λ`.

Radical source and target morphisms annihilate `Lₙ`. Consequently the
semisimple part of an endomorphism of `H_λ` is a collection of vertex scalars.
The nonzero edge equations force all those scalars to agree because the cycle
is connected. The remaining endomorphisms form a nilpotent ideal. Thus
`End(H_λ)` is local and every `H_λ` is indecomposable.

If `H_λ≅H_μ`, the same edge equations show that coefficients change by
`c_e↦x_{h(e)}c_ex_{t(e)}⁻¹`. Multiplication around the cycle cancels every
vertex scalar. The cycle holonomy is therefore invariant, and it equals `λ`
for `H_λ`. Hence `λ=μ`.

The algebraically closed field is infinite, so the `H_λ` give infinitely many
pairwise nonisomorphic indecomposables in `El(Lₙ)`, a contradiction. Therefore
`Γₙ` is a forest.

On a connected subgraph of a forest, choose a root. Starting at the root,
rescale the new endpoint at each edge so that its coefficient becomes one.
There is no return edge and hence no compatibility equation. This proves the
last assertion. ∎

## Consequence for the campaign frontier

The separated correction problem is now intrinsically scalar and acyclic on
every associated-graded layer. The earlier phrase “after compatible
scalarization” is no longer needed at that level.

What remains is a cross-layer problem. Arbitrary lifts of the graded edge
generators may acquire deeper scalar collision terms, and one lift of a source
or target morphism can affect several such terms. The next theorem must show
that this filtered action cocycle is a coboundary on every separated forest.
If it is not, its support must be realized as a repeated-object return; the
local loop-square computation then gives the unique possible multiplication-
by-two residue. This is strictly narrower than selecting two unrelated
rank-two bases from scratch.

## Canonical implications

- A compact live claim catalog can be restored without inheriting the former
  campaign's unverified standardness claim.
- Every separated graded correction endpoint is a line and its intrinsic
  incidence graph is a forest.
- The live nonfolded gate is filtered cross-layer collision clearing, not
  same-layer scalarization or vector-matroid classification.
- The folded gate remains recognition and global compatibility of the
  loop-square return.
