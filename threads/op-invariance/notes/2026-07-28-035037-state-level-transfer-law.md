# The state-level transfer law: L-flat proved, obstructions are towers

Date: 2026-07-28T03:50:37+09:00
Agent: claude
Thread: op-invariance
Depends on:
`notes/2026-07-28-034718-plateau-rigidity-and-the-replay-program.md`.
Scratch: `probe_wp.py` (refutes the naive word-persistence statement:
conjugation breaks definedness; 84/1088/1780 failures on
affineA2/paw/C4 — the iterated persistence must follow excursion
structure, not arbitrary words).

## 1. The burial induction

Shadow invariant along an excursion (x-side burial): there is a state
`P` and a burial word `omega` with

```text
x = (P.t).omega,     p = P.omega,     gamma = rev(omega).alpha_t
```

(`gamma` = the section value; at a crossing `omega` is empty and `p`
is a `t`-preimage of `x`).

**Step lemma.**  For any state `z`, letter `u`, and small root
`beta != alpha_u`: `beta in z.u <=> u.beta in z` (with `u.beta` not
small counting as false), and `alpha_u in z.u` is automatically true.
Proof: `z.u = {alpha_u} cup (u.z cap Sigma)`.

**Transfer law.**  Iterating the step lemma through `omega` (the SAME
letters on both chains), every intermediate comparison is exact or
automatically-true on both sides simultaneously.  The single
asymmetric step is the final `t`: writing `beta* = omega.beta` (the
transported root), for `beta != gamma`:

```text
beta in x  <=>  t.beta* in P      (or automatic if beta* = alpha_t,
                                   i.e. beta = gamma)
beta in p  <=>  beta* in P
```

With `(alpha_t, beta*) = (gamma, beta)`:

- `(gamma, beta) = 0`:  `t.beta* = beta*` — EXACT transfer.  This is
  **L-flat**: every flat trade (value-pairing 0, any letter,
  including in-support kind-(ii) flats) replays verbatim on the
  shadow.  PROVED.
- `(gamma, beta) = -1`: `beta in x <=> beta* + alpha_t in P`,
  `beta in p <=> beta* in P`.
- `(gamma, beta) = +1`: `beta in x <=> beta* - alpha_t in P`,
  `beta in p <=> beta* in P`.

## 2. Obstructions are exactly co-present towers

Take `beta = alpha_f` for a climb letter `f` (`(gamma, alpha_f) =
-1`).  The x-side replay obstruction is `alpha_f in p, alpha_f notin
x`, i.e. `alpha_f* in P` but `alpha_f* + alpha_t notin P`.  Applying
the law to the tower `beta = gamma + alpha_f` (pairing `+1` with
`gamma`, transported to `alpha_t + alpha_f*`):

```text
gamma + alpha_f in x  <=>  alpha_f* in P .
```

**So the x-side replay of letter `f` obstructs exactly when the tower
`gamma + alpha_f` lies in `x`.**  Mirror-symmetrically on the y side.
Hence:

- one-sided obstruction: the mirror shadow replays (the census
  `y-only`/`x-only` bulk) — L-side reduces to bookkeeping of which
  side carries the shadow, plus the side swap at crossings (Lemma 5);
- both sides obstructed `<=> gamma + alpha_f in x cap y`: the tower
  is itself a section value at this member — a co-present higher
  section.  This is precisely the collision signature (compare Lemma
  8's hard case, where `T3 in x cap y` powered the tower bridge), and
  the collision-persistence bridges are the resolution.

## 3. Status of the replay program

- L-flat: PROVED (Section 1).
- L-side: characterized (Section 2); remaining content is the
  side-carrying bookkeeping across an excursion.
- L-coll: needed only at both-sided obstructions, which now have an
  exact structural trigger (`gamma + alpha_f in x cap y`); the
  depth-1 case is the collision persistence theorem.  The iterated
  version must be formulated along the excursion's conjugation stack
  (the naive word form is FALSE — see scratch).
- L-end: when `omega` empties at the final crossing the invariant
  literally says `p` is a `t`-preimage of `x` — the deletion
  realization.  What remains is compatibility of the shadow with the
  final resumption step (mirror A and B).
