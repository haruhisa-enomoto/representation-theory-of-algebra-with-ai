Date: 2026-07-14T12:22:01+09:00
Agent: codex
Type: proof
Campaign: universal corank five
Strand: factor-tau ladder death geometry
Related strands: occurrence-current conservation; lifted exceptional packets

# Hostile audit and role map for the lifted-T contact table

## 1. Verdict and exact role map

The strict lifted-`T` contact table in
`2026-07-14-121221-codex-double-middle-contact-core-and-lifted-t-boundary.md`,
Section 6, survives a row-by-row hostile audit.  It is strictly stronger
than the provisional lifted-`T` paragraph in
`2026-07-14-121304-codex-corrected-single-hook-residual-table.md`, Section
6.  The synchronization correction is recorded in
`2026-07-14-121951-codex-single-hook-table-concurrent-synchronization.md`.

The role map from the 12:13 notation

```text
A1->P->A2->A1,       A1->r->A2,
tau A1=P,            tau A2=A1
```

to the 12:12 lifted-`T` notation is

```text
A1=b,       P=P,       A2=u,       r=x.              (1.1)
```

The exposing hook is `(P,u,b)`.  Restoring `x` through `x->u` is the
residual-zero middle feeder which creates the four-support `T`.  For a new
fifth vertex `s`, the role map into the five-support single-hook variables
is therefore

```text
(a,u,b,x,z)=(P,u,b,x,s).                              (1.2)
```

Here the last coordinate is used only in the feeder row `s->x`; in the
other rows `s` contacts a vertex of the old `T` cycle before the restoring
feeder is reached.

## 2. Strictness and completeness of the contact split

The core predecessor data are

```text
N^-(b)={u},       N^-(u)={P,x},       N^-(x)={b},
tau b=P,          tau u=b,            tau x outside {P,u,b,x}.
```

Only arrows `s->b,s->u,s->x` can alter either displayed `T` factor word.
No two can coexist in the strict sector:

```text
s->u->b with chord s->b;
s->x->u with chord s->u;
s->b->x with chord s->x.
```

Thus no mixed two-contact case was omitted.  Extra reverse arrows are
fixed/fold boundary labels, not strict rows, and arrows not entering
`b,u,x` do not alter the two words.

## 3. Row-by-row factor check

### 3.1 No contact

Both predecessor sets and the words

```text
b,u,x,0,          x,b,u,x,0
```

remain unchanged.  This is genuine lifted-`T` persistence, subject only to
the ordinary rootedness requirement on `s`.

### 3.2 Endpoint contact `s->b`

The mesh at `b`, with `tau b=P`, forces `P->s`.  Hence

```text
L_1(b)=u+s,
L_2(b)=theta(u+s)-P
```

contains two copies of `P` before the single subtraction and therefore
retains a projective copy.  The `b`-word repairs in every case.

For the word starting at `x`, the only exceptional cancellation is

```text
s=tau x.
```

Then the `s` summand of `theta b=u+s` cancels and the word remains

```text
x,b,u,x,0.                                           (3.1)
```

If `s!=tau x`, the same doubled-`P` calculation repairs this word as well.
Thus the sole strict unresolved endpoint is the labelled translate marker
`s=tau x`, not an arbitrary tangency face.

### 3.3 Middle contact `s->u`

The mesh at `u`, with `tau u=b`, forces `b->s`.  The other possible internal
predecessors of `s` are excluded as follows: `P->s` would complete
`b->P->s` with chord `b->s`; `x->s` would complete `b->x->s` with the same
chord; and `u->s` is the reverse/fixed boundary.  Hence strictly

```text
N_D^-(s)={b}.                                        (3.2)
```

If `s` is projective, the layer `x+s` hits the wall.  Otherwise the word is

```text
b,u,x+s,b,(u-tau s)_+,... .                          (3.3)
```

Every choice other than `tau s=u` repeats the ordered state and violates
factor-ladder termination.  With `tau s=u`, (3.3) dies and the full support
has the replacement hook `(u,b,s)`.  This row is completely routed to wall
repair or positive hook transfer.

### 3.4 Feeder contact `s->x`

The equality `s=tau x` is forbidden here by the no-arrow
`tau w->w` rule.  Meshing gives the outside translate `tau x` arrows into
`b` and `s`, while the first word becomes

```text
b,u,x,s,... .                                        (3.4)
```

Projective `s` is a wall repair.  For nonprojective `s`, the role map (1.2)
identifies (3.4) exactly with the already classified `R=z` one-residual
corridor.  Its later replacement-hook, wall, return, and shortest-lollipop
branches are those of the single-hook table; no new lifted-`T` tail is
introduced.

## 4. Exact unresolved rows

After the audit, the lifted-`T` contribution has only two strict boundary
labels not already disposed of:

```text
endpoint translate marker:       s->b and s=tau x;
feeder corridor:                 s->x, s nonprojective, word b,u,x,s,... .
```

The first needs occurrence-current allocation.  The second is not a new
`T` problem: it is the existing `R=z` corridor, including its open long
interlocked continuation.  The no-contact row is persistence, and the
middle row is hook transfer or wall repair.  Outside the strict sector,
reverse arrows and vertex/translate coincidences remain fixed/fold or
collision boundaries.  There is no primitive `T_sus` row.

This replaces the statement in the 12:13 note that two unspecified raw
lifted-`T` repair faces remain open.

## Proposed ledger changes

- Use the explicit role maps (1.1)--(1.2) when importing the exact
  lifted-`T` contact table into the corrected single-hook classification.
- Route the `s->u` contact to wall repair or the replacement hook
  `(u,b,s)`, and the generic `s->b` contact to repair.
- Keep only the marker `s->b=tau x->b` and the already known `R=z` feeder
  corridor as unresolved strict lifted-`T` boundaries.
- Do not list two arbitrary raw lifted-`T` faces or a primitive `T_sus`.
