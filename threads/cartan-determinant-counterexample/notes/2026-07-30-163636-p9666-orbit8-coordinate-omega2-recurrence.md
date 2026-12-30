# P9666 orbit 8 has a uniform second-syzygy coordinate recurrence

Date: 2026-07-30T16:36:36+09:00

Agent: codex

Status: verified-computationally over `GF(2)`

## Exact family

Work in homogeneous census orbit 8 of
`D36-S042-(2,4)-P9666`. Its Cartan matrix, arrow counts, and radical layers
are

```text
((8,9),(9,10)),
(2,4),
((2,4),(3,4),(3,2),(2,2),(2,2),(2,2),(2,1),(0,1)).
```

The orbit has 46 same-parity tail coordinates. Exact degree-four through
degree-nine flatness leaves a 22-parameter Boolean chart, hence exactly
`2^22` flat dimension-36 quotients among the `2^46` raw assignments.

Use right modules and left-to-right path multiplication. Let `M_x1` be the
coordinate module with dimension vector `(1,1)`, with `x1` acting as the
identity and `x0,y0,y1,y2,y3` acting as zero.

## Actual second syzygy

Claim 60 and the maintained symbolic presentation routine construct the
actual minimal projective presentation of `Omega(M_x1)` throughout the
flat chart. Both cover maps are uniformly surjective module maps with
kernel inside the source radical. The resulting syzygy dimensions are

```text
dim Omega(M_x1)   = (7,8),
dim Omega^2(M_x1) = (10,11).
```

## Coordinate-rank recurrence

Apply Claim 57 to `N=Omega^2(M_x1)`. Exact Boolean unit reduction of the
three coordinate blocks gives

```text
C = I_8,
D = I_8 direct_sum S_D,
T = I_18,
```

where `S_D` has two rows but only one column. Consequently every
specialization satisfies

```text
rank(C)=8,  rank(D)<=9,  rank(T)=18.
```

Claim 57 therefore gives

```text
mult(M_x1,Omega^2(M_x1))
 = rank(T)-rank(C)-rank(D)
 >= 18-8-9
 = 1.
```

Thus `M_x1` is a direct summand of its second syzygy on every flat tail.
Claim 44 proves that `M_x1`, and hence the algebra, has infinite
projective/global dimension throughout orbit 8.

## Verification

Run:

```text
uv run python \
  experiments/cartan-determinant-counterexample/\
p9666-orbits7-8-coordinate-recurrence/verify.py
```

The consolidated orbit-7/8 CPython 3.12.11 / `qpa-rust` 0.1.0 run took
`304.042` seconds, including `158.148` seconds for orbit 8. Its ignored
certificate is

```text
data/cartan-determinant-counterexample/
p9666-orbits7-8-coordinate-recurrence/certificate.json
```

It records both complete flat-chart censuses, quotient-echelon audits,
actual second-syzygy presentations, residual coordinate blocks, and two QPA
oracle fibers per orbit. On orbit 8, the homogeneous fiber has pairing rank
two and a fiber on which the residual column is nonzero has pairing rank one.

The tracked manifest is
[`p9666-orbit8-coordinate-recurrence.md`](../../../results/cartan-determinant-counterexample/p9666-orbit8-coordinate-recurrence.md).

## Canonical implications

- Claim 56 expands from 24 to 25 exact P9666 recurrence-closed homogeneous
  orbits; 50 remain outside the current certificates.
- The canonical pre-tail registry closes orbit 8 before constructing ideal
  templates or enumerating its `2^46` raw tail cube.
