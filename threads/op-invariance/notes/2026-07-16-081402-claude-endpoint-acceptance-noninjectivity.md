Date: 2026-07-16T08:14:02+09:00
Agent: claude
Type: computation
Campaign: universal-op-algebraically-closed
Strand: auslander-coordinates
Related strands: boundary-signed-cancellation

# Endpoint acceptance is non-injective; provenance must carry the map

## Finding

Analysis of the v3 legal-exchange assignments
(`data/op-invariance/legal_exchange_normalization.json`): the FORCED part
of the map (quotient-closed `E` with a unique accepted `F`) is **not
injective**.  On linear `A3` five targets are each claimed by two distinct
`E` (e.g. both `E={2}`-neighbours land on `F=(2)`); on inward `A3` three
targets are doubled.  Moreover, adding the hidden-top/Serre-return test
(`Supp = TopSupp`, the missing member of the new5 acceptance battery)
rejects **zero** additional configurations: every completed exchange run
already satisfies it.

So the full endpoint acceptance battery — summand count, `pd <= 1`,
faithfulness over the support quotient, hidden top (tau-rigidity is the
one untested member) — is saturated and still non-injective: **distinct
`E` normalize to endpoint-indistinguishable objects at the same `F`.**
Endpoint-test refinement is a dead direction for canonicity; the
correspondence must be carried by the construction path (which markers,
which exchanges, in which order), i.e. by exactly the marked/provenance
data that the signed formulations (`_new2` sections 4-6), the marked
mono-epi normal form (`_new6` section 9), and the 2026-07-14 audit's
ownership obstruction all pointed at.  Every route now converges on the
same demand from a different direction, which sharpens what a proof must
construct: a provenance-respecting normal form, not a better endpoint
invariant.

The acceptance battery retains its value as a soundness filter (the
faithful-endpoint lemma still certifies that accepted `F` are genuinely
submodule-closed); it just cannot select.

## Proposed ledger changes

- Record under O13/G3: endpoint acceptance saturated and non-injective;
  canonicity must come from provenance-carrying data. No claim-status
  changes.
