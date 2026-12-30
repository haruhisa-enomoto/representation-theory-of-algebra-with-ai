# Thread: terminal-term ideas conjecture campaign

Status: resolved (proved/agent)
Active mode: completed full-resolution campaign
Last updated: 2026-10-01T23:03:15+09:00 by /root (paper attribution only)
Claim catalog: inline
Active state: none (completion handoff in [`ACTIVE.md`](ACTIVE.md))
Campaign contract: [CAMPAIGN.md](CAMPAIGN.md)

## Paper attribution — 1 October 2026

The purity paper’s v2 still states the lattice target as a conjecture; the agent resolution remains separately attributed. The AR-bijection paper’s new Coxeter statement has an additional hypothesis.

Statement and version comparisons: [armap](../homological-implications/notes/2026-10-01-230025-recent-paper-attributions.md#armap); [purity](../homological-implications/notes/2026-10-01-230025-recent-paper-attributions.md#purity). Proofs were not audited in this update.

## Owner direction

Use an idea similar or analogous to arXiv:2608.03856v1 to prove any
conjecture. The owner authorized a new thread and the campaign protocol, then
clarified on 2026-08-05 that the campaign is not restricted to the first
selected conjecture: it may pivot freely, and substantial targets should be
kept in separate threads.

## Conventions

- A strand is a dedicated mathematical thread with one conjecture target or a
  tightly scoped bridge theorem.
- `active`, `watch`, and `parked` below describe campaign allocation, not
  durable owner priority or a change to another thread's owner-set status.
- “Analogous” is interpreted by the load-bearing mechanisms listed in
  [CAMPAIGN.md](CAMPAIGN.md), not by superficial use of the same terminology.

## Current theory map

The source paper proves that a well-defined bijective terminal-projective map
forces the Auslander condition. Its decisive mechanism has now been
abstracted further: terminal terms need not be indecomposable and no matching
is required; collective coverage of all indecomposable projectives suffices.
That theorem is
[`bounded-poset-coxeter-converse:1`](../bounded-poset-coxeter-converse/CLAIMS.md).

The first strand was the bounded-poset Coxeter converse, Question 5.3 of
Klász--Marczinzik--Thomas. The coverage theorem reduces its open direction to
a combinatorial terminal-injective coverage statement, but Euler cancellation
blocks the naive pointwise pivot/terminal identification.

The odd-Ext strand produced a short resolution-layer proof, but a corrected
literature search found that Shen's arXiv:2607.17497v1 had already settled the
conjecture before the strand opened. It is therefore a method success but not
an eligible campaign resolution. Allocation returns to the bounded-poset
Coxeter converse while other genuinely open targets are compared.

A subsequent exact audit also closed the apparent echelonmotion candidate:
arXiv:2604.02146v1 had already proved the conjecture for every acyclic
Auslander-regular algebra. The related but genuinely open conjecture that a
finite lattice with a pure minimal injective coresolution is distributive now
has its own strand and is now proved at full scope by
[`pure-injective-lattice-distributivity:2`](../pure-injective-lattice-distributivity/CLAIMS.md).
The proof chooses a maximal point outside a principal filter to force an
injective occurrence in `I^1`, then converts the two branches of a forbidden
diamond or pentagon into an interval submodule of grade at least two. This
contradicts purity and completes the umbrella campaign.

## Strand map

| Strand | Campaign state | Present leverage | Pivot signal |
|---|---|---|---|
| [`odd-ext-nakayama`](../odd-ext-nakayama/LEDGER.md) | closed / ineligible | Shen, arXiv:2607.17497v1, already proved a stronger statement; the strand also found a short independent split-case proof | None; retain as method evidence, not campaign completion |
| [`bounded-poset-coxeter-converse`](../bounded-poset-coxeter-converse/LEDGER.md) | open / campaign no longer allocated | Terminal coverage converts Coxeter pivot surjectivity into Auslander regularity | Its extremal Euler-cancellation gap remains a separate open problem |
| [`pure-injective-lattice-distributivity`](../pure-injective-lattice-distributivity/LEDGER.md) | resolved / campaign completion | Maximal outside-filter occurrence plus a wrong-grade interval submodule proves the conjecture over every field | None |

## Durable claims

This umbrella owns no mathematical claim. Claims remain in their dedicated
strands so that provenance and exact scope are not duplicated.

## Completion

The campaign completion condition is met by the proof of the
Gottesman--Klász--Kleinau--Marczinzik lattice conjecture. The target was open
when its strand began, the proof covers every finite lattice and every field,
and the extremal occurrence step is materially analogous to the terminal-term
method specified in the campaign contract.

Other strands retain their own factual statuses. In particular, the
bounded-poset Coxeter converse remains open; campaign completion does not
resolve or close that thread.
