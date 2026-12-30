# The Burch-ring exclusion does not require Cohen–Macaulayness

Date: 2026-10-27 22:22:44 JST
Agent: /root
Status: proved/agent application of precise literature results. Not
independently audited or owner-checked. This is a literature-scope
improvement for the campaign, not a novelty claim.

## Conclusion

Every commutative Noetherian local Burch ring satisfies ARC. If such a
ring R is not Gorenstein, every finite M with Ext_R^i(M,R)=0 for all
i>0 is free. Neither statement requires R to be Cohen–Macaulay.

Here Burch has the Dao–Kobayashi–Takahashi definition: after completion
and quotienting by some maximal regular sequence, the ring has a
regular local presentation by an ideal J satisfying q(J:q)≠qJ.
This is distinct from requiring the coefficient ring S in a quadratic
cover to be Burch; the [cover argument](2026-10-27-222244-quadratic-covers-along-burch-ideals.md)
requires its ideal I to be Burch in S.

## Resolving-generation argument

Let t=depth R. Dao–Kobayashi–Takahashi prove that, for every finite
R-module M of infinite projective dimension, Ω_R^t k belongs to
res_R M, the smallest subcategory containing R and M and closed under
finite sums, direct summands, extensions and kernels of epimorphisms.
Their proposition explicitly assumes a Burch local ring of depth t,
without a Cohen–Macaulay hypothesis.

The category

    C={X finite over R : Ext_R^i(X,R)=0 for every i>0}

is resolving, by the long exact sequences for Ext. Suppose M∈C is
nonfree. A minimal finite free resolution would have a nonzero final
regular-target Ext, so pd_R M is infinite. The proposition puts
Ω_R^t k in res_R M⊂C. Thus Ext_R^j(k,R)=0 for every j>t. The Bass
criterion for finite injective dimension makes R Gorenstein. This
proves the asserted freeness conclusion when R is not Gorenstein.

In the Gorenstein case the same source proves that a Burch ring is a
hypersurface. ARC for this case is already covered by the precisely
matched Cohen–Macaulay Burch result in the earlier source note (or by
the standard hypersurface theorem). Combining the two cases gives ARC
for every Burch local ring.

## Exact source scope and attribution

H. Dao, T. Kobayashi and R. Takahashi, *Burch ideals and Burch rings*,
[arXiv:1905.02310v3](https://arxiv.org/abs/1905.02310v3), local source
`references/items/arxiv/1905.02310v3/source/arxiv-source.tex`:

- Lines 365–368: Burch-ring definition, using depth and a maximal
  regular sequence, without assuming Cohen–Macaulayness.
- Lines 790–792: a local ring is Burch and Gorenstein exactly when it
  is a hypersurface.
- Lines 1423–1427: resolving-generation proposition, source label
  `r1`, with Ω_R^t k in res_R M for pd_R M infinite.

T. Kobayashi and R. Takahashi, *On the ubiquity of uniformly dominant
local rings*, [arXiv:2603.10810v1](https://arxiv.org/abs/2603.10810v1),
local source `references/items/arxiv/2603.10810v1/source/ubiq25_arXiv_.tex`:

- Lines 150–158 explicitly discuss ARC for depth-zero Burch quotients
  and Tor/Ext-friendliness for Burch rings in general.
- Lines 1213–1215 define those two friendliness conditions; the Ext
  condition says eventual Ext vanishing forces finite projective
  dimension of the first argument or finite injective dimension of
  the second.

The explicit Cohen–Macaulay theorem of Holanda–Miranda-Neto retains
its `proved/literature` status and attribution in the [earlier note](2026-10-27-200322-burch-truncations-and-ext-freeness.md).
The broader statement here is already supported by these generation
and friendliness results; it is not presented as a new Burch theorem.

## Canonical implications

Claim 60 now records the full Burch-ring scope, with this argument and
its source provenance. Non-Cohen–Macaulay Burch rings are not an escape
from that exclusion. The thread's full local-ring goal remains open.
