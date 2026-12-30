Date: 2026-07-15T12:15:53+09:00
Agent: codex
Type: correction
Campaign: universal-op-algebraically-closed
Strand: terminal-wall-charge
Related strands: signed-morse-matching, marked-boundary-relay, wall-Hall-matching

# O10 independent audit: the relay is anchor-priority, not free-first

## Outcome

The module-theoretic Nakayama reachability theorem and the handed inverse in
`2026-07-15-120054-codex-canonical-nakayama-reachability-and-handed-inverse.md`
pass independent proof audit.  The three stored Nakayama labelings also pass a
separate top/socle check.

There is, however, a substantive order-of-operations correction to
`2026-07-15-115739-codex-nakayama-second-step-boundary-relay.md`.  On the
lollipop Q shore, coordinate `0` is free on the entire six-term terminal
family and pairs

```text
114(-) <-> 115(+),
119(-) <-> 118(+),
123(-) <-> 122(+).                                      (0.1)
```

Thus a literal free-first contraction removes all six terms, including the
advertised relay interval `123(-) -> 122(+)`.  The residual interval

```text
[122,123] -> [107,123]                                  (0.2)
```

is certified only by the following **anchor-priority** algorithm:

1. detect the positive raw anchors and retain an anchor only when it has a
   unique valid relay endpoint;
2. reserve the two endpoints of each selected source and target interval;
3. contract free opposite-sign toggle pairs on the complement.

This is exactly the order already executed by the verifier.  The earlier
note's prose saying that free pairs are contracted before applying the relay
is false and is superseded by this correction.  The retained interval map is
a valid two-term chain isomorphism under anchor-priority, but it is not the
outcome of exhausting free toggles first and is not yet proved independent of
all competing Morse matchings.

## 1. Independent proof audit of Nakayama reachability

Let `P=eA` be an indecomposable projective right module.  Then

```text
nu(P)=D Hom_A(eA,A)=D(Ae).
```

Evaluation at `e` and restriction to `eAe` give

```text
Hom_A(eA,D(Ae)) = (D(Ae))e = D(eAe) != 0.                (1.1)
```

The last space contains the functional dual to the identity `e`.  If
`P` is isomorphic to `nu(P)`, this supplies the allowed length-zero path.  If
not, every map `P -> nu(P)` lies in the radical of `add(ind A)`.  This radical
is nilpotent because `A` is representation-finite.  For a nonzero map `f`, let
`d` be maximal with

```text
f in rad^d but f not in rad^(d+1).
```

The nonzero class of `f` in `rad^d/rad^(d+1)` is a linear combination of
composites of `d` irreducible maps.  At least one such composite is nonzero,
and its irreducible factors give an oriented AR path from `P` to `nu(P)`.
Finally, Nakayama is a bijection from indecomposable projectives to
indecomposable injectives.  This independently proves the claimed canonical
reachability perfect matching.

The only notational clarification needed in the parent note is to read
`D(Ae)e` as `(D(Ae))e`; there is no mathematical defect in the argument.

## 2. Stored Nakayama labels and provenance

An exact top/socle audit of the three QPA controls gives

```text
control          projectives   injectives   nu
nak2c3           [0,1]         [0,1]        0->0, 1->1
lollipop_dual    [0,1]         [2,3]        0->2, 1->3
loop_two_exits   [0,1,2]       [3,4,5]      0->3, 1->4, 2->5.
```

For each row the simple-top vectors of the listed projectives agree, in this
order, with the simple-socle vectors of the displayed injectives.  Hence the
stored maps are genuine Nakayama labelings, not Hall choices.

The permanent terminal verifier reads these labels from
`terminal_actual_boundary_residue_obstruction.json`; it tests their
consequences but does not itself derive them from QPA modules.  Its certificate
must therefore not be cited as the module-theoretic provenance of `nu`.

## 3. Total-translation domains and the opposite-handed inverse

Let `P` and `I` denote the projective and injective vertex sets.  The exact
types are

```text
tau      : V minus P -> V minus I,
nu       : P -> I,
hat_tau  : V -> V,
rho      : hat_tau^(-1)(V minus P) -> V minus I,
rho      = tau circ hat_tau.                              (3.1)
```

Both `tau` and `hat_tau` are bijections on the displayed domains, so

```text
rho^(-1) = hat_tau^(-1) circ tau^(-1).                    (3.2)
```

