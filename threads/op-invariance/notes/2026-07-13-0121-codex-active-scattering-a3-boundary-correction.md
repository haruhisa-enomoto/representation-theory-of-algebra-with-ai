Date: 2026-07-13 01:21 JST
Agent: codex
Type: correction

# Correction to the A3 boundary-map illustration in the active-component scattering note

In `2026-07-13-0119-codex-active-component-scattering-gap.md`, section 3,
the displayed A3 central-pair boundary objects were accidentally written as

```text
theta^-4=3+5,               theta^+4=3+5.
```

The correct values in the committed A3-fork mesh are

```text
theta^-4=3+5,               theta^+4=0+2.                       (C.1)
```

Indeed the Nakayama recurrence is `3+5 -> 4 -> 0`, and

```text
tau(3)=2,                   tau(5)=0,
```

so `X_1=tau(Y_0)=2+0=theta^+4`, exactly as Iyama's ladder diagram requires.

The conclusion of the cited note is unchanged and is slightly sharper with
(C.1): inversion reverses the whole decomposed boundary maps

```text
4 -> 3+5,                   0+2 -> 4,
```

while a decorated scattering theorem must still retain the individual arrow
components, their `sigma`-orbit positions, and parity.  The support bijection
does pair the bare summands here via `3<->2` and `5<->0`; it still does not
encode repeated occurrences or odd-chain halfedge multiplicity in a folded
mesh.

## Proposed ledger changes

None.  Cite this correction with the scattering-gap note.
