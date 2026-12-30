# Correction: the persistent square-root phase-count offset

Date: 2026-08-12T14:52:21+09:00
Agent: codex
Type: correction and strengthened asymptotic theorem
Strand: EAP-ROOT

## Summary

The note
[`2026-08-12-140538-moderate-extreme-root-matching.md`](2026-08-12-140538-moderate-extreme-root-matching.md)
claimed

```text
lambda_(n,j)~j exp(n/j)
```

throughout `n^(2/3)<<j<<n`.  That lower threshold is false.  Claims 48--52
subsequently exposed the omitted term: the two secondary partial-theta
branches contribute a persistent phase-count offset

```text
2t_c sqrt(n),             t_c=sqrt(kappa_c).          (1)
```

The corrected theorem is stronger and more precise.  If

```text
n^(2/3)=o(j),             j=o(n),                    (2)
```

then

```text
lambda_(n,j)
 ~[j-2t_c sqrt(n)]
   exp{n/[j-2t_c sqrt(n)]}.                          (3)
```

Consequently, the uncentered formula is valid in the narrower range

```text
lambda_(n,j)~j exp(n/j)
       if n^(3/4)=o(j),       j=o(n).                (4)
```

The threshold `n^(3/4)` is sharp for discarding the centering in a
multiplicative asymptotic: the logarithmic effect of (1) is

```text
2t_c n^(3/2)/j^2.                                    (5)
```

Equations (1)--(5) are `proved/agent`.  This correction does not affect
Claims 48--52; those later claims are the evidence that detected and repairs
the missing term.  The pretorsion-event interpretation remains conditional
on Claim 1.

## 1. The omitted contribution

The earlier proof used Claim 46's leading tail mass

```text
n[1-R(alpha(u))]~n/u=x                              (6)
```

and treated its phase-count error as `O(u)`.  This is insufficient when
`alpha` grows with rank.  Claims 48--51 show that before the fundamental
off-axis saddle reaches its one-zero regime, every phase period carries two
additional root branches.  Claim 52 calibrates their cumulative contribution:

```text
N_n(rsqrt(n))/sqrt(n)
 ->r+2t_c,                   r>t_c.                  (7)
```

Those roots do not disappear when `r` grows; they remain in every later tail
count.  Thus the earlier estimate omitted a deterministic `2t_csqrt(n)`
term, much larger than `O(u)` in part of the claimed range.

## 2. Uniform centered tail count

Continue Claim 46's first-mode phase expansion into

```text
sqrt(n)<<x=o(n),              u=n/x.                 (8)
```

The zero phase has the large-`u` expansion

```text
n omega=n pi alpha-pi n+pi x
 -pi^3 x^3/(3n^2)+O(x^5/n^4+1),                     (9)
```

while the exact saddle prefactor changes its phase by `O(u+1)` uniformly.
Combining (9) with the calibrated square-root count (7) gives

```text
N_n(x)
 =x+2t_c sqrt(n)
  +O(n/x+x^3/n^2+1).                                (10)
```

Only the order of the error is needed below; the cubic coefficient in (9)
agrees with Claim 46's expansion
`1-R(alpha(u))=1/u-pi^2/(3u^3)+O(u^(-4))`.

## 3. Corrected quantile inversion

Let `j` satisfy (2) and put

```text
x_0=j-2t_c sqrt(n).                                  (11)
```

Equation (10) and monotonicity give the phase coordinate of the `j`th root as

```text
x=x_0+O(n/j+j^3/n^2+1).                             (12)
```

Under (2), the error in (12) is

```text
o(j^2/n).                                            (13)
```

Indeed `n/j=o(j^2/n)` is exactly `j>>n^(2/3)`, while
`j^3/n^2=o(j^2/n)` follows from `j=o(n)`.

Claim 46's saddle map gives

```text
log lambda=n/x+log x+o(1).                           (14)
```

An `o(j^2/n)` error in `x` produces `o(1)` in `n/x`; substituting (11) into
(14) proves (3).

## 4. When may the centering be dropped?

Expanding (11) gives

```text
n/[j-2t_c sqrt(n)]
 =n/j+2t_c n^(3/2)/j^2+O(n^2/j^3),                  (15)
```

and

```text
log[j-2t_c sqrt(n)]=log j+o(1).                      (16)
```

The correction in (15) tends to zero precisely when `j>>n^(3/4)`; the next
term then also vanishes.  Equations (3), (15), and (16) prove (4).  If
`j` is comparable to `n^(3/4)`, the centering instead supplies a nontrivial
constant multiplicative factor, so it cannot be discarded uniformly there.

## Canonical implications

- Correct Claim 47's uncentered threshold from `n^(2/3)` to `n^(3/4)`.
- Strengthen Claim 47 by inserting the centered formula (3) throughout its
  original `n^(2/3)` range.
- Update the thread summary so the persistent secondary-branch offset is not
  lost in future tail calculations.  Remove analytic root refinements from
  current opportunities in accordance with the owner's subsequent pivot to
  exact finite combinatorics.
