# The active-second-chain host and two exact Cartan pairings

Date: 2026-10-24T22:26:52+09:00
Agent: /root
Status: verified-computationally for one specified integer host matrix and
the two specified incoming/outgoing pairings. The module and basicness
proofs are separate proved/agent arguments, unaudited and not owner-checked.

Both constructed sources give split basic seventeen-simple algebras over Q
with Cartan determinant−1. The W37 source has infinite global dimension
by an [external-row return](../../threads/cartan-determinant-counterexample/notes/2026-10-24-222652-the-active-second-chain-still-returns-an-external-coefficient-row.md).
The W42 source supplies the missing maps, but the subsequent
[unused-target return](../../threads/cartan-determinant-counterexample/notes/2026-10-24-224926-an-unused-target-forces-a-four-step-return-despite-both-source-operators.md)
proves infinite global dimension for it as well. Neither is a CDC counterexample.

The common sixteen-object host has dimension9812, rank15 and cofactor1.
The exact adjugate identity reduces each bordered determinant to
−alpha*beta. Only six incoming and four outgoing entries contribute;
the remaining entries and the new endomorphism dimension do not affect
this determinant. No full seventeen-object matrix or total algebra
dimension is computed or asserted here.

| Source | Incoming entries P0,P1,Z,Y,J,X | Outgoing entries P0,P1,S2,X | alpha | beta | determinant |
|---|---|---|---:|---:|---:|
| W37 | 8,10,3,0,7,9 | 7,6,0,6 | 1 | 1 | −1 |
| W42 | 9,12,4,0,8,10 | 9,8,0,8 | 1 | 1 | −1 |

Regenerate from the repository root:

```text
uv run python experiments/cartan-determinant-counterexample/active_second_chain_cartan_arithmetic.py
```

The [program](../../experiments/cartan-determinant-counterexample/active_second_chain_cartan_arithmetic.py) contains its original host and all inputs.
It writes local untracked
`data/cartan-determinant-counterexample/2026-10-24-active-second-chain-cartan-arithmetic.json`.
Python 3.12.11, SymPy 1.14.0; exact integer matrices only.

- Program SHA256: `aca070c24f22bb41be25e6c57c1b75e719f45ce0c95a9c7e0229b6066918776e`
- Certificate SHA256 at this checkpoint: `82feb4b35fb72c80507c52399e111f4a746653ce5a2523af5064f0d2c7cbbd3d`

Symbolic evidence:

- [Actual common host and W37 annihilator](../../threads/cartan-determinant-counterexample/notes/2026-10-24-222652-the-active-second-chain-host-and-its-corrected-annihilator-pairing.md)
- [W37 source maps, operator classification and basicness](../../threads/cartan-determinant-counterexample/notes/2026-10-24-222652-a-unit-valued-correction-and-an-active-second-chain-give-a-negative-cartan-unit.md)
- [W42 source, both source operators and split-localness](../../threads/cartan-determinant-counterexample/notes/2026-10-24-222652-a-quotient-chain-extension-supplies-the-missing-source-operators.md)
- [W42 annihilator and unit pairings](../../threads/cartan-determinant-counterexample/notes/2026-10-24-222652-the-coupled-quotient-chain-repair-retains-both-unit-cartan-pairings.md)
- [Outgoing parameter calculation](../../threads/cartan-determinant-counterexample/notes/2026-10-24-222652-outgoing-maps-from-the-truncated-quotient-and-its-chain-extension.md)
