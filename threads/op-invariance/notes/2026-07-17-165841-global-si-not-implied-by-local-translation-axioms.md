Date: 2026-07-17T16:58:41+09:00
Agent: codex
Type: counterexample
Strand: Coxeter/mesh injectivity

# Global repetition-quiver embedding is not forced by the local translation axioms

## Outcome

The hypotheses used locally in the mesh-word route do **not** imply a global
full embedding in one repetition quiver.  There is a finite connected acyclic
translation quiver with no multiple arrows and with a nonzero middle in every
mesh whose orbit-height constraints have nonzero holonomy.  Thus any proof of
the former global `[SI]` statement for actual Auslander--Reiten quivers would
have to use an AR-realizability condition.  The local replacement proved in
`2026-07-17-165322-local-two-orbit-ladders-remove-global-si.md` avoids this
issue completely.

## Construction

Take four main `tau`-orbits

```text
A=(A_0,A_1),   B=(B_0,B_1),
C=(C_0,C_1,...,C_5),   D=(D_0),
```

where `tau X_r=X_(r-1)`.  Add the four boundary links

```text
A_1 -> B_0,    A_1 -> C_0,
B_1 -> D_0,    C_5 -> D_0.
```

For every internal pair `X_(r-1)=tau X_r` in `A,B,C`, introduce a new
singleton projective-injective orbit `m_(X,r)` and the two arrows

```text
X_(r-1) -> m_(X,r) -> X_r.
```

There are no other vertices, arrows, or translations.

This is a translation quiver.  At every nonprojective `X_r`, the unique
predecessor and the unique successor of `tau X_r=X_(r-1)` are both
`m_(X,r)`.  The boundary arrows need no partners because their targets are
projective and their sources are injective.  Every mesh has a middle, there
are no loops or multiple arrows, and the arrow quiver is the union of the two
directed paths

```text
A_0 -> ... -> A_1 -> B_0 -> ... -> B_1 -> D_0,
A_0 -> ... -> A_1 -> C_0 -> ... -> C_5 -> D_0,
```

with the displayed singleton middle vertices inserted.  Hence it is finite,
connected, and acyclic.

## Height obstruction

Use the repetition-quiver convention of the Coxeter/mesh route:
`tau(k,i)=(k-1,i)`.  If the projective point `X_0` on an orbit line has
height `h_X`, then `X_d` has height `h_X+d`.

For an arrow ending at a projective,

```text
X_d -> Y_0,
```

the two possible orientations of the edge `X--Y` in `Delta` give respectively

```text
h_Y-h_X=d       or       h_Y-h_X=d+1.
```

Indeed the arrow is respectively a horizontal arrow
`(k,X)->(k,Y)` or a diagonal arrow `(k,X)->(k+1,Y)` in `ZDelta`.

Along the first side of the diamond `A-B-D`, the two depths are `1,1`, so

```text
h_D-h_A belongs to {2,3,4}.
```

Along the second side `A-C-D`, the depths are `1,5`, so

```text
h_D-h_A belongs to {6,7,8}.
```

The sets are disjoint.  No choice of edge orientations or orbit-height
origins can therefore give a translation-quiver embedding into `ZDelta`.

This counterexample is combinatorial; no claim is made that it is an
Auslander--Reiten quiver of an algebra.  It establishes the exact logical
point needed here: the global holonomy conclusion is strictly stronger than
the local translation axioms, whereas the two-orbit ladder consequences used
in the OP proof are valid under those local axioms.

## Proposed ledger changes

- Do not list the global sectionless `[SI]` statement as a consequence of
  acyclicity, interval `tau`-orbits, nonzero mesh middles, and simplicity.
- Use the local two-orbit ladder theorem instead in the split-word and
  mesh-positivity proof chain.
