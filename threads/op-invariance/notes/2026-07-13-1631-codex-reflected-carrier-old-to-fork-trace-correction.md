Date: 2026-07-13 16:31 JST
Agent: codex
Type: correction

# Trace correction for the reflected terminal-carrier lift

## Correction

In the trace proof of the Terminal-carrier lift lemma in
`2026-07-13-1626-codex-reflected-terminal-carrier-dynamical-system.md`, the
sentence

```text
Every map from an old source to a new target is zero
```

is too strong when the new target is the fork string

```text
F_s=4-w-v-2-...-x_s.
```

For example, an old source supported at `4` can map to the `S_4` submodule
of `F_s`.  The lift classification and all subsequent recurrences remain
valid; the correct targetwise check is as follows.

## Correct cross-trace calculation

For a new terminal-chain target `widehat T`, commutativity at the new arrow
`x_(s-1)->x_s` kills the component of every old-source map at `x_(s-1)`.
The identity arrows of the connected target propagate zero back to its
starting vertex.  Thus

```text
Hom(old source, widehat T)=0.                              (1.1)
```

For the fork target `F_s`, the same new-arrow equation kills every component
on its long arm through `x_(s-1),...,v,w`.  An old-source image may survive
only inside the terminal `S_4` branch.  In particular it misses the simple
top `S_w` of `F_s` and lies in `rad F_s`.

No distinct new terminal-chain source can repair this missing top.  If such
a source starts before `w`, the equation at its first vertex outside the
target kills its `w` component; if it starts at `w`, commutativity on the
target identity arrow `w->4`, while the source has zero space at `4`, again
kills its `w` component; if it starts after `w`, it visibly misses the top.
Hence the trace in `F_s` of all selected sources other than `F_s` is contained
in `rad F_s`.  Nakayama's lemma gives

```text
F_s notin Fac(add(other selected old and new sources)).    (1.2)
```

Finally, maps between distinct members of the new terminal chain also miss
the target top: a source starting earlier is killed at the target's left
cut, while a source starting later has zero space at the top.  Thus no sum
of their proper images generates a terminal-chain target.

Equations `(1.1)--(1.2)` are the exact arbitrary-direct-sum guard needed in
the lift lemma.  They leave unchanged the eligibility rules, the fiber
polynomials `[2]^(t+1)` and `[2]^t[3]`, the two-moment recurrence, and the
graded-OP formula proved in the 16:26 note.

## Proposed ledger changes

None.  If the reflected carrier theorem is consolidated, cite this
correction together with the 16:26 proof note.
