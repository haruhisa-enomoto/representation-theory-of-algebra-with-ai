# Type-A3 PBW one-sided counterexample

Date: 2026-07-12T14:30:00+09:00

Exact command (with GAP package `QuaGroup` 1.8.4 installed):

```bash
gap -q experiments/incidence-op/a3_pbw_one_sided_counterexample.g
```

For the reduced expression

```text
omega = 123212
```

of the type-`A3` longest element, the positive PBW roots are

```text
100, 110, 111, 001, 011, 010.
```

The positive/PDS diagrams and raw coordinate one-sided ideals have profiles

```text
positive/PDS:  [1, 3, 5, 6, 5, 3, 1]   (24 diagrams)
right ideals:  [1, 3, 4, 5, 5, 3, 1]   (22 diagrams)
left ideals:   [1, 3, 5, 6, 5, 3, 1]   (24 diagrams).
```

The support `D={2,5}` is positive/PDS but does not define a raw coordinate
right ideal.  QuaGroup gives the exact straightening relation

```text
E_5 E_1 = q E_1 E_5 + (1-q^2) E_2 E_4 + q^2 E_3.
```

The last term is nonzero and has support `{3}`, disjoint from `D`, although
`E_5` lies in the coordinate span `J_D`.  Thus `J_D E_1` is not contained in
`J_D`.

Reversal also destroys the proposed graded bypass.  For
`reverse(omega)=212321`, the right profile is the 24-element Weyl profile and
the left profile is the 22-element profile.  Hence

```text
right_profile(omega) != right_profile(reverse(omega)),
right_profile(omega) != left_profile(omega).
```

The script exhausts all 16 reduced expressions of `w_0(A3)`.  Exactly four
have asymmetric right/left profiles: `123212`, `212321`, `232123`, and
`321232`; the last two form the second reversal pair.  The other 12 have the
Weyl profile on both sides.

This refutes two proposed *general PBW* lemmas.  It is not an OP
counterexample for a module category: these exceptional words are not
orientation-adapted hereditary words, and no algebraic heart realizing this
PBW coordinate system is asserted.
