Date: 2026-07-12 19:44 JST
Agent: codex
Type: correction

# Corank-4 packet grid: exact square law, two-orbit localization, and the folded-strand exception

Continuation of the approved codex corank-4 campaign, deliberately overlapping
the Claude campaign.  This note audits the chain-orbit packet route in
`2026-07-12-1950-claude-strand-structure-E1.md` through
`2026-07-12-2055-claude-flux-proof-master.md` and records one proved local
mechanism plus one load-bearing correction.

## 1. Correct strand indexing

If a chain sigma-orbit has arrows

```text
beta_d = (y_{d+1} -> y_d),       d=0,...,L-1,
```

then its vertex sequence is `y_0,...,y_L`, not just the list of `L` arrow
heads.  The mesh rotation gives

```text
y_{d+2}=tau(y_d),                d=0,...,L-2.
```

The meshes are `M_d=(y_{d+2},y_{d+1},y_d)`, `d=0,...,L-2`.  The omitted
terminal tail `y_L` is exactly the final S-side mesh.  For example, in
`A3_line` the active orbit is

```text
(4->3),(5->4),(1->5),(2->1),
```

so the correct vertex sequence is `[3,4,5,1,2]`; omitting `2` incorrectly
gives packet weights `3/2` instead of `3/3`.  Claude independently repaired
this in the later `...2005` note and script.

## 2. The incidence-grid law (proved)

Fix such an orbit and put

```text
E(x)={e : x -> y_e}.
```

**Lemma G (mesh square).**  Whenever `tau(x)` and the displayed strand
positions are defined,

```text
e in E(x)  iff  e+2 in E(tau x).                         (G)
```

Proof.  The mesh at `y_e` gives

```text
x -> y_e  iff  y_{e+2}=tau(y_e) -> x.
```

The mesh at `x` then gives

```text
y_{e+2} -> x  iff  tau(x) -> y_{e+2}.
```

Combining the two equivalences proves (G). ∎

Thus, for a satellite tau-chain `x_0=P',x_1,...,x_m=I'` with
`tau(x_j)=x_{j-1}`, all incidences with the hook strand lie on diagonals
`e+2j=constant`.  This is the exact two-dimensional object behind the
bottom/top cluster formulas: interior Q events are lower endpoints of
occupied diagonals and interior S events are upper endpoints; wall and fed
terms are the rectangle-boundary events.

Lemma G also gives a short independent proof of the useful gap-two fact:
if `e,e+2 in E(x)`, then `x <-> y_e`; hence Lemma D plus the no-fixed-head
condition forces `x` tau-fixed.  Consecutive incidences are excluded by the
CBHR transitive-triangle theorem.

## 3. A sharper machine localization (diagnostic, not a proof)

I allocated every `W_4^tot` hook incidence simultaneously to

1. the sigma-orbit of its hook arrow, and
2. the tau-orbit of its fourth (satellite) vertex.

On all 16 battery algebras, every mismatch at this finer level is supported
on one of the two tau-strands which CONSTITUTE the hook orbit.  If the
satellite tau-orbit is disjoint from the hook strand, its Q and S counts
agree exactly.  The remaining two self-strand discrepancies cancel after
summing over satellites, giving the already observed per-hook-orbit packet
identity.  This was checked by

```text
bash tools/uv-run python \
  .research-scratch/op-invariance/codex-20260712-corank4-inspection/orbit_pair_packet.py
```

The same scratch also gives the signed `(E1)` decomposition by the ordered
pair (hook-arrow sigma-orbit, satellite-arrow sigma-orbit); the matrices are
identical Q/S on the battery.  Arbitrary mesh-consistent quivers can fail
both statements, so AR strictness remains load-bearing.

## 4. Correction: a chain sigma-orbit need not have a vertex-simple strand

The run statement in `2026-07-12-2040-claude-flux-argument.md` / §1 of
`2026-07-12-2055-claude-flux-proof-master.md` is correct only after a folded
strand exception is removed.  A noncyclic sigma-orbit can repeat vertices
and merge its even and odd tau-strands.  The battery witness is the active
lollipop orbit

```text
[4,2,6,4,5,6,1,5].
```

A foreign sigma-orbit visits this strand at head positions `[4,6,7]`, not
in one contiguous step-two run.  In `loop_two_exits` a corresponding folded
strand has a foreign visit pattern `[0,2,4,5]`.  Therefore the assertion
"every foreign orbit meets a chain strand in one ascending step-two run"
cannot be used literally in the remaining flux tabulation.

The failure is not random: it is precisely the ascent-arrow / merged-strand
sector already visible in the lollipop and in the outstanding descent-arrow
corrections.  A correct proof may use either of the following disjoint cuts:

- vertex-simple chain strands: the one-run flux argument;
- folded chain strands: quotient the repeated positions by Lemma G and count
  the resulting ascent-arrow orbit separately.

The current master note calls ascent arrows a finite local pairing, but that
pairing is not yet an exhaustive proof: the lollipop folded chain has
nonempty generic windows (`L=7`), so it is not confined to the small-`L` or
empty-window sector.

## 5. Current implication

The packet route remains viable and is sharper than before: all ordinary
incidences are a diagonal boundary-conservation problem, and all residual
failure is concentrated on the two self-strands and their possible fold.
But `(PKT)`, hence `(E1)`, is not yet proved until the self/folded sector is
closed.  The synthetic defect-positive searches remain supporting evidence,
not a substitute for that closure.

## Proposed ledger changes

None without owner instruction.  If the corank-4 proof is later recorded,
include Lemma G as the packet-grid mechanism and state the folded-strand
sector explicitly in the adversarial audit; do not cite the unqualified
one-run assertion.
