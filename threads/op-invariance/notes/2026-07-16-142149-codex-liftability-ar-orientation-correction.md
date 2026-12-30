Date: 2026-07-16T14:21:49+09:00
Agent: codex
Type: correction
Campaign: representation-directed-op
Strand: framed-tau-transport
Related strands: hammocks, mesh-ladders

# Correction: pullbacks and pushouts realize opposite orientations of the liftability tensor

The Q/S liftability-kernel formulas in
`2026-07-16-141929-codex-liftability-tensors-for-hammock-interface.md`
are unchanged, but its Section 3 compressed two AR orientations too quickly.
The precise AR formula is

```text
D Ext_A^1(X,W) = overline-Hom_A(W,tau X),              (0.1)
```

where the bar is the appropriate quotient by maps through injectives.  It
should not be read as ordinary Hom, nor should Scheuer's pullback be attached
directly to every Q connecting map.

The orientations are:

```text
Q:  0 -> W_ham -> Y -> C_old -> 0,
S:  0 -> K_old -> Y -> Z_ham -> 0.                     (0.2)
```

Scheuer's one-point-extension pullback

```text
0 -> tau Z -> middle -> Z -> 0
       ||          |     |
0 -> tau Z -> g(tau Z) -> S_i -> 0                    (0.3)
```

has the S orientation in (0.2): its old kernel is `tau Z` and its hammock
quotient is `Z`.  The Q orientation is represented by the dual pushout in the
one-point-coextension sector, equivalently by applying (0.3) in the opposite
category.  AR duality (0.1) transposes the Q connecting homomorphism to a
costable composition map, which is then propagated to that dual wall; it does
not turn the original Q extension itself into (0.3) without this reversal.

Consequently the correct transport prescription is:

1. use Scheuer pullbacks for the S-oriented old-kernel/hammock-quotient
   extensions;
2. use the dual Scheuer pushouts for Q-oriented hammock-kernel/old-quotient
   extensions;
3. connect their boundary maps by AR duality and the Iyama mesh ladder,
   retaining the stable/costable quotient throughout.

This handedness is exactly why both pullback and pushout data were retained in
the earlier campaign state.  The liftability tensors remain the exact
base-dependent interface; only the overly direct attribution of the Q wall
to the pullback is corrected.

Correctness status: the orientation correction is `proved/agent`; the
state-dependent coordinate transport remains open.

## Proposed ledger changes

- When recording liftability tensors, distinguish the S-side Scheuer
  pullback from the Q-side dual pushout and write AR duality with the
  costable Hom quotient.  Do not identify the two extension orientations
  before passing to the opposite category.
