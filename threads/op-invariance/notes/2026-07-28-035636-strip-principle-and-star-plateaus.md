# The strip principle: collisions descend to deletions for free

Date: 2026-07-28T03:56:36+09:00
Agent: claude
Thread: op-invariance
Depends on: `notes/2026-07-28-035037-state-level-transfer-law.md`.

## 1. Census completion status

Operational test (all six graphs): connect crossings of each section
by excursions whose interior is height 2 with at most one height-3
member (all such bridges are proved: E2, fiber collisions, conjugated
collisions, staircases).  Result: every section closes on affineA2,
paw, diamond, K4, and bull (bull's 108 needy sections: 82 pure
conjugated collisions, 26 with orthogonal prefixes or one height-2
flat).  Exactly 8 sections remain on C4, and they exercise the first
genuine depth-2 configuration:

**Star plateau.**  `t` with neighbours `s orth v`, star tower
`T3 = alpha_t + alpha_s + alpha_v` centred at `t`
(`<alpha_t^v, T3> = 0`).  The excursion: suspend `s`, climb `v`,
then a `t`-fiber collision along the plateau (the flat letter is the
section's OWN letter `t` — value-pairing 0, so the shadow replays it
exactly by L-flat), descend `s`, resume `v`.  Machine data: these
pairs all replay one-sided (they are not in the C4 NEITHER bucket),
so the census bridges exist; the general shape lemma is what needs
proof.

## 2. The strip principle (new organizing insight)

Tracing the decoded star plateau, the two crossing `y`-coordinates
`Y0, Y1` satisfy `Y0.s.v.t = Y1.v.s.t` (both reach the plateau
midpoint), and since `s orth v` commute as transitions,

```text
Y0.(v s t) = Y1.(v s t):   Y0 and Y1 collide under a word.
```

Stripping the deleted letter: for ANY `t`-preimages `q` of `Y0` and
`q'` of `Y1`,

```text
q.(t v s t) = Y0.(v s t) = Y1.(v s t) = q'.(t v s t) .
```

**Deletion realizations inherit a state collision from any excursion,
trivially and at every depth.**  The two ends of an excursion always
give colliding `y`-data (the interior path witnesses the collision
word), and prepending the stripped `t` extends the collision by one
letter.  So the open half of Lemma 9 is NOT about whether the deleted
states collide — they always do — but about REALIZING the collision
path as trades inside the source class: advancing the `y`-coordinate
along the collision word needs the `x`-coordinate to carry the
letters (`alpha_l in x`-side memberships), i.e. exactly the
co-present-tower memberships that prime decomposition has supplied in
every closed case (Lemmas 7, 8, fiber collisions, conjugated
collisions).

Concretely for the star plateau the candidate bridge is: from
`(X, q)` advance the `y`-side along `t, v, s, t` (the `x`-side strips
`t`-, `v`-, `s`-, `t`-preimages — the first strip exists since
`alpha_t in X` is the crossing value), merge at
`M = Y0.vst = Y1.vst`, then strip back down the `q'`-branch.  The
remaining work is the membership verification
(`alpha_v in p_0`, `alpha_s in p_1`, ..., and the `y`-side
non-memberships), expected from prime decomposition on `T3`-related
towers as in the Lemma-8 bridge.

## 3. Reframed residue for Lemma 9

1. Star-plateau membership lemma (Section 2 bridge; the last census
   shape).
2. General trade-realizability of collision paths (subsumes the
   iterated persistence; the collision itself is free by the strip
   principle, and the transfer law pins every obstruction to a
   co-present tower).
3. L-end bookkeeping (unchanged).

The naive iterated-persistence formulation is dead (probe_wp), but it
is also unnecessary: persistence was only ever needed to produce the
deleted collision, which the strip principle yields directly.