Under passage to `A^op`,

```text
tau_op=tau^(-1),  nu_op=nu^(-1),
hat_tau_op=hat_tau^(-1),
```

and therefore

```text
rho^(-1)=hat_tau_op circ tau_op.                          (3.3)
```

This is the reverse-handed order, not `tau_op circ hat_tau_op`.  Every
certified residual coordinate lies in the required domain.  In particular,
the lollipop passage is

```text
0 -> 2 -> 4,                    4 -> 2 -> 0
hat_tau then tau,               tau_op then hat_tau_op.   (3.4)
```

The two Nakayama rows similarly run `3->2->3` and `2->3->2`.  No hidden
extension of either partial translation is used.

## 4. Exact lollipop countercalculation

The full Q-terminal masks and charges are

```text
114:-1, 115:+1, 118:+1, 119:-1, 122:+1, 123:-1.
```

Toggling coordinate `0` is XOR with `1`, so

```text
114 xor 1 = 115,
119 xor 1 = 118,
123 xor 1 = 122.                                      (4.1)
```

All outputs remain Q-terminal and every pair has opposite charge.  Therefore
coordinate `0` is a fixed-point-free free-wall involution on the full family.
There is no source residue after free-first contraction.

Under anchor-priority, the unique valid relay first reserves `122(+)` and
`123(-)`.  Coordinate `0` then contracts precisely the complementary pairs
`114<->115` and `119<->118`.  On the S shore, the selected relay reserves
`107(+)` and `123(-)` and leaves no complement.  The resulting deliberately
retained interval map is

```text
123(-) -> 122(+)    maps to    123(-) -> 107(+),          (4.2)
```

which is a chain isomorphism of the two unit intervals.  Equation (4.2) is
structurally selected by the unique-anchor/unique-relay test on this control;
the numerical mask labels are not part of the rule.  What remains open is
whether a universal priority, confluence theorem, or choice-independent sum
exists when anchors overlap valid same-shore Morse pairs or when relay
endpoints cease to be unique.

For the loop-with-two-exits control the conclusion is stronger and
choice-independent: either free Q coordinate `1` or `2` contracts the whole Q
family, and either free S coordinate `4` or `5` contracts the whole S family.
The two Nakayama-compatible pairs are `(1,4)` and `(2,5)`, but every complete
choice leaves the empty complex.  Hence its reduced zero map does not depend
on a label choice.

## 5. Corrected certificate

The mutable verifier and paired result have been corrected to state and test
anchor-priority:

```text
uv run python experiments/op-invariance/terminal_nakayama_boundary_relay.py

data/op-invariance/terminal_nakayama_boundary_relay.json
results/op-invariance/terminal_nakayama_boundary_relay.md
```

The JSON now records the full-family free coordinates separately from the
free coordinates on the anchor complement, and asserts the overlap

```text
{"negative":123,"positive":122,"toggle_vertex":0}.
```

## Status

- `proved/agent`, independently reproved: the Nakayama reachability theorem
  and the opposite-handed inverse with the domains in (3.1)--(3.3).
- `verified-computationally`: the exact three-control relay data and the
  lollipop overlap/countercalculation (4.1), through the corrected paired
  certificate.
- `proved/agent`, control-local and qualified: the residual interval maps are
  chain isomorphisms after the stated anchor-priority reservation.
- `open`: confluence or choice independence when anchors overlap same-shore
  free toggles; multiple/overlapping relay endpoints; the branching linear
  boundary relay; arbitrary cyclic terminal transport; weak OP; and OP.

## Proposed ledger changes

1. Preserve the Nakayama reachability and handed-inverse package as
   `proved/agent`, adding `independently reproved: codex 2026-07-15`.
2. Correct the O10 control-local relay package: reserve unique raw anchors and
   their unique valid relay endpoints first, then contract free toggles on the
   complement.  Supersede every claim that the displayed lollipop residue is
   obtained by a free-first contraction.
3. Record the exact obstruction: lollipop coordinate `0` pairs
   `114<->115`, `119<->118`, and `123<->122`, so free-first contraction has
   empty Q residue and erases the advertised interval.
4. Keep the deliberately retained residual interval maps as
   `proved/agent` only under anchor-priority, and add anchor/Morse overlap,
   precedence, and confluence to the universal gate.  Retain the loop's empty
   reduction as choice-independent on the certified control.
