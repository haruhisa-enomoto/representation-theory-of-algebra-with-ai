# Parallel homological conjecture proof campaign record (claude)

Status: dormant / legacy proof umbrella (unrestricted & unrestricted Ω-finite Extension refuted; `GBC_all` refuted over every field; elementary Ω-finite Extension open)
Date: 2026-08-07T21:01:42+09:00
Last updated: 2026-12-31T20:01:29+09:00 by Codex
Agent: claude

## Objective

Prove at full recorded scope at least one conjecture of
`threads/homological-implications/LEDGER.md` that is currently open.  The
terminal condition is a proof, not a refutation.  This campaign runs in
parallel with, and independently of, the codex umbrella campaign in
`threads/homological-conjecture-proof-campaign/`; the independence rules are
in this thread's [LEDGER.md](LEDGER.md).

## Route history

| Target | Result in this campaign | Decision |
|---|---|---|
| Gorenstein bimodule conjecture (`GBC_all`) | parked (subsequently refuted over every field via `hexagon:2612.03817v1` / `PALOMAR-2026-12-24-000158`) | Owner directed a pivot on 2026-08-07 after the routes reached symmetric Tachikawa II and relative Yamagata dominant-dimension obstructions |
| Extension conjecture (`EC_all`) | refuted in char 0 and (with finite pd) over `𝔽₂` (`fd-atlas-problem-resolution:86`) | Owner reallocated it on 2026-09-02, then narrowed work to Ω-finite Extension; unrestricted Ω-finite case is refuted over `𝔽₂`, leaving only the elementary Ω-finite case open (dormant) |

## Current candidate route

The original target was the Extension conjecture: if a simple module S has
Ext¹(S,S) nonzero, then Extⁱ(S,S) is nonzero for infinitely many i.
The owner's latest task is its Ω-finite case, where the syzygies of S
involve only finitely many isomorphism classes of indecomposable summands.
The [audited counterexample](../extension-conjecture-proof/notes/2026-11-30-213851-tang-extension-counterexample-audit.md) refutes the full conjecture. The [syzygy proof](../extension-conjecture-mechanism/notes/2026-11-30-215653-projective-dimension-and-the-auslander-reiten-conditions.md#why-passing-to-syzygies-cannot-produce-an-arc-witness-here) excludes the Ω-finite hypothesis for its marked simple. The restricted problem and the proof-only umbrella remain open.

The [ledger](LEDGER.md#current-result) owns the current state. The December legacy update proves [Extension for level-two corners and approximation classes](notes/2026-12-31-200129-approximation-and-a-finite-projective-dimension-test-for-extension.md) and [reduces the elementary Ω-finite case to finite fields](notes/2026-12-31-200129-the-finite-syzygy-diagram-descends-to-finite-fields.md) at proved/agent status. The latter note corrects the round 54 graph and cap statements. The [round 56 criteria](notes/2026-09-02-135044-cycle-theorems-and-coordinate-minimal-loop-powers.md) remain valid under their splitting hypotheses. The unrestricted elementary Ω-finite assertion remains unresolved. This dormant record retains the September 2 proof-only direction.

## Historical opening route: Gorenstein bimodule conjecture

The original target was `GBC_all`: a finite-dimensional algebra whose regular
bimodule is Gorenstein-projective over the enveloping algebra is
self-injective (Cruz--Marczinzik, arXiv:2508.18398v1, TeX lines 1095--1103).
The source proves, at fixed algebra,

```text
GBC(A) <=> (NC(A) or TC1(A)) <=> TFAR(A)      (TeX lines 1111--1155)
FDC(A) => GBC(A)                              (TeX lines 1173--1180)
```

with `TFAR` from arXiv:2404.02274v1 (TeX lines 225--246 and 474--486).

Round 1 (closed 2026-08-07) grounded the target and produced the working
reduction: `GBC(A)` is equivalent to `(H1) domdim A = infinity` plus
`(H2) Ext_A^i(D(A),A) = 0 (i>=1)` forcing `D(A)` torsionless, and under
the hypotheses the canonical bimodule `V = Hom_A(D(A),A)` is
infinity-torsion-free.  See the
[grounding note](notes/2026-08-07-210918-gbc-grounding-and-torsionless-reduction.md).
It also corrected the opening hardness estimate: GBC contains the open
generator-relative TC2 statement over symmetric algebras via the
gendo-symmetric stratum.

Round 2 subsequently checked the literature boundary and produced a
trace-ideal reformulation. Later rounds and the pivot to Extension are
recorded in the [ledger](LEDGER.md#target-history); the opening route
above is historical, not the current allocation.
