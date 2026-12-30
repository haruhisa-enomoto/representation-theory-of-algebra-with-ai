Date: 2026-07-13 16:02 JST
Agent: codex
Type: correction

# Mandatory separation: the all-length cap is proved, the all-length square assembly is not

## Correction

Section 3 of
`2026-07-13-1555-codex-y-cap-scope-and-terminal-product-audit.md`
incorrectly presents the closed all-`r` skein and profile as consequences
already proved.  Replace that section's status by the following.

For the equioriented serial family, the AR-ladder closure-system isomorphism
and terminal-`A_3` product prove, for every `r` and every exposed row state,

```text
[4]!_q J_Y(R;q)=T_4(R;q).                                 (0.1)
```

This is an unconditional all-length result.  The deletion cap

```text
[3]!_q J_X(R;q)=T_3(R;q)                                  (0.2)
```

is also available.

What is not yet proved for arbitrary `r` is the propagation of the bordered
square cancellation

```text
q^2J_Z+[2]_qJ_X-[3]_qJ_Y=0                               (0.3)
```

through every serial strand.  The finite minimal boundary operator satisfies
`(0.3)`, and bounded serial extensions satisfy it after the appropriate
exposed-row summation.  It is false after conditioning on fixed full-row
pairs, so one cannot infer its all-length form by pointwise precomposition
of those full-row fibers.

Consequently the formulas

```text
q R_Q(A_r;q)=[6]_q[r+6]!_q-[5]_q[r+5]!_q,

R_Q(A_r;q)=[r+5]!_q([6]_q[r+5]_q+q^4)                    (0.4)
```

are at present conditional on an independent all-length proof of `(0.3)`
(or on another global assembly proving the same skein).  They retain their
exact verified bounded scope from the computational certificates; this note
does not enlarge that scope.

This correction does not alter the proof of `(0.1)`, the literal terminal
product, or the restriction to the equioriented serial family stated in the
15:55 correction.

## Proposed ledger changes

None.  If the campaign is consolidated before the square-assembly lemma is
proved, record the positive cap `(0.1)` as `proved/agent`, but keep the
all-length closed profile, graded OP, and reflected/literal-opposite assembly
open.
