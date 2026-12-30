Date: 2026-07-13 16:32 JST
Agent: codex
Type: proof

# SDL source and pseudoline-deletion audit

This note records the exact source and notation audit for
`2026-07-13-1630-codex-sdl-ar-heap-proof.md`.

## 1. ORT source scope

The needed statement is type `A` only.  In the local ORT TeX

```text
references/items/papers/oppermann-reiten-thomas-quotient-closed-subcategories-of-quiver-representations/source/arxiv_2014-01-10.tex
```

lines 3227--3241 state that the `w_0` root word may be read from any linear
extension respecting the type-`A` AR quiver; such readings differ by
commutations.  The earlier ADE citation audit correctly warns that these
lines are not an all-ADE source, but the source-deletion lemma concerns only
hereditary type-`A` lines, so this occurrence is exactly in scope.

## 2. Wire-pair versus interval indices

For wires `r<s<t`, write the three positive roots as wire pairs

```text
A=(r,s),             H=(r,t),             B=(s,t).
```

The corresponding interval roots are

```text
A=[r,s-1],           H=[r,t-1],           B=[s,t-1].      (2.1)
```

For the first entering wire `r=1`, an overlap interval `[i,j]` is the
shift-down of the direct-line root

```text
B=[i+1,j+1],
```

so `s=i+1`, `t=j+2`, and

```text
A=[1,i],             H=[1,j+1].                           (2.2)
```

The cut between `A` and `B` is therefore the overlap edge
`z_(i-1)--z_i`, exactly as used in the 16:30 proof.

## 3. Why pseudoline deletion changes only `AHB` roots

Delete pseudoline `r` from the reduced `w_0` wiring diagram.  Its crossings
with the two wires of a stationary root `B=(s,t)` are precisely `A=(r,s)`
and `H=(r,t)`.  To slide the `r`-train out of the diagram, disjoint crossings
are exchanged by commutations and a stationary crossing is passed by the
unique Reidemeister-III/Coxeter braid on the triple `r,s,t`.

* A commutation does not change the conditional comparator state at `B`.
* If the restricted root order is `B,H,A`, then `B` already precedes the two
  crossings on the deleted train; removing that train requires no braid
  containing `B`.
* If the order is `A,H,B`, moving the deleted train past `B` uses the
  `121<->212` braid containing `B`; the same-input six-case table shows that
  its status may change.

Other wires do not create another mechanism: in a pseudoline arrangement
each pair crosses once, and every move changing the position of `B` relative
to the deleted train factors through this unique three-wire braid.  This is
the heap form of the causal argument in the 16:30 note.

The interval exact sequences give `A,H,B` precisely when
`z_i->z_(i-1)` and `B,H,A` in the reverse orientation.  Hence pseudoline
deletion can change exactly the outgoing-cut rows `D_eta`, completing the
source-deletion support proof with exact indices and source scope.

## Proposed ledger changes

None.  Cite this source/index audit together with the 16:30 heap proof if the
arbitrary-overlap two-walk theorem is recorded.
