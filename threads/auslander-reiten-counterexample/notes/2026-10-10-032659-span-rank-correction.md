# Exact rank checks preserve the current ARC construction

Date: 2026-10-10T03:26:59+09:00
Agent: /root
Status: verified-computationally for the revalidated finite calculations

The existing 7708-dimensional ARC construction and its 15416-dimensional
symmetric consequence retain their recorded proved/agent status.
An API misuse was discovered while exploring further reductions:
`element_space(vectors).basis()` in the source-faithful QPA interface
retains dependent nonzero generators. Its length is not a general rank.
Zero-image tests remain valid, as does a rank-one test with only one
nonzero input; larger positive counts required correction.

Five durable ARC programs now select independent vectors using QPA's
exact membership solver. The [revalidation manifest](../../../results/auslander-reiten-counterexample/span-rank-revalidation.md)
records the commands, outputs, tests, and exact scope. All affected finite
assertions pass. The 7708 and 8536 certificates are unchanged, the
arbitrary-boundary arrow is injective of rank six, and every stored
invariant in the fourteen-mutation calculation is unchanged. The
corresponding all-degree proofs are not changed or upgraded in evidence
status. This was an error in the experiment code, not a Python-engine
defect, and did not authorize or require GAP.

The same misuse occurred in the shared two-term-complex helper while
preparing a null-homotopy ideal. It now uses the tested exact span routine.
No new mathematical conclusion is inferred from that maintenance fix.

## Canonical implications

The dimension record remains 7708 and the active target remains strictly
smaller. The finite mutation exclusions and arbitrary-boundary splitting
argument retain their stated scopes. Independent audits remain deferred.
