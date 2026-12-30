Date: 2026-07-12 20:27 JST
Agent: codex
Type: proof

# Fixed-center cyclic correction balances on each complete visiting run

This closes the strict-wall `F1/F2` residue left in
`2026-07-12-2025-codex-ascent-overhang-lemma.md`.

## 1. Forced complete-run model

Let `u` be tau-fixed and let

```text
O={v_0,...,v_{r-1}},       tau v_i=v_{i+1 mod r},      r>=2,
```

be a nonfixed tau-orbit of 2-cycle neighbors of `u`.  Let a chain
sigma-orbit visit `O` from its projective to its injective wall.  Write its
wall tau-chain as

```text
X_0=P, X_1,...,X_m=I,      tau X_j=X_{j-1}.
```

After choosing the index so that `X_0->v_0`, repeated mesh rotation forces
exactly

```text
u <-> v_i                                      for every i,
X_j -> v_{-j},       v_{1-j} -> X_j            for 0<=j<=m,       (FRun)
```

with neighbor indices modulo `r`.  These are precisely the decorated-run
visits of Lemma DR.  Extra arrows to vertices outside this model do not
change an induced exceptional four-set; CBHR excludes a chord among the
four displayed vertices.

## 2. Endpoint table

At the projective end, the only hookless cyclic four-set supported on
`u`, two consecutive members of `O`, and `X_0` is one of the canonical
`F1/F2` types.  Its Möbius/sign contribution to `K4-W4+D4` is `+1`.
The same statement holds at the injective end after reversing arrows, with
`X_m` and the correspondingly shifted two neighbors.

There is one possible cyclic double-hook overlap:

- if `r=2`, the two displayed neighbors are mutual tau-translates in both
  directions, and (FRun) gives exactly one double-hook four-set at EACH
  wall;
- if `r>=3`, the second return needed for a cyclic double hook would identify
  `v_{i+2}` with `v_i`, so no such overlap exists at either wall.

Therefore the signed exceptional correction per complete visiting run is

```text
                 projective end       injective/reversed end
r=2:             +1 - 1 = 0           +1 - 1 = 0
r>=3:            +1                   +1.                     (FBalance)
```

The result is independent of `m`: if the wall chain winds around `O`
several times, its internal four-sets contain no projective/injective wall
and hence do not enter the wall correction.  The two endpoints remain
unique.

This table can also be read directly from the four structural types in
`2026-07-12-2012-...`: `F1/F2` give the `+1`; the period-two specialization
is one of the canonical cyclic double shapes and gives `-1`.

## 3. Conclusion for the cyclic signed correction

Combine (FBalance) with:

- Lemma CF for projective-injective fixed-center attachments, and
- Lemma AO plus the `A-D1-D2` cancellation for ascent strips.

Every non-acyclic exceptional contribution to

```text
K4 = W4^tot - D4^tot + H4^cyc
```

is now reversal-balanced at the level of its complete mesh run/strip.
What remains for a full theorem is the written four-vertex typology proving
that the seven shapes exhaust, and the ordinary marked-incidence packet
identity `W4^tot=W4^tot*` (chain DR boundary table plus tau-fixed cyclic
packet degeneracies).

Scratch diagnostic `fixed_run_table.py` checked (FBalance) for
`2<=r<=6`, `1<=m<=8`; it is not used in the two-case proof above.

## Proposed ledger changes

None without owner instruction.  On assembly, record (FBalance) together
with Lemmas CF/AO as the proved cyclic signed-correction package.
