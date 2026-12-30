# Leg-order bridge: availability dissolves, monodromy = collision persistence

Date: 2026-07-28T05:40:09+09:00
Agent: claude
Thread: op-invariance
Depends on:
`notes/2026-07-28-053229-conjugation-ladder-normal-form.md`,
`notes/2026-07-28-051311-pairing-invariant-unconditional-prepend.md`,
`notes/2026-07-28-034115-collision-persistence-closes-conjugated-collisions.md`.
Scratch: `verify_conjbridge5.py`.

Obligation 1 of the normal-form note (the availability/dictionary
lemma via the heap of `W`) DISSOLVES, and obligation 2 (monodromy)
reduces to the already-proved collision-persistence theorem.  The
reordered spellings were a red herring: the bull families that
motivated them close straight on the LEG-ORDER spelling (probe below);
the decoded reordering was only a BFS shortest-path artifact.

## 1. The leg-order spelling is always available

The leg-order word `f_1..f_m g_1..g_m` is a reduced spelling of `W`:
the excursion's own x-walk strips exactly these letters in this order
(each strip drops length by one along compatible realizations; the
jump strips cancel in pairs, strip `u` then advance `u` back to
`X_m`).  So in the x-start form `(P_0, Y_0)`:

- the y-side advance of the f-leg from `Y_0` IS the excursion's own
  y-walk (defined verbatim);
- the x-side strip run from `P_0 in preim[t][X]` is the excursion's
  x-walk pushed one level down through `t` — exactly the
  UNCONDITIONAL Prepend Lemma, already proved.

No heap, no reordering, no new availability statement.

## 2. The y-side gap is exactly the jump-word collisions

Element computation with compatible realizations.  Advancing a state
by letters `s_1, s_2, ...` left-multiplies the realizing element in
order, so a walk along a word `sigma` has multiplier the REVERSE
product; for a reduced spelling of `W` that multiplier is
`W^{-1} = omega`.  Realize `Y_0 = state(v_0)`.  Write
`fbar = f_m..f_1`, `gbar = g_m..g_1` (so `omega = gbar.fbar`).

- Straight-line y-endpoint (before the `t'` handoff):
  `state(gbar.fbar.v_0)`.
- Excursion y-endpoint: `state(gbar.v~)`, where `v~` arises from
  `fbar.v_0` by the `r` branch switches of the jump word: each switch
  at a kind-(ii) flat `u` replaces the current element by a DIFFERENT
  `u`-strip of its `u`-advance.

Two states with the same `u`-advance are precisely a `u`-COLLISION in
the sense of the collision-persistence note.  So the straight line
misses `Y_end` by exactly `r` collisions transported through the
descent letters — nothing else.

## 3. Monodromy = iterated collision persistence

The persistence theorem transports each collision through further
advances: it either DROPS (the branches merge — that collision needs
no correction downstream) or goes DEEP (the collision survives at a
conjugated letter).  Each collision surviving to its repair point is
absorbed by ONE interleaved fiber jump — the proved strip-advance
move — at the position and letter where it lives.  Collisions never
multiply (each excursion jump spawns one; drops only remove), so:

**Predicted bound: #bridge jumps <= r = length of the excursion's
jump word, independent of the graph and of cycle length.**

The C4 `t`-jump, the C5 mid-word `t`-jump, and the C5 letter-`1`
jump-after-the-spelling are all persistence trajectories of the one
collision (`r`-dependent letters/positions, as decoded).

## 4. Machine evidence (exact scopes)

`verify_conjbridge5.py`: leg-order spelling ONLY, up to two fiber
jumps at arbitrary letters and positions, all states, both
realization sides, `m <= 3`, jump words length `<= 2`:

- paw: 84/84 straight (0 jumps);
- bull: 6800/6800 straight — including the height-4 interval families
  where the exchange template fails; no reordering needed;
- C4: 576/576 (288 straight, 288 one jump);
- C5, 25,000-instance closed prefix: 25,000/25,000 (11,800 straight,
  12,720 one jump, 480 two jumps);
- C6, 6,000-instance prefix: 6,000/6,000, all exactly one jump;
- zero HARD instances anywhere.

All consistent with jumps `<= r` (`r <= 2` in scope) and with
trees/triangles needing none.

## 5. Remaining gaps for the (iii) theorem

1. **Persistence definedness**: the recorded persistence theorem is
   conditional on both `s`-transitions being defined; need that the
   straight branch's advance is defined at each descent letter, or
   that the repair jump can be scheduled before the blocking letter
   (the C5 letter-`1` family shows repairs can also come after the
   full spelling — the schedule is part of the persistence
   trajectory).
2. **Repair availability**: at a surviving collision the jump
   letter's strip must be available on the x-side (`alpha_s` in the
   current x-state).  Empirically always true; expected because
   mid-bridge pairs are crossings of intermediate sections and the
   collision root is a kind-(ii) flat of the transported tower value.
3. **Count bound**: formalize "collisions do not multiply".

Obligation 3 of the normal-form note (assembly by induction on move
count) is unchanged.  Everything stays inside the proved move
repertoire: Prepend Lemma on the x-side, persistence + fiber jumps on
the y-side.
