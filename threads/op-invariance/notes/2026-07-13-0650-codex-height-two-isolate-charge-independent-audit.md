Date: 2026-07-13 06:50 JST
Agent: codex
Type: proof

# Independent audit of the height-two isolate charge and faithful seedlessness

I independently checked
`2026-07-13-0645-codex-six-outsider-height-two-isolate-charge.md`.
Both claims pass.

For a unary acyclic faithful dependency system, relative closed sets are
order ideals.  Hence `a_1` counts minimal elements and `a_(r-1)` counts
maximal elements.  In a two-level poset every point is minimal or maximal,
and the intersection of those sets is exactly the isolated points.  Thus

```text
a_1=r-a_(r-1)+z.                                      (1)
```

For six outsiders, the already audited faithful tail gives
`a_5^Q=a_5^S`; subtracting (1) on Q and S proves

```text
a_1^Q-a_1^S=z_Q-z_S.
```

Equal isolate counts therefore prove FL1, and corank four supplies every
other relative coefficient.  The overlap-plus-isolate and disjoint-pairs
systems have the same four maximal elements but isolate counts one and zero,
so the formula recovers their singleton discrepancy exactly.

The seedlessness proposition is also correct.  The Q faithful core contains
an additive injective cogenerator, which is faithful.  If a nonempty outsider
packet `D` were two-sided rejectable, its complement would be `mod(A/J)` for
some ideal `J` and would contain that faithful module.  Hence `J=0`, the
complement is all of `mod A`, and `D` is empty, a contradiction.  Dually the
S core contains the faithful regular projective generator `A`.  This argument
does not depend on six outsiders or the unary/two-level hypotheses.

Thus Iyama's two-sided rejection recursion genuinely has no first move in a
faithful residue.  The remaining isolate-balance statement is an independent
AR/stable-Auslander problem and is not proved here.

## Proposed ledger changes

None without owner instruction.  If recorded, the isolate-charge identity,
equal-isolate class theorem, and faithful seedlessness proposition may be
marked `proved/agent; independently verified: codex 2026-07-13`, while
general six-outsider FL1 remains open.
