# Fixed codiagonals of the Newton triangle

Date: 2026-08-12T02:31:48+09:00
Agent: codex
Type: closed deterministic verification

The finite-loss theorem proves that, for each fixed `h`,

```text
a_(k,k-h)=2^k R_h(k),
```

where `R_h` is a degree-`h` polynomial valid for every `k>=h`.  Consequently
`h+1` exact values determine the whole codiagonal.  The verifier interpolates
`R_0,...,R_5` from the stored Newton triangle and checks every remaining
stored value through `k=12`.

Writing

```text
S_h(k)=4^h h! R_h(k),
```

the recovered polynomials begin

```text
S_0 = 1,
S_1 = 7k-7,
S_2 = 49k^2-125k+54,
S_3 = 343k^3-1596k^2+1913k-396.
```

The full coefficient lists through `h=5` are in the machine-readable output.
In this scope `S_h` is integral and has leading coefficient `7^h`; that
leading-coefficient pattern is not yet proved for arbitrary `h`.

Exact command:

```text
bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/pretorsion_newton_codiagonals.py --max-h 5
```

Machine-readable output:
`data/type-a-pretorsion-combinatorics/pretorsion_newton_codiagonals_v1.json`.
