Date: 2026-07-12 20:50 JST
Agent: codex
Type: handoff

# Paused corank-four campaign: Codex results, packet repair, and exact remaining gates

Owner paused the two-agent corank-four campaign in favor of an ultra/code
orchestration attacking the problem from many sides.  This note preserves the
full Codex state.  **No corank-four theorem is claimed.**  The last audited
status is `2026-07-12-2032-codex-corank4-settlement-audit.md`: Claude's assembly
was not a proof because R10, the packet boundary table, and Lemma X''' were
load-bearing gaps.  A new uncommitted Claude note
`2026-07-13-0030-claude-R10-complete-proof.md` appeared during this handoff; it
claims to repair R10 and the period-two clause of X'.  Codex has read but not
adversarially audited that new proof.  Even if it passes, the packet self/fold
sector and X''' remain.

## 1. Codex proof/correction package already written

The following session-owned notes contain the reusable mathematical work.

1. `2026-07-12-2012-codex-configuration-fixed-neighbor-lemma.md`:
   Lemma CF for Riedtmann configurations; compression of the 96 cyclic
   hookless patterns to `F1/F2/A` and the cyclic doubles to `D1/D2`.  The
   four-plus-three shape compression is diagnostic until its short exhaustive
   hand typology is written.
2. `2026-07-12-2014-codex-cyclic-endpoint-slide.md`: mesh propagation of the
   ascent strip.  **Do not cite its unconditional endpoint-reflection claim**;
   it is corrected by the next note.
3. `2026-07-12-2018-codex-ascent-reflection-correction.md`: a mesh-consistent
   aligned strip has signed correction `0/1`, so mesh propagation alone is
   insufficient; positive/strict AR realizability is load-bearing.
4. `2026-07-12-2025-codex-ascent-overhang-lemma.md`: Lemma AO.  Composition
   lengths and strict wall defects force the alternative branch to overhang
   the injective end.  Consequently the ascent hookless type `A` and the
   cyclic double types `D1/D2` cancel strip-by-strip, including short strips.
5. `2026-07-12-2027-codex-fixed-run-cyclic-balance.md`: conditional on the
   displayed complete visiting-run model, the fixed-center signed correction
   is `0` at both ends for partner period two and `+1` at both ends for period
   at least three.  Together with CF/AO this is the preferred **signed cyclic
   correction** route if the unconditional hook-law route becomes awkward.
6. `2026-07-12-2032-codex-corank4-settlement-audit.md`: exact audit failure of
   the claimed assembly, including the pre-R10 checker output (24 violations)
   versus the post-filter output (0).

Earlier committed Codex notes in the same campaign prove the acyclic hook
reduction, the exact mesh-square law G, the decorated-run Lemma DR, the HPR
scope correction, and the synthetic B4 counterexample showing that arbitrary
mesh translation quivers are too broad.  Commit `c9ff38b` is the prior Codex
campaign checkpoint; commit `7d2c782` is the settlement audit.

## 2. Exact derivation of the simplified packet identity

This was obtained after the audit and repairs one criticism of the assembly.
Let a chain sigma-orbit have heads `y_0,...,y_L`, with

```text
y_{e+2} = tau(y_e),             E(s)={e : s -> y_e}.
```

Assume `L>=5`; the short cases still need their explicit wall table.  Put

```text
p_e = |P cap N^-(y_e)|,         i_e = |I cap N^-(y_e)|.
```

For a projective satellite, Lemma S1 says its incidence positions have gaps
at least three.  Therefore every incidence is a cluster bottom and the exact
formula of `2026-07-12-2025-claude-pkt-conservation-law.md` gives

```text
sum_{s in P} Q_s
 = sum_{e=2}^{L-2} p_e
   + |P| - p_{L-3} - p_{L-2}
 = |P| + sum_{e=2}^{L-4} p_e.                         (Qwall)
```

The same argument at the injective end gives

```text
sum_{s in I} S_s
 = sum_{e=0}^{L-4} i_e + |I| - i_0 - i_1
 = |I| + sum_{e=2}^{L-4} i_e.                         (Swall)
```

Define the two nonwall boundary sets

```text
F_Q = {s notin P : E(s) meets {L-5,L-4},
                    E(s) misses {L-3,L-2}, s != y_{L-3}},
F_S = {s notin I : E(s) meets {2,3},
                    E(s) misses {0,1}, s != y_3}.
```

Since `|P|=|I|`, the chain packet identity is **exactly**

```text
(FLX')  sum_{e=2}^{L-4} p_e + |F_Q|
      = sum_{e=2}^{L-4} i_e + |F_S|.                  (1)
```

Thus the assembly did not invent a false formula; it omitted this derivation.
The longer `(FLX)` with boundary multiplicities and overlap terms is simply
the inclusion--exclusion expansion of the two finite sets `F_Q,F_S`.

## 3. What the diagonal/DR proof really gives

For a satellite tau-chain `x_0,...,x_m` with `tau x_j=x_{j-1}`, Lemma G
turns its incidence matrix into diagonals:

```text
x_j -> y_e   iff   x_{j-1} -> y_{e+2};
```

