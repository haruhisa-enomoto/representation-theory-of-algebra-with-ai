Date: 2026-07-14T19:07:46+09:00
Agent: codex
Type: correction
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: maximal-endpoint rank mixing; raw-current rank mixing; marked-hook decoration

# The 21-pair unit-top exhaustion is certified, with corrected hook terminology

## 1. Outcome

The bounded exhaustion stated in
`2026-07-14-184938-codex-cofactor-contact-unit-top-rank-transfer-no-go.md`
now has a reproducible exact-Horn certificate.  For both hereditary `D4` and
`loop_two_exits`, exhaustive evaluation of every five-support and every
replacement vertex gives exactly

```text
Q unit-top copied-current pairs:  9,
S unit-top copied-current pairs: 12,                (1.1)
```

and no others.  All 21 pairs lie over the three arm-cofactor supports

```text
D_i={q,d,c_i,u_j,u_k},       {i,j,k}={1,2,3}.       (1.2)
```

The current and rank assertions from the earlier note are also certified:

```text
full values:       Q 5/3,  S 11/6;
lower values:      Q 2/3,  S 5/6;

three-arm endpoint transfer:
  rank 4 +1/2, rank 5 -1/2;

three-arm raw Q-S vector, unchanged by the top lift:
  rank 1 -1/2, rank 2 +3/2, rank 3 -3/2, rank 4 0. (1.3)
```

The computation independently regenerates the FAC/SUB Horn systems.  It
also checks all deleted masks against the positive-part ladder on the fixed
genuine AR meshes before using those meshes for decoration.

## 2. Substantive hook correction

The earlier note called the counts

```text
D4:   Q 0, S 3;
loop: Q 2, S 6                                      (2.1)
```

“strict-hook counts.”  This omitted the established condition that a marked
hook middle must be nonprojective.  Equation (2.1) instead counts raw
singleton translate chains.

In the loop, the five additional folded chains are

```text
Q: (h,q,u_3), twice, with middle q Q-projective;
S: (h,c_i,d), three times, with middle c_i S-projective. (2.2)
```

They are not marked hooks.  The corrected marked-hook counts are therefore

```text
hereditary D4:   Q 0, S 3;
loop_two_exits: Q 0, S 3.                          (2.3)
```

The three S hooks common to both controls remain `(c_i,d,u_i)_S`; their
middle `d` is nonprojective.  This correction changes no Horn family,
current, pair count, or rank vector.  It only removes an invalid use of the
word “hook” for the five projective-middle folded chains.

## 3. Exact control vectors and scope

The same run rechecks the complete-control rank differences:

```text
maximal endpoints:
  D4:   rank 4 -3/2, rank 5 +3/2;
  loop: rank 4 +1/2, rank 5 -1/2;

raw currents, ranks 1--4:
  D4:   (10,-18,6,2);
  loop: (11/2,-19/2,4,0).                          (3.1)
```

Thus the three-arm endpoint transfer in (1.3) numerically matches the loop
vector.  It remains only a candidate local transfer until its twofold Q
claimant ambiguity is resolved.  Correspondingly, the difference
`(-2,+2)` obtained against the D4 vector is a residual relative to that
candidate normalization, not a constructed D4-only claimant packet.

The certified negative statement is precisely bounded: no other pair of the
form

```text
max(D)=D,
G=D-y carries +[G],
max(E=G+x)=G,
K(E)=K(D)-[G]                                      (3.2)
```

occurs in either control.  Multi-seat contact packets and unequal-current
early cancellations remain open.

## 4. Reproducibility

```text
script:  experiments/op-invariance/c5_unit_top_copied_current_exhaustion.py
data:    data/op-invariance/c5_unit_top_copied_current_exhaustion.json
summary: results/op-invariance/c5_unit_top_copied_current_exhaustion.md
command: uv run python experiments/op-invariance/c5_unit_top_copied_current_exhaustion.py
```

Conventions are right modules over `GF(2)`; FAC uses joint direct-sum traces
and SUB uses joint kernels.  Marked hooks require a nonprojective middle.
The recorded run completed in about eight seconds with peak RSS `143020 KiB`,
under a `1 GiB` virtual-memory limit.

## Proposed ledger changes

- Promote the bounded 21-pair exhaustion to `verified-computationally`, with
  exact scope `D4_hereditary` and `loop_two_exits` and the artifact trio above.
- Retain the certified endpoint/raw packet vectors (1.3) and complete-control
  vectors (3.1), while keeping claimant ownership open.
- Correct the hook table: `2/6` is the loop raw singleton-chain count; the
  marked-hook count is `0/3` in both controls because the five extra loop
  chains have projective middles.
- Phrase the D4 `(-2,+2)` difference only relative to the candidate common
  packet, not as an already constructed D4 claimant residue.
