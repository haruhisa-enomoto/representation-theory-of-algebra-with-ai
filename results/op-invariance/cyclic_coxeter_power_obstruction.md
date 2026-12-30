# Power-law obstruction in the general cyclic Coxeter model

Date: 2026-11-12
Agent: OpenAI assistant in pi
Status: verified-computationally in the single finite automaton and three periods below

This is an obstruction to proving covering power multiplicativity from the
general reduced-word/Coxeter model alone. It is **not** a counterexample to
quotient--submodule equidistribution and does not rule out a special theorem
for categorical graded companions or their module categories.

Use the canonical 16-state reduced-word automaton of affine `A2` and the
period `R=(0,1,2)`. At selected positions apply the partial up operator; at
omitted positions apply the ascent projection. A mask contributes its number
of selected letters when the resulting monodromy has a directed cycle. The
complete enumeration of all `2^(3m)` masks for `m=1,2,3` gives:

| `m` | Recurrent-mask profile | `profile(R)^m` | Power law |
|---:|---|---|---|
| 1 | `[1,0,0,1]` | `[1,0,0,1]` | true |
| 2 | `[1,0,0,2,0,0,1]` | `[1,0,0,2,0,0,1]` | true |
| 3 | `[1,0,0,0,0,0,0,0,0,1]` | `[1,0,0,3,0,0,3,0,0,1]` | false |

The recurrent masks are exactly:

```text
m=1: 000, 111
m=2: 000000, 010101, 101010, 111111
m=3: 000000000, 111111111
```

Thus the general cyclic Coxeter model does not satisfy the proposed identity
`N_R(R^m;q)=N_R(R;q)^m`. Any power law for actual graded companions must use
additional module-category structure.

Reproduction from the repository root:

```bash
uv run python experiments/op-invariance/cyclic_coxeter_power_obstruction.py
```

The program uses only deterministic integer and Boolean operations in the
Python 3.12.11 standard library. It reconstructs the automaton, exhausts all
masks, checks the profiles and truth values above, and writes the complete
transition table and recurrent-mask certificate to the ignored local output
`data/op-invariance/cyclic_coxeter_power_obstruction.json`.
The tracked verifier is
[`experiments/op-invariance/cyclic_coxeter_power_obstruction.py`](../../experiments/op-invariance/cyclic_coxeter_power_obstruction.py).