equivalently each occupied cell has constant `d=e+2j`.  On a vertex-simple
hook strand, for a satellite tau-orbit disjoint from the two hook strands,
consecutive and distance-two occupied `d`'s are excluded by CBHR/Lemma D,
and a distance-three pair makes a sectional three-cycle.  Hence occupied
diagonals are separated by at least four.  Equations `(Qwall)`--`(Swall)`
then count each diagonal crossing the central rectangle exactly once at
each of its two boundary descriptions: a projective endpoint or upper
crossing on Q, an injective endpoint or lower crossing on S.  This proves
the generic **external-satellite, vertex-simple** packet sector.

A tau-fixed satellite has incidences at distance two, so both miss
conditions in `F_Q,F_S` fail and its contribution to `(1)` is `0=0`.

The proof above deliberately does not claim the folded/self sector.  In a
folded strand, the putative distance-three sectional cycle can become
nonsectional through a repeated hook vertex; and when the satellite tau-orbit
is one of the two strands constituting the hook orbit, the same identifications
are intrinsic.  This is exactly the remaining packet obstruction.

## 4. Corrected decorated-run diagnostic

Scratch file

```text
.research-scratch/op-invariance/codex-20260712-corank4-inspection/
  dr_flux_table_probe.py
```

recomputes `(1)` on every recorded chain orbit with `L>=5`, decomposes all
head visits into Lemma-DR components, and separates the two self tau-strands
from external ones.  Current exact output is

```text
FLX mismatches 0 crossing mismatches 0 fixed foreign crossings 0
external T mismatches 0 self T sum mismatches 0
self profiles [
 ((5,1,1,1),1), ((5,2,1,1),7), ((5,2,2,2),2),
 ((6,2,1,1),8), ((7,1,2,2),1), ((7,2,1,1),1),
 ((8,2,1,1),3)]
```

Here a crossing component has lower index at most `L-4` and upper index at
least `2`.  The experimentally correct formula is

```text
Q packet = S packet
         = (# crossing foreign DR components)
           + (1/2)(# crossing self DR components).      (2)
```

Thus the assembly sentence "every decorated run contributes one" is false
literally.  The two parity components of the hook orbit contribute **one as
a pair**.  Ordinary examples have two crossing self components and contribute
one; the folded lollipop strand

```text
[4,2,6,4,5,6,1,5]
```

has four crossing self components and contributes two.  Formula `(2)` held
on all recorded `L>=5` orbits, but it is diagnostic, not a proof.  The exact
remaining lemma is now:

> **Self/fold parity-pair lemma.** Crossing decorated components whose
> satellite tau-orbit is one of the hook orbit's two vertex strands admit a
> canonical parity pairing, including merged/folded strands, and each pair
> contributes one to both sides of `(1)`.

This is substantially sharper than the earlier undifferentiated DR table.
The small cases `L=2,3,4` still need to be appended explicitly after this
lemma.

## 5. Second promising packet coordinate system

The existing scratch

```text
.research-scratch/op-invariance/codex-20260712-corank4-inspection/
  e1_arrow_orbit_matrix.py
```

allocates each signed E1 monomial simultaneously to the hook-arrow sigma
orbit and the satellite-arrow sigma orbit.  On all 16 battery algebras the
entire ordered-pair matrix agrees Q versus S entry-by-entry (`direct 0` in
every row), which is stronger than the scalar packet identity.  The four
local signs are precisely `-q2,-q3,+q5,+q6`.  This suggests proving the
self/fold parity-pair lemma as an intersection-number identity for an ordered
pair of sigma-arrow orbits; it automatically retains multiplicity when a
vertex strand folds.  This route should be compared first against the
synthetic seed `93078` in `orbit_packet_synthetic.py`, where individual
packets are `4/5` and `5/4` but the global total cancels; strict AR
realizability must explain why that exchange cannot occur in isolation.

## 6. Current proof-status gates for the orchestrated attack

1. **R10 / cyclic hook law.** The new Claude note claims a complete length
   proof and retracts the old depth-two feasibility vector by adding the
   omitted codefect and tube mesh.  It needs an independent audit before
   promoting Theorem H.  The signed seven-shape route above remains an
   alternative that does not require excluding every hookless shape.
2. **Packet `W4tot=W4tot*`.** Generic external diagonals are handled; prove
   the self/fold parity-pair lemma `(2)` and the short wall table.  Do not cite
   the assembly's unqualified one-run sentence.
3. **Double/descent balance.** Lemma X''' remains only a mechanism in
   `2026-07-12-2320-claude-b4-balance-proved.md`; it is still load-bearing
   for Claude's `B4` formula.  The AO signed-correction package may couple
   this gate to the cyclic hookless additions instead of proving X''' as a
   standalone exclusion.
4. **Final assembly.** Only after all three gates have complete universal
   proofs should corank four be marked `proved/agent`; battery and constrained
   pattern checks remain supporting evidence.

## Proposed ledger changes

None while the owner pauses the campaign.  Keep row 29's rank-four status
`open`.  If the orchestrated attack succeeds, route every proposed promotion
through a new complete assembly and an audit independent of both the Claude
settlement note and this handoff.
