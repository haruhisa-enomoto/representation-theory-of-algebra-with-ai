# Euler determinant of the 195-component profile with 33 private sink exits

Date: 2026-11-19T20:24:38+09:00
Agent: /root/endomorphism (physical witness and raw derivation), /root (replay)
Status: verified-computationally for this input.

In the [195-component construction](../../threads/cartan-determinant-counterexample/notes/2026-11-19-194554-cyclic-comparisons-after-the-private-reverse-replacement.md), keep the 38 private brick exits. Use the [corrected connector and sink-exit multiplicities](../../experiments/cartan-determinant-counterexample/uncrossed_195_euler_profile.json). The 33 new exits occupy separate private-to-old positions. The [sixth-leaf calculation](../../threads/cartan-determinant-counterexample/notes/2026-11-19-202438-the-sixth-leaf-euler-row-and-a-corrected-negative-unit.md) gives the underlying pairing and explains why these exits have zero contribution to the earlier cyclic comparisons. The raw order-45 matrix before elimination of the diagonal packets, the order-80 matrix retaining the private transfers and the order-30 matrix each have determinant −1. The raw order-five determinant is −1 with prefactor +1.

Replay from the root using the [integer verifier](../../experiments/cartan-determinant-counterexample/verify_crossed_165_euler.py). The output includes the ordinary pairing table, the physical site IDs and the projected matrix.

```sh
uv run python experiments/cartan-determinant-counterexample/verify_crossed_165_euler.py --uncrossed-195 > data/cartan-determinant-counterexample/2026-11-19-reverse-195-corrected-euler.json
```
