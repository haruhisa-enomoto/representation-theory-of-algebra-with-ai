Date: 2026-07-12 20:14 JST
Agent: codex
Type: proof

# Cyclic endpoint slides: fixed-center runs and the forced ascent mesh strip

This supplies the transport mechanism for the seven signed cyclic shapes in
`2026-07-12-2012-codex-configuration-fixed-neighbor-lemma.md`.

## 1. Fixed-center shapes are endpoints of decorated runs

Let `u` be tau-fixed and let `O` be the tau-orbit of a nonfixed 2-cycle
neighbor of `u`.  Mesh rotation makes every member of `O` a 2-cycle
neighbor of `u`.  Let `R` be a chain sigma-orbit meeting `O`.  Use the
decorated visits `(alpha,e)` and the partial bijection of Lemma DR
(`2026-07-12-1948-codex-decorated-visit-run-repair.md`).

**Lemma FR.**  A strict-projective-end occurrence of one of `F1,F2` is
exactly an upper endpoint of a decorated component of `R` visiting `O`,
together with the fixed satellite `u`.  The lower endpoint of the same
component is the reversed-side `F1/F2` occurrence at the injective end.
The options "the next tau-neighbor is outside the four-set / is the other
displayed neighbor" and "the preceding arrow into the wall is displayed /
outside" are preserved as the corresponding lower-end options.

Proof.  At an upper endpoint the terminal arrow has projective head/tail
data `tau v -> P -> v` (one of the two arrows may lie immediately outside
the selected four-set).  The displayed member `v` and its tau-neighbor are
both adjacent in both directions to `u`.  Applying `sigma^{-2}` walks down
the decorated component and shifts the neighbor by `tau^{-1}` while `u`
is unchanged.  At the lower endpoint the foreign orbit starts at an
injective; reversing arrows gives exactly the same local list with
`P/I` exchanged.  Since the map on decorated visits is a partial bijection,
upper and lower endpoints, including their one-step overlap flags, occur
once each. ∎

Together with Lemma CF, this handles the fixed-center mechanism in both
wall cases: projective-injective occurrences are impossible unless the
neighbor is fixed; strict-wall occurrences pair along `R`.

## 2. One ascent forces a complete wall-to-wall strip

Let

```text
X_0=P, X_1=tau^{-1}P, ..., X_m=I,     tau X_j=X_{j-1},
```

be a wall tau-chain (`P` projective, `I` injective).  Assume the ascent
arrow `X_1 -> X_0` exists.

**Lemma AS (ascent strip).**  For every defined index,

```text
X_j -> X_{j-1},                       1 <= j <= m,
X_{j-1} -> X_{j+1},                   1 <= j < m.       (AS1)
```

Moreover, if a second middle summand occurs in one mesh,

```text
X_{j-1} -> Y_j -> X_j,                tau X_j=X_{j-1},
```

then mesh rotation propagates it to a parallel chain

```text
X_j -> Y_{j+1} -> X_{j+1},            tau Y_{j+1}=Y_j,
```

until a wall is reached.

Proof.  Apply `sigma^{-1}(a->b)=(b->tau^{-1}a)` twice to
`X_j->X_{j-1}`.  The first image is `X_{j-1}->X_{j+1}` and the second is
`X_{j+1}->X_j`, proving (AS1) inductively.  Applying the same two rotations
to the two arrows of the alternative mesh branch gives the asserted
parallel branch. ∎

Thus the ascent sector is a finite two-row mesh strip, not an arbitrary
cyclic attachment.

## 3. Reflection pairs the ascent correction

At the projective end, the first two or three meshes of the strip have
exactly the local possibilities `A,D1,D2` from the seven-shape list:

- `A` is one ascent triangle plus one alternative middle branch and has
  signed correction `+1` (hookless kill);
- `D1,D2` are the two possible overlaps of two marked mesh hooks and have
  signed correction `-1` (the `max(m-1,0)` subtraction).

At the injective end, reverse the strip and index it by

```text
X_m, X_{m-1}, ..., X_0.
```

Relations (AS1) become the same ascent/skip relations in the reversed
translation quiver, and the propagated `Y`-row becomes the reversed
alternative branch.  Hence every non-overlapping endpoint type is sent to
the same signed endpoint type at the other wall.  The only collisions are
when the strip has fewer than four mesh positions; these are precisely the
small-window cases already isolated in the chain flux table (`L=3,4`).

Consequently, after the finite collision table is checked, the signed
cyclic correction

```text
(number of A hookless additions)
  - (number of D1/D2 double-hook subtractions)
```

is invariant under reversal, strip by strip.

## 4. What this proves and what remains

The transport assertions FR and AS are proved from mesh rotation and are
valid with repeated/folded vertices because decorated occurrences, not bare
vertices, are used.  They reduce both the fixed and ascent cyclic sectors to
the SAME finite endpoint/collision table as the chain packet flux proof.

Still open before assembly:

1. write the short hand typology establishing that the four hookless and
   three double shapes exhaust genuine four-sets (the exact constrained
   enumeration is strong evidence, not the written proof);
2. tabulate the `L=3,4` / short-strip collisions and verify their signed
   contributions;
3. combine this with the ordinary DR run table proving `(PKT)`.

No additional periodic-component classification is needed for these three
steps.

## Proposed ledger changes

None without owner instruction.  On completion, cite FR/AS as the cyclic
endpoint transport and Lemma DR as the common flux engine.
