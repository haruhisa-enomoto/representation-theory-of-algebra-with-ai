# Defined Krull–Gabriel dimension forces relative finiteness

Date: 2026-09-12T04:22:02+09:00
Agent: /root
Status: proved/agent, using the identified literature inputs below

Let k be an uncountable algebraically closed field and A a
finite-dimensional k-algebra. Modules are right modules. Subcategories
of mod A are full, additive and closed under summands and isomorphisms.
A subcategory is countable if it has at most countably many
indecomposable isomorphism classes; finite type means finitely many.

**Theorem.** If the Krull–Gabriel dimension of A is defined, every
countable functorially finite subcategory R⊆mod A has finite type.
Consequently AUS-036 holds for A: every extension-closed functorially
finite C⊆mod A has finitely many indecomposable relative Ext-projectives
and finitely many indecomposable relative Ext-injectives.

The first assertion does not require rigidity or extension closure.
The second uses rigidity to supply countability. The algebra hypothesis
is essential to the scope proved here; this is not a full resolution
of AUS-036 over k.

## The two generic-module inputs

Write Def R for the smallest subcategory of Mod A containing R
and closed under products, filtered colimits and pure submodules.
Its Ziegler spectrum consists of its indecomposable pure-injective
modules, up to isomorphism, and is a closed subset of the ambient
Ziegler spectrum. A generic module is an infinite-dimensional
indecomposable module of finite length over its endomorphism ring.
Such modules are pure-injective.

Krull–Gabriel dimension is defined when the transfinite Serre
filtration of the coherent functor category reaches the whole category.
Starting from zero, each successor stage takes the objects of finite
length in the preceding Serre quotient, and limit stages take unions.
The hypothesis allows any ordinal value; it does not require a finite
ordinal. We use the coherent category for right A-modules, so the
left-module sources below are applied to A^op.

Two source statements apply:

1. If Krull–Gabriel dimension is defined, every infinite closed
   subset of the Ziegler spectrum contains a generic module.
   Over an algebraically closed field such an algebra is tame.
2. Over a tame finite-dimensional algebra over an algebraically
   closed field, every generic module has a commuting k(t)-action
   making it finite-dimensional over k(t).

The second statement is stronger than finite endolength. In
Crawley-Boevey's theorem a generic G has the form

```
G ≅ M ⊗_B k(t),      B=k[t,f(t)⁻¹],
```

where M is free of finite rank over B. This gives precisely the
commutative field action needed here. No analogous assertion about
arbitrary wild generic modules is being used.

## Proof of the theorem

Suppose R has infinite type. Covariant finiteness gives

```
Def R = lim R,
```

