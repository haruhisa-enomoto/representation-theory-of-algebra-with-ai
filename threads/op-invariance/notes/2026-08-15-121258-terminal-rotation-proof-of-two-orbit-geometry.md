Date: 2026-08-15T12:12:58+09:00
Agent: Codex
Type: proof and proof simplification
Strand: representation-directed graded OP

# Terminal rotation determines the arrows between two translation orbits

## Statement

Let `A` be a representation-directed algebra over an algebraically closed
field, and index two Auslander--Reiten translation orbits as

```text
U_0,...,U_r,       V_0,...,V_s,
```

where the zero-indexed modules are projective and
`tau U_(i+1)=U_i`, `tau V_(j+1)=V_j`.  If there is an arrow between the two
orbits, then, after exchanging their names, there is an integer `c` such that
all arrows between them are

```text
U_i -> V_(i+c) -> U_(i+1)
```

whenever the displayed vertices exist.  There is no arrow inside one
translation orbit.

Status: `proved/agent`.  The owner supplied the terminal-rotation idea; the
argument below was checked against the current Auslander--Reiten arrow
correspondence and the no-multiple-arrows input.  This does not upgrade the
owner-check status of the representation-directed theorem.

## Proof

Every translation orbit begins at a projective and ends at an injective:
otherwise iteration of `tau` or `tau^(-1)` in the finite Auslander--Reiten
quiver repeats a vertex and gives a directed cycle.  For `i<i'` there is a
directed path `U_i \rightsquigarrow U_i'`.  Indeed, any indecomposable summand
of the middle term of the almost split sequence ending at `U_(i+1)` gives a
path

```text
U_i -> Z -> U_(i+1),
```

and these paths concatenate.

For an arrow `X->Y` with `Y` nonprojective, the Auslander--Reiten arrow
correspondence gives its left rotation

```text
tau Y -> X.
```

When `X` is noninjective, right rotation `X->Y` to
`Y->tau^(-1)X` is the inverse operation.  A left rotation lowers by one the
sum of the source and target indices.  Hence repeated left rotation of any
arrow terminates at an arrow whose target is projective.

If the original arrow lies inside the `U`-orbit, its terminal rotation has
the form `U_i->U_0`.  For `i>0`, this arrow and the path
`U_0 \rightsquigarrow U_i` form a directed cycle; for `i=0`, it is a loop.
Thus no arrow lies inside one translation orbit.

Now consider two different orbits.  A terminal rotation of an arrow between
them has one of the forms

```text
U_i -> V_0,       V_j -> U_0.
```

Both orientations cannot occur, because the two terminal arrows and the
paths inside the orbits would form the directed cycle

```text
U_0 \rightsquigarrow U_i -> V_0 \rightsquigarrow V_j -> U_0.
```

After exchanging the orbit names, every arrow therefore rotates to some
`U_i->V_0`.

There cannot be two different terminal indices.  If
`U_i->V_0` and `U_i'->V_0` occur with `i<i'`, right rotation of the first
arrow gives `V_0->U_(i+1)`, and hence

```text
V_0 -> U_(i+1) \rightsquigarrow U_i' -> V_0
```

is a directed cycle.  The no-multiple-arrows theorem also excludes two
arrows at the same terminal pair.  Consequently there is one terminal arrow
`U_t->V_0`.

Every arrow between the two orbits has this terminal rotation, and rotations
are reversible.  Thus all of them are the successive right rotations

```text
U_(t+n) -> V_n -> U_(t+n+1)
```

whenever the terms exist.  Taking `c=-t` proves the statement.

## Consequence for the proof of graded OP

The fixed-offset two-orbit ladder follows directly from directedness, the
Auslander--Reiten arrow correspondence, and absence of multiple arrows.  The
older height function and its separate endpoint analysis are unnecessary.
In the current manuscript this short proof is in the body, immediately before
the Auslander--Reiten word dictionary.  Its most promising further use is to
simplify that dictionary and the ensuing mixed-coordinate recurrence.

## Canonical implications

- Add this note to the evidence for `op-invariance:14`.
- Keep `op-invariance:14` at `proved/agent; independently reproved by agent`.
- Use terminal rotation, rather than the former height calculation, as the
  preferred proof of the two-orbit geometry in the representation-directed
  argument.
