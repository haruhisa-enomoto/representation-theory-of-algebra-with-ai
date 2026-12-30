# Two-tail double-fork ORT certificate

Date: 2026-07-13

## Conventions and command

Finite-dimensional right modules are used. Quotient closure means
`Fac(add C)`, including quotients of arbitrary finite direct sums, and the
grading is `q^{|C|}`. The ORT/string calculations are over an algebraically
closed field.

```bash
bash tools/uv-run python \
  experiments/op-invariance/double_fork_through_arm_skein_certificate.py \
  --two-tail
```

This separate mode recomputes its report and compares it with
`data/op-invariance/two_tail_double_fork_certificate.json`. Running the script
without `--two-tail` retains the original one-tail v2 certificate behavior.

## Checked family and scope

The checked gentle tree is

```text
x_r -> ... -> x_1 -> 2 -> v -> w -> 5 -> y_1 -> ... -> y_s,
                              |     ^
                              v     |
                              3     4,
```

with zero relations `(2 -> v -> 3)=0` and `(4 -> w -> 5)=0`. Both serial
tails are equioriented along the through path.

For every one of the eight ordered pairs

```text
0 <= r,s <= 2,    r+s <= 3,
```

the verifier constructs and contracts that pair's four-line joint ORT square.
It checks coefficientwise that

```text
R_Q(A_(r,s);q)
  =[r+s+5]!_q([5]_q[r+s+6]_q+q^4[r+1]_q[s+1]_q).
```

It then performs eight ordered coefficientwise reflection checks
`R_Q(A_(r,s);q)=R_Q(A_(s,r);q)`. Together with the explicit bound-quiver
relabeling `A_(r,s)^op isomorphic to A_(s,r)`, these are finite OP controls.

| `(r,s)` | indecomposables | quotient-closed subcategories | compatible square tuples |
|---:|---:|---:|---:|
| `(0,0)` | 19 | 3,720 | 1,776 |
| `(0,1)` | 25 | 26,640 | 9,408 |
| `(0,2)` | 32 | 216,720 | 58,560 |
| `(1,0)` | 25 | 26,640 | 8,880 |
| `(1,1)` | 32 | 221,760 | 47,040 |
| `(1,2)` | 40 | 2,056,320 | 292,800 |
| `(2,0)` | 32 | 216,720 | 53,280 |
| `(2,1)` | 40 | 2,056,320 | 282,240 |

The JSON stores the exact rank profile for each unordered pair. The square
tuple counts need not be reflection-symmetric because they refer to the chosen
row/column presentation; the contracted rank profiles are symmetric.

This sweep is bounded evidence, not an interpolation proof. The all-parameter
proof and its independent audit are in
`2026-07-13-1700-codex-two-tail-double-fork-transfer.md` and
`2026-07-13-1704-codex-two-tail-transfer-independent-audit.md` (with the base
provenance correction at timestamp `17:02`).
