# Fold-back: double pairs shed only by undoing descents

Date: 2026-07-28T07:06:57+09:00
Agent: claude
Thread: op-invariance
Depends on:
`notes/2026-07-28-070218-switch-cascade-all-heights.md`.
Scratch: none (pure proofs).

Progress on the stuck case (the last kernel of residue (i)): the
selection calculus forces deep excursions to fold back value-wise.

## 1. Per-pair selection rules (strengthened opposition)

At a climb by `s` (value `gamma_old -> gamma = gamma_old + alpha_s`),
the new pair is `{alpha_s, gamma_old}` (transported forward by
conjugation; every live pair of `Phi_{gamma_j}` sums to the current
value `gamma_j`).  The selections at birth:

- The STRIPPED side selects the old-value member, unconditionally
  (`alpha_s` fresh-out; value-in-deep plus coclosure force the old
  value in).
- The ADVANCED side selects `alpha_s` if its criterion passed
  (`gamma notin N` before advancing), and DOUBLES the pair (both
  members in) if it failed.

Transport preserves memberships without exceptions, so: **every pair
that is single on both sides is oppositely selected, at every member,
with no depth hypothesis.**  (The full-opposition theorem is the
special case where no pair is double.)  In particular a healed side
(all double pairs shed) is again a legal cascade partner.

## 2. The fold-back theorem

A pair `{beta, gamma_j - beta}` is shed exactly at a descent whose
strip letter `alpha_{s_j}` is one of its members; the value moves to
the OTHER member (the partner).  Call the shed *undoing* if the strip
letter is the transported climb letter (value returns to the
transported pre-climb value), *forward* if the strip letter is the
transported old-value member (value moves to the transported climb
letter).

**Theorem.**  While one side is double on a pair, that pair can only
be shed by its undoing descent.  *Proof.*  Say side `A` doubled the
pair at its birth climb; side `B` (stripped there) selects the
old-value member `m`.  A forward shed strips `m` (so `m` is currently
simple): the strip side must contain `m` — both do — but the
ADVANCE side must not contain it: `A` contains both members, `B`
contains `m`.  No side can advance: the trade does not exist.  The
undoing shed strips the climb-letter member: `A` (double) or the
`A`-single case strips it, `B` advances (it holds `m`, not the climb
letter, by exactly-one).  Legal.  QED

Consequences: a failed climb is always value-wise UNDONE — the deep
side's excursion is a balloon that returns to its entry value
(transported), and the walk between is a closed sub-excursion at
higher height.  Healthy pairs can shed in either direction (both
trades are legal by opposition), which is how letter-changing
segments end; double pairs cannot.

## 3. The endgame frame

At the segment's end the value is simple and all pairs are shed, so
every double pair's undoing descent occurs inside the segment.  In
the minimal stuck shape (`A` fails the first climb `t -> t + a`, `B`
fails the second `t+a -> t+a+b`), the rules leave a unique shedding
order: undo `B`'s pair (value back to `t+a`-transported), then undo
`A`'s (value back to `alpha_t`): `t' = t`, FORCED — the `t`-descent
that would give `t' = a` is trade-illegal because `B` selects the
`t`-member and `A` is double.  The general stuck endgame reduces to
this pair-ledger combinatorics: the open question is whether nested
double balloons always force the final shed to return the original
`alpha_t` (measured: yes — stuck completions are 100% same-letter).

## 4. Connection to the suspension machinery

A deep balloon is precisely a SUSPENSION of the deletion line: the
occurrence sits at depth 2 for the duration and resurfaces at the
undoing descent.  The one-step suspension lemma
(`notes/2026-07-28-023203-suspend-resume-preserves-the-source.md`)
and the conjugated-collision persistence theorem
(`notes/2026-07-28-034115-collision-persistence-closes-conjugated-collisions.md`)
are the height-2 instances of the balloon crossing.  The intended
final assembly for residue (i): zigzag through healthy stretches
(cascade switches at deaths), suspend across balloons (persistence),
with the fold-back theorem guaranteeing balloons close value-wise.

## 5. Status of residue (i)

- Proved: deaths only at advanced-side climbs; switch cascade at all
  heights at single-single members; fold-back of double pairs;
  per-pair opposition.
- Open: (a) the stuck endgame (`t' = t` from the pair ledger for
  nested balloons — Section 3); (b) crossing a balloon with the
  deletion line (suspension transport at general height, Section 4);
  (c) then the assembly of Lemma 9 residue (iv), the link-graph
  connectivity.
