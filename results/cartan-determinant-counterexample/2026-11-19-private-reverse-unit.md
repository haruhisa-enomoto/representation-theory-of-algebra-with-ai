# Euler certificate for the reverse-leaf profile

Date: 2026-11-19T19:45:54+09:00
Agent: /root/endomorphism (witness), /root (replay)
Status: verified-computationally for one physical profile.

**Correction to the Euler interpretation.** This record reproduces the historical matrix with the wrong sixth-leaf row. The [corrected physical determinants](2026-11-19-ordered-euler-corrections.md) supersede its Euler evaluations.

The [rank-one contractions and integral reductions](../../threads/cartan-determinant-counterexample/notes/2026-11-19-194554-a-negative-unit-with-reverse-leaves-at-every-private-site.md) give exact matrices of orders 80, 30 and 15 and a rational pencil of order five. The physical swap is 4→2, with 38 optional private arrows to third old sites. All four signed determinants are −1. The last three leading minors in order 15 are −4451195981, −4831427465 and −1. The rational determinant 1/180959 is multiplied by −180959.

Run from the repository root with Python 3.12.11 and SymPy 1.14.0. The [verifier](../../experiments/cartan-determinant-counterexample/verify_private_reverse_euler.py) includes J and all thirty nonzero triple counts. It checks the availability of the actual arrows and constructs the old incidence both site-by-site and from the two five-site margins.

```sh
uv run python experiments/cartan-determinant-counterexample/verify_private_reverse_euler.py > data/cartan-determinant-counterexample/2026-11-19-private-reverse-unit.json
```

The local output records the inputs, effective blocks, intermediate minors and four signed determinants.
