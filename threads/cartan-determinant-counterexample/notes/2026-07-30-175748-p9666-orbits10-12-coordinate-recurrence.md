# P9666 orbits 10--12 have uniform second-syzygy coordinate recurrences

Date: 2026-07-30T17:57:48+09:00

Agent: codex

Status: verified-computationally over `GF(2)`

## Exact families

Work in homogeneous census orbits 10, 11, and 12 of
`D36-S042-(2,4)-P9666`, with Cartan matrix, arrow counts, and radical layers

```text
((8,9),(9,10)),
(2,4),
((2,4),(3,4),(3,2),(2,2),(2,2),(2,2),(2,1),(0,1)).
```

Each orbit has 43 same-parity tail coordinates. Exact flatness through
degree nine leaves respectively 21, 22, and 21 Boolean parameters. Thus the
three exact families contain

```text
2^21, 2^22, 2^21
```

flat dimension-36 quotients among `2^43` raw assignments per orbit.

Use right modules and left-to-right path multiplication. Let `M_x0` be the
coordinate module of dimension vector `(1,1)` on which `x0` acts as the
identity and every other arrow acts as zero.

## Actual second syzygies

The maintained symbolic routines construct actual minimal projective covers
uniformly over each chart. In all three orbits,

```text
dim Omega(M_x0)   = (7,8),
top Omega(M_x0)   = (2,1),
dim Omega^2(M_x0) = (18,20).
```

All cover maps are surjective module maps with kernel inside the source
radical.

## Coordinate-rank recurrence

Claim 57's three coordinate blocks have the following exact Boolean unit
reductions:

```text
orbit 10: C=I_14 direct_sum S_C, D=I_16, T=I_32,
orbit 11: C=I_15 direct_sum S_C, D=I_16, T=I_33,
orbit 12: C=I_14 direct_sum S_C, D=I_16, T=I_32.
```

In each case `S_C` has exactly one row and one column, so its rank is at most
one. Claim 57 therefore gives, uniformly on every flat specialization,

```text
orbit 10: mult(M_x0,Omega^2(M_x0)) >= 32-(14+1)-16 = 1,
orbit 11: mult(M_x0,Omega^2(M_x0)) >= 33-(15+1)-16 = 1,
orbit 12: mult(M_x0,Omega^2(M_x0)) >= 32-(14+1)-16 = 1.
```

Hence `M_x0 | Omega^2(M_x0)` throughout all three families. Claim 44 then
implies infinite global dimension for every flat algebra in orbits 10--12.

## Verification

Run:

```text
uv run python \
  experiments/cartan-determinant-counterexample/\
p9666-orbits10-12-coordinate-recurrence/verify.py
```

The consolidated CPython 3.12.11 / `qpa-rust` 0.1.0 run took `459.124`
seconds. Its ignored certificate is

```text
data/cartan-determinant-counterexample/
p9666-orbits10-12-coordinate-recurrence/certificate.json
```

It records all three complete flat-chart censuses, quotient-echelon audits,
actual projective covers, exact residual blocks, and two QPA oracle fibers
per orbit. In every orbit the two QPA composition-pairing ranks are `2` and
`1`, according as the scalar residual has rank zero or one.

The tracked manifest is
[`p9666-orbits10-12-coordinate-recurrence.md`](../../../results/cartan-determinant-counterexample/p9666-orbits10-12-coordinate-recurrence.md).

## Canonical implications

- Claim 56 expands from 26 to 29 exact P9666 recurrence-closed homogeneous
  orbits; 46 remain outside the current certificates.
- The canonical pre-tail registry closes orbits 10--12 before constructing
  ideal templates or enumerating any of their `2^43` raw tail cubes.
