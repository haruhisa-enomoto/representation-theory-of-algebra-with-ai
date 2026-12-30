# Adjacent two-fan order-four identity certificate

Date: 2026-07-13

Conventions: deleted-set grading; right-module Q factor ladders;
`rho=1+t`; `L` is the set of inner rails with a nonprojective arm and a
projective singleton tail; `R` is the set of outer rails with a noninjective
arm and an injective immediate successor.

Command:

```bash
bash tools/uv-run python experiments/op-invariance/adjacent_twofan_order4_identity.py
```

## Exact symbolic certificate

PASS.  The script reconstructs equations (3.2)--(4.2) of
`2026-07-13-0815-codex-adjacent-two-fan-order-four-identity.md` with formal
counts

```text
h, lambda, mu, omega, c, d
```

and treats

```text
rho^h, rho^lambda, rho^mu, rho^c, rho^d
```

as independent Laurent indeterminates.  After swapping
`(lambda,c)` with `(mu,d)`, the exact numerator of the difference divides by

```text
rho-1-t
```

with remainder zero.  Substitution `rho=1+t` makes the numerator identically
zero.  No count is specialized and no interpolation is used.

The unreduced numerator has 1,671 SymPy operations; the quotient has 526.

## Independent vertex-Horn comparison

PASS on 344 exact cases:

- every ordered four-type rail assignment for `1<=h<=3`;
- every `0<=c,d<=1` in that scope: 336 cases;
- eight hostile larger packets, up to 21 vertices.

The script enumerated 7,325,856 vertex subsets with multiplicity and compared
the Boolean Horn polynomial coefficient-by-coefficient with the closed
moment formula.  Every coefficient agreed.  This run took 23.459403 seconds
for the enumeration and 24.487408 seconds in total.

Mandatory deleted-grading profiles were:

```text
D4:
[1,4,9,16,23,28,30,28,23,16,9,4,1]

16-vertex successor witness:
[1,5,14,32,63,110,179,274,389,
 497,547,495,350,182,64,13,1]

ST1, c=d=1:
[1,4,9,13,13,9,4,1]
```

The machine-readable record is
`data/op-invariance/adjacent_twofan_order4_identity.json`.
