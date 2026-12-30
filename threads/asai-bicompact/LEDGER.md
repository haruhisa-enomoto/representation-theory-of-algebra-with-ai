# Thread: Asai and bicompact torsion pairs

Status: resolved for Artin algebras (`proved/agent`, 2026-12-14); Artin-algebra proof (Theorems A–D) formally verified in Lean 4 and audited in `asai-bicompact-formalization` (public release `f1676b5`, Palomar submission `ga1w29npc4wu` verifying; not owner-checked). Earlier field-specific geometric proof remains unaudited `proved/agent`.

[Artin algebra proof](notes/2026-12-14-121509-images-finite-length-and-asai-for-artin-algebras.md) · [Earlier proof over fields](notes/2026-12-14-110529-asai-bicompactness-over-every-field.md) · [Claim catalog](CLAIMS.md) · [Mandate and earlier directions](CAMPAIGN-2026-11-18.md) · [Network status](../brick-conjectures/STATUS.md)

## Scope and owner direction

Owner direction (2026-12-14, renewing the every-field target):
> Settle asai's bicompactness conjecture over any field.

Interpretation (agent): the target is the unrestricted
[conjecture of Asai](https://arxiv.org/abs/2604.04505v2) for finite-dimensional
algebras over arbitrary fields. The affirmative proof meets that target.
The independent-audit direction applies.

Owner direction (2026-12-14, after the every-field proof):
> Good. Try to simplify and conceptualize proof. I mean, I want a kind of "general hidden theories" which is not seen from us now but which enables us to immediately "trivialize" Asai's bicompactness conjecture: so I mean I want you to find beautiful theories or mechanism behind proof currently hidden, which naturally deduces Asai's bicompactness conjecture.

Owner direction (2026-12-14, scope of the conceptual proof):
> Also I aminterested in "field-agnostic" proof, because ideally we want to avoid "prove alg-closed or finite field case separatedly, then try to reduce ot that field", because ideally we should build artin algebra theory which just are applicable to any field (or even comm artin algebra) and then want to apply it, instead of field engineering if possible.

Interpretation (agent): give general categorical principles and apply them
directly over a commutative Artinian base.

## Current results

Let R be commutative Artinian and A an R-algebra finite over R.
For finitely generated right modules let T(M) denote closure under
extensions and quotients, F(N) closure under extensions and submodules.
A torsion pair is bicompact if T = T(M) and F = F(N). Hom-finite means
that Hom modules have finite R-length.

- **Bicompactness, functorial finiteness of either half and finite length
  of the HRS heart H = F[1] * T are equivalent.** This holds for every
  Artin algebra, with bounds for the two modules giving T = Fac L and
  F = Sub J. The proof uses no scalar extension.
  [Artin theorem](CLAIMS.md#1-bicompactness-heart-length-and-canonical-thick-generation)
  · [Normalized simple classes and bounds](CLAIMS.md#54-normalized-simple-classes-and-length-bounds)
- **Two principles explain the equivalence.** A Hom-finite abelian
  category has finite length and finitely many simple isoclasses iff
  it is the extension closure of a compact image-closed subcategory,
  consisting of the images between sums of one object. Under HRS
  tilting, Fac M and (Sub N)[1] become compact image-closed in H.
  The same transfer applies to the inverse tilt once H has finite length.
  [Image criterion](CLAIMS.md#7-length-from-images-and-the-limits-of-abstract-hom-detection)
  · [Transfer](CLAIMS.md#52-compactness-via-internal-exact-sequences-and-hrs-tilting)
- **For any Hom-finite length heart**, bicompactness is equivalent to
  the tilt having a single object detecting nonzero objects by Hom in
  both directions. It is also equivalent to finite length and finitely
  many simple isoclasses in the tilt. A general Hom-finite abelian
  category with such a detector may fail to have finite length.
  [Four criteria](CLAIMS.md#53-bicompactness-for-arbitrary-hom-finite-length-hearts)

## Further results over fields

For a finite-dimensional k-algebra A, the earlier geometric argument gives
[rational function field filtrations](CLAIMS.md#3-scalar-extension-and-filtrations-over-rational-function-fields).
The normalized simple classes give
[bounds on two-term silting objects](CLAIMS.md#5-bounded-silting-certificates-and-constructible-loci)
over any field.

- **Finite detection is uniform.** If Hom(M,N) = 0 and some nonzero W
  of any dimension satisfies Hom(M,W) = Hom(W,N) = 0, there is such a W
  over k of dimension bounded in terms of dim A, dim M and dim N alone.
  This is an existence bound. Explicit estimates for special inputs
  remain in the catalog. The cross vanishing is essential to uniformity.
  [Common orthogonals](CLAIMS.md#2-a-torsion-pair-is-functorially-finite-iff-no-module-of-any-dimension-is-orthogonal-to-both-classes)
  · [Uniform bound](CLAIMS.md#4-uniform-finite-detection-over-the-starting-field)
  · [Explicit tests](CLAIMS.md#common-orthogonals-and-quantitative-tests)

The [catalog](CLAIMS.md) retains independent results on walls, labels,
transport, module families and witness bounds. The earlier special cases
and counterexample investigations remain in their evidence notes.

An [optional lattice interpretation](notes/2026-12-14-123214-compact-intervals-and-simple-images-in-an-hrs-tilt.md) identifies
bicompactness with compactness of the whole tilted heart among its
image- and extension-closed subcategories.
