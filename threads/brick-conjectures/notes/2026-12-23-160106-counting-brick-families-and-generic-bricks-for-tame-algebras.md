# Counting brick families and generic bricks in the tame case

Date: 2026-12-23T16:01:06+09:00
Agent: Codex
Status: proved/agent

[Mousavand–Paquette](https://arxiv.org/abs/2209.05696v2),
TeX lines 924–932,
ask how two domesticity measures are related. We give the precise
counting identity and all finite profiles. Fix a tame finite-dimensional
algebra A over an algebraically closed field k. Count families by
the minimum needed to cover the isomorphism classes in question up to
finitely many exceptions. This avoids counting reparametrizations, further
open subsets or constant families.

Let b_d be the number of rational one-parameter families needed for
bricks of k-dimension d and g_d the number of generic bricks of
endolength d. Then

    b_d = g_d  for every d.

This holds separately in every dimension vector, using dimensions over
the endomorphism field for the generic vector. One can also grade by
composition length on both sides, by passing to the basic algebra.

Consequently the optimal bound per length is sup g_d. The number of
generic bricks is Σ g_d. In particular finite total m implies the bound
m, with equality for positive finite m exactly when all generic bricks
have the same length over their endomorphism fields. The total is finite
iff all sufficiently large dimensions contain just finitely many bricks
in each dimension. All finite profiles of nonnegative integers g_d with
g₁=0 occur even for **connected gentle** algebras. In particular a bound
of one permits arbitrarily large finite totals. The identity alone leaves
open whether a single tame algebra can have a bounded profile with
infinite support.

## Proof

Use [Crawley-Boevey, Tame algebras and generic modules](https://doi.org/10.1112/plms/s3-63.2.241),
Theorem 4.6, Lemma 5.2 and Theorems 5.4–5.6,
local text,
lines 835 ff., 926–937, 998–1010 and 1071–1156. Each generic module G
has a realization M free of rank its endolength over a localization R
of k[t]. There are finitely many generics in each endolength. Up to
finitely many exceptions in dimension d all indecomposables are obtained
as M⊗_R R/(t−λ)^h for some G of endolength d/h. If h>1 the nonzero
nilpotent given by multiplication by t−λ excludes brickness.
For h=1, infinitely many brick fibres occur exactly for generic bricks G,
by [Bautista–Pérez–Salmerón](https://arxiv.org/abs/2408.16127v2),
TeX
lines 243–265, 284–295 and 1971–1994. Brickness then holds on an open
by the endomorphism rank test. Generic bricks have rational endomorphism
field by the tame structure theorem.

These families cover and are pairwise different by Lemma 5.2(4) of
Crawley-Boevey. Each contributes infinitely many distinct classes by
Theorem 5.4. No irreducible one-parameter family can cover infinitely
many in two of them. Indeed the set of parameters meeting either
prescribed family is constructible by introducing change-of-basis
matrices. An infinite such set contains a cofinite open, and the
intersection of the two families in isomorphism classes is finite.
This proves minimality. The vertex ranks in a realization are the
ranks of the corresponding idempotent summands and are constant. This
proves the refined version. Equivalently in [the general
criterion](2026-12-23-160106-rational-brick-tameness-from-generic-bricks-and-two-incidence-tests.md) the second list is empty in the tame case.

## Realization of finite profiles

In dimension one a finite-dimensional algebra has only finitely many
simple classes. Given any nonempty finite list d₁,…,d_m with d_i≥2,
take disjoint acyclically oriented circuits of these lengths, each with
just one source and one sink. Length two uses parallel arrows. Glue the
sink of each to the source of the next, killing **all** compositions
through each identified vertex. This is a connected string algebra.
It is tame by the string and band classification. A cyclic word cannot
switch circuits through a node since its two letters there must go to
edges on the same side. Thus there is exactly one primitive band per
circuit, and its simple-monodromy family consists of bricks because
every vertex on that circuit is met once. Higher monodromy lengths
have nonscalar endomorphisms. Strings provide just finitely many
exceptions per dimension. This realizes the prescribed profile.

To obtain gentle algebras, take instead disjoint circuits joined by a
single new arrow from the sink of each to the source of the next.
At each end of a new arrow kill one of the two possible compositions,
allowing the other. The other relations are empty. This is gentle
and finite dimensional. A purported band could cross a new bridge
only by returning over it. At the circuit on the farthest side
visited it must go around the circuit, entering and leaving by
different edges. Both must compose with that bridge, whereas only
one does. Thus the bands and the profile are unchanged. The empty
profile is realized by k. This proves the realization assertion.

## Source comparison

The unfiltered parameter count in Crawley-Boevey's Theorem 5.6 sums
over divisors. For bricks only h=1 survives. The individual generic
brick test is due to Bautista–Pérez–Salmerón. The profile identity and
its use for the two measures above are deductions. The December 23
forward lookups for arXiv:2408.16127v2 returned five Semantic Scholar
and six OpenAlex results, seven combined, with pagination complete.
For the 1991 paper OpenAlex returned 188 results (191 reported)
with complete pagination, Semantic Scholar gave HTTP 429.
The related Mousavand–Paquette search is recorded in
[the special biserial count](2026-12-23-155016-counting-the-two-minimal-infinite-types-of-special-biserial-algebras.md#source-scope).
No claim of priority is intended.
