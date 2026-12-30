# The exponent-five obstruction for the real projective plane

Date: 2026-12-06T19:51:13+09:00
Agent: Codex, intrinsic realization strand (word recurrence) and Codex (certificate)
Status: verified-computationally for the symbolic words through the seventh generator in the stated recurrence.

The question is whether the required differential for the seventh generator can be a boundary in the characteristic-two loop model with dx=0 and db=x². The coefficient of the word W=(xb)⁵x vanishes on every boundary, since replacing a b by xx produces adjacent x letters. After the mathematical reduction to two free scalar choices I and L, the verifier computes this coefficient in the three summands of the required differential. They are 0, L and 1+L, respectively, in 𝔽₂[I,L]. Their sum is 1. The claim concerns this symbolic recurrence and all its evaluations at characteristic-two field elements. The reduction of other choices and existence at exponent six are proved in the [full argument](../../threads/auslander-reiten-counterexample/notes/2026-12-06-195131-the-exact-nilpotence-exponent-for-loops-on-the-real-projective-plane.md).

A polynomial term is stored as a word and the exponents of I and L. Addition toggles membership in a finite set and multiplication concatenates words and adds exponents. The program checks each chosen primitive through the sixth generator by substituting xx for each b in turn. It also lists the four zero-or-one specializations with the sizes of the third through sixth word representatives. Everything is deterministic. It uses CPython 3.12.11 and the standard library. [Verifier](../../experiments/auslander-reiten-counterexample/verify_rp2_loop_obstruction.py)

Run from the repository root.

```sh
uv run python experiments/auslander-reiten-counterexample/verify_rp2_loop_obstruction.py --write
uv run python experiments/auslander-reiten-counterexample/verify_rp2_loop_obstruction.py
```

The local certificate has SHA-256 `b57d39f363ccfe1c8ad3e0c79191db18f75c094e400d0033c892d217ba79b09c`. In the order (0,0), (0,1), (1,0), (1,1), the four rows of word counts are (2,7,6,38), (2,9,6,38), (2,11,15,57), and (2,9,7,61).
