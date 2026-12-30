# P9666 orbit 9 is closed by three second-syzygy recurrence strata

Date: 2026-07-30T17:27:01+09:00

Agent: codex

Status: verified-computationally over `GF(2)`

## Exact family

Work in homogeneous census orbit 9 of
`D36-S042-(2,4)-P9666`. Its Cartan matrix, arrow counts, and radical layers
are

```text
((8,9),(9,10)),
(2,4),
((2,4),(3,4),(3,2),(2,2),(2,2),(2,2),(2,1),(0,1)).
```

The orbit has 43 same-parity tail coordinates. Exact flatness through degree
nine leaves a 22-parameter Boolean chart, hence exactly `2^22` flat
dimension-36 quotients among the `2^43` raw assignments.

Use right modules and left-to-right path multiplication. In the final chart
define

```text
p = z3+z7+z8+z14*z18+z17*z21,
q = z2+z6.
```

Because `p` is monic in `z3` and `q` is monic in the separate variable `z2`,
the three disjoint strata

```text
p=0;       p=1,q=0;       p=1,q=1
```

have respectively `2^21`, `2^20`, and `2^20` points and exhaust the flat
chart.

## The two coordinate strata

Let `M_xi` be the `(1,1)`-dimensional coordinate module on which `xi` acts
as one and every other arrow acts as zero. Exact minimal projective covers
and Claim 57's coordinate blocks give

```text
M_x1 at Omega^2: C=I_8,              D=I_9 direct_sum [p], T=I_18,
M_x0 at Omega^2: C=I_15 direct_sum [p], D=I_16 direct_sum [q], T=I_33.
```

Consequently their composition-pairing ranks are

```text
mult(M_x1,Omega^2(M_x1)) = 1-p,
mult(M_x0,Omega^2(M_x0)) = 2-p-q.
```

Thus `M_x1 | Omega^2(M_x1)` throughout `p=0`, while
`M_x0 | Omega^2(M_x0)` throughout `p=1,q=0`.

## The residual brick stratum

On `p=q=1`, eliminate `z2,z3` by

```text
z2 = 1+z6,
z3 = 1+z7+z8+z14*z18+z17*z21.
```

This gives an exact 20-parameter chart. Let `B_9` have dimension vector
`(2,2)` and arrow matrices

```text
x0 = [[1,0],[0,0]],   x1 = [[0,0],[0,1]],
y2 = [[0,1],[0,0]],   y0=y1=y3=0.
```

It is a brick. Its exact projective covers have

```text
dim Omega(B_9)   = (6,7),
dim Omega^2(B_9) = (19,21),
top Omega(B_9)   = (2,1).
```

A generic symbolic Hom basis is not constant on this stratum, so one global
unit-pair reduction is unavailable. The maintained truth-table atlas instead
chooses constant injection-retraction pairs and verifies their module-map
identities and identity composition simultaneously on their Boolean
coverage. Exactly 136 pairs cover all `2^20` points. Hence

```text
B_9 | Omega^2(B_9)
```

on the entire residual stratum.

Every flat orbit-9 algebra therefore has a nonzero module dividing its own
second syzygy and has infinite global dimension by Claim 44.

## Verification

Run:

```text
uv run python \
  experiments/cartan-determinant-counterexample/\
p9666-orbit9-stratified-recurrence/verify.py
```

The CPython 3.12.11 / `qpa-rust` 0.1.0 run took `270.720` seconds. Its
ignored certificate is

```text
data/cartan-determinant-counterexample/
p9666-orbit9-stratified-recurrence/certificate.json
```

It contains all 136 splitting pairs, the complete flat-chart and quotient
audits, both coordinate rank reductions, and one QPA oracle fiber in each
stratum. The QPA composition-pairing ranks are respectively `1`, `1`, and
`2`.

The tracked manifest is
[`p9666-orbit9-stratified-recurrence.md`](../../../results/cartan-determinant-counterexample/p9666-orbit9-stratified-recurrence.md).

## Canonical implications

- Claim 56 expands from 25 to 26 exact P9666 recurrence-closed homogeneous
  orbits; 49 remain outside the current certificates.
- The canonical pre-tail registry closes orbit 9 before constructing ideal
  templates or enumerating its `2^43` raw tail cube.
