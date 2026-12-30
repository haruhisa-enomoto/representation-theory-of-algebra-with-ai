# QPA-only non-SB quotient OP sweep

Date: 2026-07-07
Time: 11:47 JST

Backend: `scripts/python/nonsb_op_sweep.py`, reusing the QPA AR-knitting
profile engine from `scripts/python/nonsb_op_test.py`.

Machine-readable output:
`data/nonsb_op_sweep_2026-07-07-quotients.json`

## Scope

Default cases are non-hereditary quotients of Dynkin branch quivers, not pure
hereditary Dynkin algebras.  Thus the ORT hereditary theorem does not directly
settle these cases.  Each case is genuinely non-special-biserial by valency:
the branch vertex has out-degree 3.

All computations are over `GF(2)`.  As in the frontier memo, AR-knitting
completeness is used operationally; this is experimental evidence, not a
field-independent proof.

## Results

All 7 cases matched:

| case | indecs | profile sum | OP | direct duality |
| --- | ---: | ---: | --- | --- |
| `D5_branch_tail_cut` | 14 | 576 | yes | yes |
| `D5_other_tail_cut` | 14 | 576 | yes | yes |
| `D6_long_arm_first_cut` | 17 | 2304 | yes | yes |
| `D6_long_arm_second_cut` | 22 | 5760 | yes | yes |
| `E6_left_arm_cut` | 22 | 5760 | yes | yes |
| `E6_right_arm_cut` | 22 | 5760 | yes | yes |
| `E6_two_arm_cuts` | 16 | 1728 | yes | yes |

Here `OP` means `profile_Q(A) = profile_Q(A^op)`, and `direct duality` means
the direct submodule-closure profile over `A` agrees with `profile_Q(A^op)`.

## Profiles

- `D5_branch_tail_cut`, `D5_other_tail_cut`:
  `[1,5,14,29,48,67,81,86,81,67,48,29,14,5,1]`
- `D6_long_arm_first_cut`:
  `[1,6,20,49,96,158,225,282,315,315,282,225,158,96,49,20,6,1]`
- `D6_long_arm_second_cut`, `E6_left_arm_cut`, `E6_right_arm_cut`:
  `[1,6,20,49,98,169,259,360,460,545,602,622,602,545,460,360,259,169,98,49,20,6,1]`
- `E6_two_arm_cuts`:
  `[1,6,20,48,91,144,196,234,248,234,196,144,91,48,20,6,1]`

## Takeaway

This is better evidence than pure Dynkin anchors: the examples are actual
non-hereditary quotients while still representation-finite for a transparent
reason.  The next useful expansion is a systematic quotient family over
Dynkin branch quivers, with pure hereditary anchors kept out of the evidence
table.
