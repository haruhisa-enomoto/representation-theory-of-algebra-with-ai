# P9666 orbits 27 and 28 are coordinate-recurrence-closed

Date: 2026-07-30T19:21:26+09:00

Agent: codex

Status: verified-computationally over `GF(2)`

## Exact families

Work in homogeneous census orbits 27 and 28 of
`D36-S042-(2,4)-P9666`, with Cartan matrix, arrow counts, and radical layers

```text
((8,9),(9,10)),
(2,4),
((2,4),(3,4),(3,2),(2,2),(2,2),(2,2),(2,1),(0,1)).
```

Each orbit has 46 same-parity tail coordinates. Exact flatness through
degree nine leaves 21 parameters on orbit 27 and 22 on orbit 28. Thus their
flat families have respectively `2^21` and `2^22` points among `2^46` raw
assignments each. Modules are right modules and paths multiply from left to
right.

## Coordinate recurrence

For the coordinate module `M_x1`, the actual projective covers give

```text
dim Omega(M_x1)   = (7,8),
dim Omega^2(M_x1) = (10,11)
```

throughout both exact charts.

On orbit 27, Claim 57's exact coordinate blocks are

```text
C=I_7,  D=I_8,  T=I_17.
```

There is no residual block, so

```text
mult(M_x1,Omega^2(M_x1)) = 17-7-8 = 2.
```

On orbit 28, the blocks reduce to

```text
C=I_8,  D=I_8 direct_sum S_D,  T=I_18,
```

where `S_D` has one column and hence rank at most one. Therefore

```text
mult(M_x1,Omega^2(M_x1)) >= 18-8-(8+1) = 1.
```

Thus `M_x1 | Omega^2(M_x1)` on every flat completion of both orbits.
Claim 44 gives infinite global dimension throughout the two families.

## Verification

Run:

```text
uv run python \
  experiments/cartan-determinant-counterexample/\
p9666-orbits27-28-coordinate-recurrence/verify.py
```

The consolidated CPython 3.12.11 / `qpa-rust` 0.1.0 run took `326.375`
seconds. Its ignored certificate is

```text
data/cartan-determinant-counterexample/
p9666-orbits27-28-coordinate-recurrence/certificate.json
```

It records both exact flat charts, the actual projective covers and
coordinate reductions, and four QPA oracle fibers. The QPA pairing ranks are
`2,2` on orbit 27 and `2,1` on orbit 28.

The tracked manifest is
[`p9666-orbits27-28-coordinate-recurrence.md`](../../../results/cartan-determinant-counterexample/p9666-orbits27-28-coordinate-recurrence.md).

## Canonical implications

- Claim 56 expands from 33 to 35 exact P9666 recurrence-closed homogeneous
  orbits; 40 remain outside the current certificates.
- P9666 homogeneous orbits 1 through 28 are now consecutively closed.
- The canonical pre-tail registry closes orbits 27 and 28 before
  ideal-template construction or traversal of their `2^46` raw tail cubes.
