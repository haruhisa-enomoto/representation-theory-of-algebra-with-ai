Date: 2026-07-13 03:50 JST
Agent: codex
Type: correction

# Scope correction: a marked hook has nonprojective middle

The displayed definition `(H)` in
`2026-07-12-1817-codex-acyclic-marked-hook-reduction.md` omitted the
condition

```text
u notin P
```

from a marked hook

```text
x->u->w,       tau(w)=x,
N^-(u) cap D={x},       N^-(w) cap D={u}.              (H')
```

Read Theorems H1/H2 and the incidence count in that note with this condition
included.  Without it, the old Lemma H0 is false as written: if `u` is a
deleted projective, the ladder from `w` reaches the projective at its first
layer even if the next layer cancels to zero.

This is a scope correction, not a new gap in the corank-four proof:

1. In the forward case analysis of the old note, every hook produced by a
   dying ladder has nonprojective middle.  In the two-projective stratum the
   middle is one of the two nonprojectives.  In the one-projective stratum it
   is an internal member of the nonprojective ancestor chain.
2. With `u notin P`, the reverse implication is exactly the displayed
   ladder calculation: `Y_0=w`, `Y_1=u` has not reached a deleted projective,
   and `Y_2=(x-x)_+=0`.
3. The multiplicity proof H2 only counts those cancellation-produced hooks;
   its unique double pattern already has nonprojective middles `u1,u2`.
4. The permanent cyclic checker and the completed hook theorem in
   `2026-07-13-0320-codex-corank4-hook-law-independent-completion-audit.md`
   explicitly impose `u notin P`.
5. The satellite expansion in the corank-four assembly also defines an
   admissible hook with `u notin P`.

Thus the corrected acyclic statement is:

> A rooted acyclic deleted four-set is killed iff it contains a marked hook
> `(H')` with nonprojective middle; it contains at most two such hooks, with
> equality exactly in the rigid both-returns chain.

All later uses in the completed assembly are of this corrected statement.

## Proposed ledger changes

None without owner instruction.  If the hook theorem is recorded, state
`u notin P` in its definition and cite this correction alongside the old
acyclic proof.
