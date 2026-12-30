# Periodicity beyond locally finite fields: allocation and source check

Date: 2026-09-08T21:20:02+09:00
Agent: /root; source audit by /root/phantom_presilting
Status: open; union allocation 40, second classical working target

## Exact target and authority

Under the owner's September 8 classical campaign, the lead selects
k=an algebraic closure of F_2(t) and the following target:

    For every finite-dimensional k-algebra A, if
    Omega_(A^e)^n(A) is isomorphic to _1 A_phi for some n>0,
    phi in Aut_k(A), then Omega_(A^e)^m(A) is isomorphic to A
    for some m>0.

Here A^e=A tensor_k A^op, and the isomorphisms are actual bimodule
isomorphisms. A complete proof over this entire field scope, or a certified
counterexample over it, discharges this allocation. A result for a proper
algebra subclass does not. Boundedness, allocation 39, remains unresolved.
The historical union now has 40 allocations and 29 resolutions; classical
resolutions remain zero. The active unbudgeted goal is unchanged.

The owner explicitly included Periodicity in the classical pool and allowed
free pivots and substantive field choices. This allocation uses that newer
mandate; the former parent proof campaign keeps its own disposition.
Extension remains assigned elsewhere. The source exclusion in standing research conventions
and the exclusion of the automatic locally finite field argument persist.
No new thread, manuscript work or external correspondence is authorized here.

This field does not force torsion automatically: t has infinite
multiplicative order, and x->t x is an infinite-order automorphism of
k[x]/(x²). It is not asserted to be that algebra's syzygy twist.
Positive characteristic removes the independent unipotent obstruction
once arrow monodromy is torsion, by claim 2.

## Eligibility and exact primary sources

The existing ledger and two prior Periodicity claims contain no resolution
of this scope. The newer higher-product diagnostic is also not a resolution.
The focused source and forward-citation checks below leave the target
apparently open; provider gaps prevent an exhaustive literature claim.

Aaron Chan, Erik Darpö, Osamu Iyama and René Marczinzik,
*Periodic trivial extension algebras and fractionally Calabi-Yau algebras*,
[arXiv:2012.11927v4](https://arxiv.org/abs/2012.11927v4),
Ann. Sci. Éc. Norm. Supér. 58 (2025), 463--510,
[DOI 10.24033/asens.2610](https://doi.org/10.24033/asens.2610),
local `references/items/arxiv/2012.11927v4/source/arxiv-source.tex`:
TeX239--246 states the exact question, and TeX589--604 gives the actual
bimodule convention and finite-outer-order criterion. TeX650--667 gives
the simple-periodicity equivalence with its separability and stable-category
conventions; the allocation uses the actual bimodule statement above.

Johanne Haugland and Mads Hustad Sandøy,
*Higher Koszul algebras and the (Fg)-condition*,
[arXiv:2503.14098v2](https://arxiv.org/abs/2503.14098v2),
revised August 26, 2026, local
`references/items/arxiv/2503.14098v2/source/main.tex`, still states the
conjecture at TeX724--726. Its formality and center arguments at
TeX482--491 and567--575 require additional hypotheses; Fg is already
equivalent to periodicity on the twisted-periodic stratum. These results
supply no characteristic-two resolution.

Gustavo Jasso and Fernando Muro, with an appendix by Bernhard Keller,
*The Derived Auslander--Iyama Correspondence*,
[arXiv:2208.14413v6](https://arxiv.org/abs/2208.14413v6),
May 12, 2026, [DOI 10.1090/jams/1079](https://doi.org/10.1090/jams/1079),
local `references/items/arxiv/2208.14413v6/source/main.tex`:
TeX140--174 retains an invertible twisted bimodule in the correspondence.
TeX240--282 supplies universal Massey classes and the Hochschild--Massey
bracket differential; characteristic two uses the Gerstenhaber square,
not division by two. TeX518--579 and5643--5673 construct the corresponding
doubly infinite skew model and twisted unit. These are tools to examine,
not a theorem bounding the twist's outer order. Their model must also be
distinguished from the nonnegative Ext algebra of the simple modules.

## Search coverage and preserved source metadata

The local catalog was checked before discovery. Uncapped helper runs were:

    uv run python tools/reference_citations.py arxiv:2012.11927v4 --json
    uv run python tools/reference_citations.py doi:10.24033/asens.2610 --json
    uv run python tools/reference_citations.py arxiv:2503.14098v1 --json

OpenAlex returned five citing works for the CDIM preprint and one for its
separate journal target; the latter supplied Jasso--Muro. These pages were
exhausted. No returned scope indicated a full resolution. The Haugland--
Sandøy title did not resolve at OpenAlex. Semantic Scholar returned HTTP429
on all three runs, and the Google Scholar link returned HTTP403. Focused
public searches and the current primary arXiv pages found no settlement.
The updated Haugland--Sandøy source was fetched with the repository helper.

The CDIM catalog item had imported a DOI from a cited bibliography entry.
Its DOI and venue were corrected from the primary SMF publisher record,
and refreshed with `uv run python tools/reference_metadata.py --item
arxiv:2012.11927v4`. Source originals were preserved. No data/ output
was produced by this literature check.

## First attack and exact remaining gap

The initial mechanism uses the full minimal higher multiplication structure
of the simple-module Ext algebra. Claim 3's diagonal identity excludes a
skew model that passes bounded-growth and ordinary PI tests. The next step
is to retain all higher products, the ordinary finite Koszul dual, and the
actual normal periodicity operator together.

Two concrete checks have begun: establish generation of the higher Ext
spaces from degree one using negative-degree acyclicity of the completed
dual; and transfer to a strictly torus-equivariant model after removing
the unipotent part of the twist. Neither invariant periodicity classes
nor equivariance alone imply centrality. The unresolved assertion is that
the remaining action on arrow spaces has finite order modulo vertex gauge.
No claim of centrality or outer torsion is imported from the new sources.
