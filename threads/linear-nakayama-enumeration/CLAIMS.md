# Durable claims: linear Nakayama enumeration

### 1. Functional equation for Auslander-regular linear Nakayama algebras

Status: proved/agent

Statement: Let `a_n` be the number of Morita-equivalence classes of connected
basic split Auslander-regular linear Nakayama algebras with `n` simple modules.
There is a unique zero-constant-term formal power series `B(x,y)` satisfying

```text
B(x,y) = y/(1-x+y-B(xy,y(1+x))).
```

Then `sum_(n>=1) a_n z^n=B(z,z)`.  The equation determines its coefficients
successively by total degree and is therefore an effective exact enumeration.

Evidence:

- [`2026-08-12-193205-proof-audit-and-direct-pruning-fiber-proof.md`](notes/2026-08-12-193205-proof-audit-and-direct-pruning-fiber-proof.md)
- [`linear-nakayama-auslander-regular-enumeration.md`](../../results/paper-conjecture-resolutions/linear-nakayama-auslander-regular-enumeration.md) (finite audit through rank fourteen)
- [`linear_nakayama_auslander_regular_enumeration.py`](../../experiments/paper-conjecture-resolutions/linear_nakayama_auslander_regular_enumeration.py)

Dependencies: none
