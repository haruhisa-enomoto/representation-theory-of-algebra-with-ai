Date: 2026-07-13 16:29 JST
Agent: codex
Type: correction

# Audit reversal: the incoming transfer has no symmetric `g`-carrier joint epimorphism

## 0. Outcome

An adversarial audit of
`2026-07-13-1614-codex-incoming-through-arm-triangular-transfer.md`
briefly proposed that its new-block rules omitted a symmetric joint
epimorphism

```text
N_w direct-sum M_g ->> N_5.
```

That objection is false: it reverses the morphism equation on the outgoing
arrow `g:w->5`.  The original incoming transfer is independent of the
selected local `g` state, exactly as claimed in the 16:14 note.  This note
records both the arrow-equation check and a finite numerical diagnostic so
that the rejected obstruction is not revived later.

## 1. The asymmetric arrow equations

Regard right modules as the usual covariant quiver representations.  The new
interval `N_w` is supported on the new equioriented arm through `w` and has
zero space at `5`; `N_5` is its extension across `w->5`.  If
`phi:N_w->N_5`, the morphism equation on `g` is

```text
(N_5)_g phi_w = phi_5 (N_w)_g,
id phi_w       = phi_5 0,
```

so `phi_w=0`.  The identity maps on the preceding equioriented arm then
force every component of `phi` to vanish.  Hence

```text
Hom(N_w,N_5)=0.                                           (1.1)
```

The old carrier `M_g` can map only onto the terminal suffix of `N_5`.
Adding its image to the zero trace in `(1.1)` cannot cover `N_5`.  The same
endpoint equation kills every proposed generation of `N_5` which uses a
new prefix stopping at `w`; an old string through `w->5` has no component at
the new source and likewise cannot repair this.  Thus selecting an old
`g`-carrier never forces selection of `N_5` in quotient closure.

This is genuinely different from the valid joint epimorphism on the other
branch.  For

```text
F_r = x_r-...-2-v-w-4
```

the last arrow is incoming, `4->w`.  A map `N_w->F_r` has zero source space
at `4`, and its arrow equation imposes no condition on the component at
`w`.  Its image covers the long new arm through `w`; the image of `M_f` (or
an old string through `4->w`) covers the missing `4-w` carrier.  Their sum
is all of `F_r`.  This proves that the `f`-branch rule in the 16:14 note has
no symmetric `g`-branch analogue.

The comparison concerns sums of all morphism images, so it applies to
quotients of arbitrary finite direct sums, not only single-source
quotients.

## 2. Exact finite diagnostic

At tail length zero, split the `3720` quotient-closed systems by

```text
s = 1 if S_4 is selected,
f = 1 if some selected indecomposable uses 4->w,
g = 1 if some selected indecomposable uses w->5.
```

The six possible states

```text
000, 001, 100, 101, 110, 111
```

have respective cardinalities

```text
192, 408, 192, 408, 816, 1704.                            (2.1)
```

For the first incoming extension, the correct new-block lift
multiplicities are

```text
6, 6, 9, 9, 7, 7,                                        (2.2)
```

which depend on `s,f` and not on `g`.  The dot product of `(2.1)` and
`(2.2)` is

```text
26640,
```

the exact ORT count and the independent `GF(2)` QPA count.

If one inserts the false rule that a selected `g`-carrier and `N_w` force
`N_5`, the putative lift multiplicities become

```text
6, 5, 9, 7, 7, 6,
```

whose dot product is only

```text
23712.                                                     (2.3)
```

Thus `(2.3)` also computationally refutes the proposed symmetric rule.

## 3. Consequence for the incoming proof

The new-block transfer in the 16:14 note really does depend only on the
`f` type and its `Z_0/Z_1` refinement.  In particular, the equality of the
six normalized local `g` fibers propagates under the transfer, and the
all-length direct quotient formula proved there is unaffected by this
audit.

## Proposed ledger changes

- None.  Treat the alleged `N_w direct-sum M_g ->> N_5` obstruction as
  refuted; retain the correctness status proposed by the 16:14 note.
