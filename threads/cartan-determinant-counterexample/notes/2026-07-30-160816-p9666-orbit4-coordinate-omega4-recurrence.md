# P9666 orbit 4 has a uniform fourth-syzygy coordinate recurrence

Date: 2026-07-30T16:08:16+09:00

Agent: codex

Status: verified-computationally over `GF(2)`

## Exact family

Work in homogeneous census orbit 4 of
`D36-S042-(2,4)-P9666`. Its Cartan matrix, arrow counts, and radical layers
are

```text
((8,9),(9,10)),
(2,4),
((2,4),(3,4),(3,2),(2,2),(2,2),(2,2),(2,1),(0,1)).
```

The orbit has 49 same-parity tail coordinates. Exact degree-four through
degree-nine flatness leaves a 21-parameter Boolean chart, hence exactly
`2^21` flat dimension-36 quotients among the `2^49` raw assignments.

Use right modules and left-to-right path multiplication. Let `M_x0` be the
coordinate module with dimension vector `(1,1)`, with `x0` acting as the
identity and `x1,y0,y1,y2,y3` acting as zero.

## Uniform projective covers

The verifier constructs the complete filtered quotient over the Boolean
function ring of the flat chart. Starting from `M_x0`, it computes its
projective cover and then repeats the following exact step on each syzygy.
At a vertex, the radical is the row span of all incoming arrow matrices.
Literal-unit elimination proves that this span has constant rank and no
residual block. Greedily chosen standard coordinate rows give a constant
basis of the top. The resulting sum of indecomposable projectives is
verified to map surjectively, to commute with every arrow, and to have
kernel inside its radical.

This gives the uniform dimension trace

```text
module                  top       projective       kernel
M_x0                    (1,0)       (8,9)          (7,8)
Omega(M_x0)             (2,1)      (25,28)        (18,20)
Omega^2(M_x0)           (4,2)      (50,56)        (32,36)
Omega^3(M_x0)           (9,4)     (108,121)       (76,85).
```

Consequently the last kernel displayed is the actual
`Omega^4(M_x0)` on every point of the flat family.

## Coordinate-rank recurrence

Apply Claim 57 to `N=Omega^4(M_x0)`, using `x0` as the normalized forward
arrow, `x1` as the other forward arrow, and all four backward arrows. Exact
Boolean unit reduction of the three coordinate blocks gives

```text
C = I_58 direct_sum S_C,   rows(S_C)=4, columns(S_C)=4,
D = I_67 direct_sum S_D,   rows(S_D)=3, columns(S_D)=2,
T = I_133.
```

For every specialization,

```text
rank(C) <= 58+4 = 62,
rank(D) <= 67+2 = 69,
rank(T) = 133.
```

Claim 57 therefore gives

```text
mult(M_x0,Omega^4(M_x0))
 = rank(T)-rank(C)-rank(D)
 >= 133-62-69
 = 2.
```

Thus `M_x0` is a direct summand of its fourth syzygy on every flat tail.
Claim 44 then proves that `M_x0`, and hence the algebra, has infinite
projective/global dimension throughout orbit 4.

## Verification

Run:

```text
uv run python \
  experiments/cartan-determinant-counterexample/\
p9666-orbit4-coordinate-recurrence/verify.py
```

The completed CPython 3.12.11 / `qpa-rust` 0.1.0 run took `167.537`
seconds. Its ignored certificate is

```text
data/cartan-determinant-counterexample/
p9666-orbit4-coordinate-recurrence/certificate.json
```

It records the complete flat-chart census, quotient-echelon audit, all four
projective-cover audits, the residual coordinate blocks, and two
source-faithful QPA oracle fibers. QPA reproduced the syzygy dimension trace
and returned composition-pairing ranks `8` and `7`, respectively.

The tracked manifest is
[`p9666-orbit4-coordinate-recurrence.md`](../../../results/cartan-determinant-counterexample/p9666-orbit4-coordinate-recurrence.md).

## Canonical implications

- Claim 56 expands from 22 to 23 exact P9666 recurrence-closed homogeneous
  orbits; 52 remain outside the current certificates.
- The canonical pre-tail registry closes orbit 4 before constructing ideal
  templates or enumerating its `2^49` raw tail cube.
- Constant top selection is now a reusable symbolic operation, so deeper
  recurrence searches need not hand-code successive projective covers.
