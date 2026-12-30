Date: 2026-07-12 00:51 JST
Agent: codex
Type: correction

# Correction: arbitrary optimum packet-depth histograms withdrawn

This corrects only the minimum-cost depth-distribution sentences in
`2026-07-12-0035-codex-residual-linkage-packets.md` §5. The proved
Filter-Top Rigidity theorem, the `n-3` third-fiber corollary, every local
rank-one/rank-two count and motif, the 181/183 recut count, the 121/183
strict-collision count, aggregate excess 454, and all three fixed witnesses
are unchanged.

## What was wrong

The collision objective gives baseline edges cost 0 and other rank-2--3
covers cost 1. It determines the minimum **cost**, but can have several
minimum-cost perfect matchings. The original note reported the packet-depth
histogram of one solver-selected optimum as if it were reproducible.

The two hash-recorded fresh runs expose the tie:

- raw v1 selected all-source depths `{1:2810,2:1842,3:315,4:5}`;
- raw v2 selected `{1:2813,2:1837,3:316,4:6}`.

They agree on every solver-invariant value retained in the artifact:
minimum costs, individual-shortest lower bounds, strict excesses, local
stuck-source shortest packets, motif/deviation distributions, and fixed
witnesses. The arbitrary-optimum all-source histogram is therefore
withdrawn. The stuck-source distribution inside one global optimum is also
withdrawn despite agreeing in these two runs, because its invariance was not
proved or canonically verified. The strict witness case 17537 retains only
its invariant data: residual demand 5, individual lower bound 9, minimum
total cost 10.

## Durability repair

`experiments/wide-sperner/residual_linkage_packet_census.py` is now read-only
with respect to the paired JSON and Markdown artifacts. Its advertised
default command freshly recomputes all 837 cases and compares every retained
aggregate, motif/deviation distribution, and deterministic witness against
the compact v1 JSON; it never replaces that JSON with a different schema.
An optional `--emit-computed` mode may write a migration report only to a
non-artifact path.

This correction was established offline from the two existing raw outputs,
whose SHA-256 hashes are recorded in the paired JSON. No fresh owner-applet
rerun was possible: the execution-approval quota rejected the requested
rerun, and no workaround was attempted. A future fresh default run is still
needed to exercise the promoted verifier end-to-end; the correction itself
does not depend on such a run.

## Proposed ledger changes

- If the residual-packet census is consolidated, omit both arbitrary global
  optimum depth histograms and retain only the invariant collision costs and
  local shortest-packet distributions.
- No change to the proved theorem, open local conjectures, or MAIN
  CONJECTURE status.
