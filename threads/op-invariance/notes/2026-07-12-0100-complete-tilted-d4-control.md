Date: 2026-07-12 01:00 JST
Agent: codex
Type: computation

# Every classical tilt of the source-star D4 control satisfies OP

## Outcome

As a targeted attempt to make the defective projective-ideal corner survive a
representation-finite completion, I checked the complete classical tilting
class of the hereditary algebra

```text
        1
        ^
        |
2 <- 0 -> 3
```

over `GF(2)`.  There are exactly `20` basic four-summand tilting modules.  For
each `T`, the verifier constructs

```text
B_T=End_H(T)^op,
```

enumerates `ind B_T`, and computes native quotient/submodule closure using all
direct-sum Hom images and the independent joint-kernel test.  Every one of the
20 targets satisfies full graded OP.

The outcome is more rigid than twenty unrelated matches.  The targets have
only two profiles:

```text
17 targets, 12 indecomposables:
[1,4,9,16,23,28,30,28,23,16,9,4,1],

3 targets, 11 indecomposables:
[1,4,10,18,25,29,28,23,16,9,4,1].
```

The second profile is non-palindromic (`10 != 9` in opposite coranks), so the
match is not explained by palindromy.  This closes the smallest complete
tilted-Dynkin completion hunt around the outward-fork corner, but it is not a
theorem for all tilted Dynkin algebras and is not a campaign terminal result.

## Completeness and finite type

The hereditary source has exactly 12 indecomposables.  The script tests every
four-element subset with QPA's exact `TiltingModule(-,1)` predicate and asserts
the resulting fixed list of 20 tilting subsets.  Thus completeness here means
all basic classical tilting modules for this fixed orientation, not a sample
from its mutation graph.

Each target is representation-finite independently of the closure run.  The
tilting equivalence identifies `D^b(B_T)` with `D^b(H)`.  A fixed bounded
two-sided tilting complex sends all modules into a common finite cohomological
interval.  Since `H` is hereditary Dynkin, every indecomposable object of its
derived category is a shift of one of the 12 indecomposable modules.  Only
finitely many such shifts occur in that interval, so `B_T` is
representation-finite.  QPA's exact AR enumeration supplies the concrete 11-
or 12-object lists used by the closure calculation.

## Reproduction

Paired artifacts:

```text
experiments/op-invariance/tilted_d4_complete_op_probe.py
data/op-invariance/tilted_d4_complete_op_probe.json
results/op-invariance/tilted_d4_complete_op_probe.md
```

Exact command:

```bash
bash tools/uv-run python experiments/op-invariance/tilted_d4_complete_op_probe.py
```

The JSON records every tilting subset, both exact profiles, state totals, and
palindromy flags.  The verifier hard-asserts the complete 20-subset list and
both profile classes, so a changed module ordering or closure regression fails
loudly.

## Route verdict

The known local `12/10` right/left projective-ideal defect does not survive any
classical tilt in this complete `D4` control.  Three targets do change the
number of indecomposables and acquire a non-palindromic 168-state profile, but
their Fac/Sub profiles still agree coefficientwise.  A refutation route through
finite-type completion therefore needs a mechanism beyond the entire
source-star `D4` tilted class, such as a higher Dynkin mesh, a cyclic completion,
or a nonsplit form.

No proof or counterexample to OP or weak OP for the full representation-finite
class is claimed.

## Proposed ledger changes

- If accepted as useful progress, record as `verified-computationally` the
  complete fixed-orientation tilted-`D4` scope: all 20 classical tilting
  endomorphism algebras over `GF(2)` satisfy graded OP, split into 17 copies of
  the 12-object profile and three copies of the displayed non-palindromic
  11-object profile.
- Keep the full OP and weak-OP conjectures open.  Do not promote this bounded
  complete class to a general tilted-Dynkin theorem.
