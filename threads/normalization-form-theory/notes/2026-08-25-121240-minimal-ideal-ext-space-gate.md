# Minimal ideals produce constrained Ext-space problems

Date: 2026-08-25T12:12:40+09:00
Agent: codex

## Purpose

Source deletion converts representation theory into an ordinary finitely
spaced module problem. A minimal ideal inside the radical does not. This note
records the exact older reduction and identifies the constrained module pair
that a socle-induction proof must handle.

## The Gabriel–Roiter ideal-extension reduction

Let `A` be finite-dimensional, let `0≠S◁A`, and assume that `𝔪S=0` for a
maximal ideal `𝔪`. Put `Ā=A/S` and let `e` be the simple `A`-module annihilated
by `𝔪`. On `mod Ā` define

`M(X)=Ext¹_A(e,X)`.

If `S⊆rad A`, then `e` is an `Ā`-module and

`L(X)=Ext¹_Ā(e,X)`

is a proper submodule of `M`.

### Proposition 36

There is an epivalence

`mod A → M^k_{ {L} }`,

where the target consists of triples `(V,f,X)` with `X∈mod Ā` and

`f⁻¹(L(X))=0`.

For an `A`-module `X̃`, let `X` be its largest submodule annihilated by `S`.
The quotient `X̃/X` is semisimple of type `e`; the canonical extension

`0 → X → X̃ → X̃/X → 0`

therefore determines the map

`f:Hom_A(e,X̃/X) → Ext¹_A(e,X)`.

This is the displayed functor. Consequently, if `A` is
representation-finite, then the pair `(M,{L})` is finitely constrained: the
subcategory of spaces avoiding `L` has a finite spectroid.

**Status:** `proved/literature`.

**Source:** Peter Gabriel and Andrei V. Roiter, *Representations of
Finite-Dimensional Algebras*, Algebra VIII, Encyclopaedia of Mathematical
Sciences 73, Springer, 1992, §4.2, published page 35. The hypotheses, functor,
and two cases are visible in the locally prepared source image
`references/derived/pages/gabriel-roiter-section4-2/gabriel-roiter-section4-2-pages40-41.ocr_p1.png`;
the page-delimited extraction is
`references/derived/text/gabriel-roiter-finitely-spaced-chapter4.txt`, lines
92–127.

For a minimal ideal of a nonsimple basic connected algebra, Claim 4 gives
`S⊆rad A` and `rad A·S=0=S·rad A`. Its left annihilator is a maximal ideal, so
the proposition applies.

## Why this is not Claim 33

Ordinary finite spacing asks that **all** spaces on `M` have only finitely many
indecomposables. Proposition 36 gives only finiteness of those spaces whose
structure map meets `L` trivially. The latter is exactly the condition that
the new extension layer is not already an extension over `Ā`.

The distinction is structural, not terminological:

- when the ideal is outside `rad A`, Gabriel–Roiter obtain an equivalence with
  an ordinary space category; geometrically this deletes a sink and is the
  source/sink-extension situation of Claim 34 (up to duality);
- when `S⊆rad A`, the subfunctor `L` is present and only the avoiding
  subcategory is controlled;
- Claim 33 assumes ordinary finite spacing and therefore cannot be applied to
  `M` from Proposition 36 without an additional argument.

The local catalog and a focused literature search found the
Roiter–Sergeichuk theorem only for ordinary finitely spaced modules, not a
multiplicative-basis theorem for a finitely `L`-spaced pair.

## The reduction algorithm and its limit

Gabriel–Roiter §4.4 gives a recursive reduction for a constrained pair. Choose
a proper submodule `N⊂M` contained in no current constraint. Replace the base
aggregate by the category of `N`-spaces, replace `M` by the corresponding
cokernel module, and enlarge the constraint set. The reduction functor is an
equivalence while the constraint set is nonempty and an epivalence when it is
empty. Their §4.5 uses this to enumerate indecomposable constrained spaces.

This is a promising finite-reduction mechanism, but it is not yet a basis
theorem: it does not say that bases selected at successive reductions lift to
one basis that is both multiplicative inside `Ā` and compatible with the
socle-extension functional.

## New common-theory target

The correct object beyond source deletion is a **flagged action problem**
`(M,L)`, not an ordinary module `M`. A useful theorem must simultaneously do
three things:

1. monomialize the aggregate action on `M`;
2. make `L` a coordinate submodule, so the avoiding condition is visible in
   the basis; and
3. choose the same morphism representatives needed for internal
   multiplication and for the minimal-ideal relation functional of Claim 4.

The characteristic-two marked form can enter at item 3: ordinary scalar
normalization of the action is characteristic-free, whereas a change in the
base law can survive at a loop-square site.

## Canonical implications

- Minimal-ideal induction and source induction are two cases of one Ext-space
  construction, separated by whether the ideal lies in the radical.
- The ordinary finitely spaced theorem is sufficient as a local theorem only
  in the source/sink case. Socle induction requires a constrained or flagged
  strengthening.
- The next conceptual proof target is to make the Gabriel–Roiter reduction
  basis-preserving and product-compatible, or to prove directly that the
  special pairs arising from representation-finite minimal ideals admit the
  flagged basis above.
