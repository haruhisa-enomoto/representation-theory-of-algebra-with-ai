# P9666 orbit 7 has a uniform second-syzygy coordinate recurrence

Date: 2026-07-30T16:21:43+09:00

Agent: codex

Status: verified-computationally over `GF(2)`

## Exact family

Work in homogeneous census orbit 7 of
`D36-S042-(2,4)-P9666`. Its Cartan matrix, arrow counts, and radical layers
are

```text
((8,9),(9,10)),
(2,4),
((2,4),(3,4),(3,2),(2,2),(2,2),(2,2),(2,1),(0,1)).
```

The orbit has 46 same-parity tail coordinates. Exact degree-four through
degree-nine flatness leaves a 23-parameter Boolean chart, hence exactly
`2^23` flat dimension-36 quotients among the `2^46` raw assignments.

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
C = I_7,
D = I_8 direct_sum S_D,
T = I_17,
```

where `S_D` has two rows but only one column. Consequently every
specialization satisfies

```text
rank(C)=7,  rank(D)<=9,  rank(T)=17.
```

Claim 57 therefore gives

```text
mult(M_x1,Omega^2(M_x1))
 = rank(T)-rank(C)-rank(D)
 >= 17-7-9
 = 1.
```

Thus `M_x1` is a direct summand of its second syzygy on every flat tail.
Claim 44 proves that `M_x1`, and hence the algebra, has infinite
projective/global dimension throughout orbit 7.

## Verification

Run:

```text
uv run python \
  experiments/cartan-determinant-counterexample/\
p9666-orbits7-8-coordinate-recurrence/verify.py
```

The consolidated orbit-7/8 CPython 3.12.11 / `qpa-rust` 0.1.0 run took
`304.042` seconds, including `145.872` seconds for orbit 7. Its ignored
certificate is

```text
data/cartan-determinant-counterexample/
p9666-orbits7-8-coordinate-recurrence/certificate.json
```

It records the complete flat-chart census, quotient-echelon audit, actual
second-syzygy presentation, residual coordinate blocks, and two
source-faithful QPA oracle fibers. The homogeneous fiber has pairing rank
two. A fiber on which the residual column is nonzero has pairing rank one,
showing both possible rank strata directly.

The tracked manifest is
[`p9666-orbit7-coordinate-recurrence.md`](../../../results/cartan-determinant-counterexample/p9666-orbit7-coordinate-recurrence.md).

## Canonical implications

- Claim 56 expands from 23 to 24 exact P9666 recurrence-closed homogeneous
  orbits; 51 remain outside the current certificates.
- The canonical pre-tail registry closes orbit 7 before constructing ideal
  templates or enumerating its `2^46` raw tail cube.