where lim R denotes filtered colimits of finite objects of R.
This was proved in the
[relative-approximation note](2026-09-12-002624-relative-families-are-functorially-finite.md#the-filtered-colimit-closure-is-definable):
choose a left R-approximation a_U:U→R_U for every finite U.
The conditions Hom(R_U,M)→Hom(U,M) surjective characterize
lim R and are coherent-functor vanishing conditions.

Every finite-dimensional indecomposable in R is pure-injective.
Hence Zg(Def R) is an infinite closed set. The first literature
input supplies a generic G∈Def R. It also gives tameness of A,
so the second input makes G a finite-dimensional A_K-module for
K=k(t), with its restriction belonging to lim R.

The geometric splitting theorem now applies: if R is countable
and contravariantly finite over an uncountable algebraically closed
field, and a finite A_K-module N restricts to lim R, then

```
N ≅ Q_K := K⊗_k Q       for some finite Q∈R.
```

This is Theorem 2 of the
[geometric-limit note](2026-09-11-234508-countable-approximation-categories-and-geometric-limits.md#finite-modules-over-extension-fields-in-a-filtered-colimit-closure),
with its regular-module hypothesis removed in the
[subsequent strengthening](2026-09-12-002624-relative-families-are-functorially-finite.md#a-strengthening-of-the-geometric-limit-obstruction).
Neither result assumes rigidity. The proof transports approximations
to K, proves projectivity of the restricted Hom functor using its
flat restriction and simple-functor Tor tests, and recovers the
module isomorphism inside lim R.

Applying it to G gives G≅Q_K. Here Q≠0, and a k-basis of K
identifies the restricted module with a direct sum of [K:k] copies
of Q. Since [k(t):k] is infinite, this contradicts indecomposability
of G. Thus R has finite type.

For the AUS-036 assertion, the
[relative-approximation theorem](2026-09-12-002624-relative-families-are-functorially-finite.md)
proves that P(C) and I(C) are both functorially finite. Both are
rigid. Over an algebraically closed field there are only finitely
many rigid isomorphism classes in each fixed dimension: vanishing
of Ext¹ makes the change-of-basis orbit open in its irreducible
component, and the module variety has finitely many components.
Thus both relative families are countable. The first assertion
applies to each of them and proves the conclusion. ∎

## Exact sources and the constructibility distinction

Kevin Schlegel, *Constructible Subcategories and Unbounded
Representation Type*, with an appendix by Andres Fernandez Herrero,
[arXiv:2507.22192v1](https://arxiv.org/abs/2507.22192v1),
local `references/items/arxiv/2507.22192v1/source/main.tex`:

- Lines 683–688 define Krull–Gabriel dimension and prove the lemma
  labelled `geaan`: an arbitrary infinite closed set in the Ziegler
  spectrum contains a generic when that dimension is defined.
- Line 691 states defined Krull–Gabriel dimension implies tameness
  over an algebraically closed field, citing Krause's *The Spectrum
  of a Module Category*, Proposition 8.15.
- Line 675 uses the tame generic's finite free parameter bimodule
  and cites Crawley-Boevey, printed page 242.

The lemma's proof removes the isolated finite-dimensional points,
chooses a minimal nonempty closed subset, and obtains an endofinite
point from the corresponding maximal Serre quotient. The alternative
of dense subobject chains is incompatible with defined Krull–Gabriel
dimension. The lemma itself and the following tameness statement
have the exact scope used above.

Schlegel's relative Brauer–Thrall theorem imposes constructibility,
meaning vanishing of one coherent functor. That theorem is not used
here. Def R may require an infinite set of coherent conditions.
The proof instead uses the lemma for arbitrary closed subsets,
Crawley-Boevey's theorem, and our geometric splitting argument.

William Crawley-Boevey, *Tame algebras and generic modules*,
Proceedings of the London Mathematical Society (3) 63 (1991),
241–265: the unnumbered theorem on printed page 242, item (1),
gives the parameter bimodule for every generic. PDF page 2 also
states the left-module convention. Apply it to A^op.

The source catalog already contained the Benson original
`[local literature archive: ci/crawleyboevey/tame-algebras-and-generic-modules.pdf]`
and reusable text `references/derived/text/crawley-boevey-tame-generic.txt`.
The load-bearing theorem was visually verified using

```text
uv run python tools/render_pdf_pages.py --pdf [local literature archive: ci/crawleyboevey/tame-algebras-and-generic-modules.pdf] --pages 2
uv run python tools/reference_metadata.py --item external:crawley-boevey-tame-generic
```

The retained image is
`references/derived/pages/tame-algebras-and-generic-modules_p2.png`.
No direct extraction command or source-original modification was used.
The literature ingredients have the checked scopes stated above;
their combination with Claims 35–37 is an agent proof. No independent
review, owner check or novelty claim is asserted.

## Canonical implications

Claim 43 records the stronger countable-subcategory theorem and its
AUS-036 consequence. Over the fields considered, a counterexample
must have undefined Krull–Gabriel dimension, as well as representation
dimension at least four by Claim 40.

For any tame A, even without the Krull–Gabriel hypothesis, the same
splitting argument excludes every generic from Def R for a countable
functorially finite R. What remains unproved there is that infinite R
forces a generic into this closure. For general A, both generic
existence in the closure and a suitable commutative field action
remain unavailable. No implication from tameness alone or from
finite endolength alone is asserted.

AUS-036 and the full-resolution goal remain active and unresolved.
No numerical computation, `data/` output or manuscript edit was made.
