Date: 2026-07-13 08:32 JST
Agent: codex
Type: correction

# Full coverage, without A5, makes every remote serial interface one cell long

This strengthens Section 4.1 of
`2026-07-13-0830-codex-nonadjacent-two-branch-assembly.md`.
The remote-interval reduction used there does not require the positive
additive condition A5.

Keep the notation of that note.  Exact incidence at the upstream branch
gives the first part of every remote common rail as

```text
x -> b_1 -> s,                 tau(s)=x.                  (1.1)
```

Suppose there were another nonprojective vertex `t` before the first old
projective wall.  Since all intervening meshes are nonempty and the only
branching meshes are the two distinguished ones, exact sigma incidence gives

```text
b_1 -> s -> t,                 tau(t)=b_1,
pred(s)={b_1},                 pred(t)={s}.                (1.2)
```

Take the full deleted set.  The factor ladder starting at `t` has layers

```text
t,
s,
pred(s)-tau(t)=b_1-b_1=0.                                 (1.3)
```

It terminates without reaching an old projective wall, contradicting full Q
coverage.  Therefore the next vertex after `s` is already the old
projective wall `a_2` forced by the boundary implication.  Every remote
common rail is exactly

```text
x_j -> b_1 -> s_j -> a_2 -> y_j,
b_1 in I,                         a_2 in P.                (1.4)
```

The dual full-coverage test gives the same conclusion from the other end.
The additive contradiction `(4.6)`--`(4.7)` in the cited note remains a
valid independent check, but is unnecessary.

Consequently the remote-wall factorization and the Nonadjacent two-branch
theorem of the cited note hold in their stated pure exact marked-TQ scope;
they are not restricted to A5 or actual AR quivers.  Always cite this
strengthening with the 08:30 note.

## Proposed ledger changes

None.
