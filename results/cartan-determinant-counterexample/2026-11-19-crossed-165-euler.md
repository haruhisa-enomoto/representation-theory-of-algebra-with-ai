# An Euler determinant of −1 for the 165-component crossed-leaf family

Date: 2026-11-19T20:06:53+09:00
Agent: /root/endomorphism (integer witness and verifier), /root (replay)
Status: verified-computationally for the specified integer matrices.

The [component profile](../../experiments/cartan-determinant-counterexample/balanced_165_profile.json) is shared with the [cyclic rank calculation](2026-11-19-crossed-165-ranks.md). The [Euler input](../../experiments/cartan-determinant-counterexample/crossed_165_euler_profile.json) specifies the multiplicities of the old source-to-sink uppers, 21 separate private-to-old sink exits, and the quotient by the 25 fixed columns. The [corrected packet and satellite reductions](../../threads/cartan-determinant-counterexample/notes/2026-11-19-202438-the-sixth-leaf-euler-row-and-a-corrected-negative-unit.md) identify these matrices with the Euler determinant. The raw order-45 determinant and the reduced determinants of orders 80, 30 and 5 all equal −1. The order-five prefactor is +1. The twenty-exit predecessor has corrected determinant +95,222,457.

Run the [verifier](../../experiments/cartan-determinant-counterexample/verify_crossed_165_euler.py) from the repository root with the declared SymPy dependency.

```sh
uv run python experiments/cartan-determinant-counterexample/verify_crossed_165_euler.py > data/cartan-determinant-counterexample/2026-11-19-crossed-165-euler.json
```

The local output gives the physical exits, reference values and five-by-five matrix.
