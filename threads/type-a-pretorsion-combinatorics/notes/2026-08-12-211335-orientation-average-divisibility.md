# Orientation-average polynomials and power-of-two divisibility

Date: 2026-08-12T21:13:35+09:00
Agent: codex
Type: theorem and exact computation
Strand: ORI-KERNEL / NUMERICAL

## Summary

Claim 65's nonnegative subsequence kernel gives an exact numerical law after
summing over all orientations of `A_n`.

Put `N=n-1`, `M=n(n+1)/2`, and

```text
S_(r,m)=sum_(u in {L,R}^m)K_(r,m)(u).              (1)
```

Then

```text
2^(-N) sum_(w in {L,R}^N)[q^r]R_I(Q_w;q)
 =binom(M,r)-sum_(m=0)^(2r)S_(r,m)2^(-m)binom(N,m).  (2)
```

Thus the orientation average of every fixed coefficient is an exact rational
polynomial in `n` of degree exactly `2r`.  Its binomial-basis coefficients
are finite nonnegative kernel totals from paths of at most `2r+1` vertices.

There is also a uniform power-of-two divisibility.  Define

```text
nu_r=min_(m:S_(r,m)>0){2r-m+v_2(S_(r,m))}.         (3)
```

For `N>=2r`, the total number of nonclosed `r`-sets across all orientations
is divisible by

```text
2^(N-2r+nu_r).                                     (4)
```

The corresponding orientation sum of `[q^r]R_I` is divisible by

```text
2^(N-2r+min(nu_r,2r)).                             (5)
```

The generic Claim 65 bound is `2^(N-2r)`; the finite kernel valuations can
make it strictly stronger.

Exact closed-stratum computation gives

```text
nu_2=3,       nu_3=4,       nu_4=3.                (6)
```

Consequently, in the stable ranges `n>=5,7,9`, respectively, the sums of the
rank-two, rank-three, and rank-four coefficients over all orientations are
divisible by

```text
2^(n-2),       2^(n-3),       2^(n-6).             (7)
```

These are exact all-rank divisibilities, not probabilistic or asymptotic
statements.  The general result is `proved/agent`; the explicit kernel totals
through rank four are `verified-computationally`.

## 1. Averaging subsequence counts

Fix `u in {L,R}^m`.  Across all `2^N` binary words `w` of length `N`,

```text
sum_w N_u(w)=binom(N,m)2^(N-m).                    (8)
```

Indeed, choose the `m` positions carrying the subsequence `u`; their letters
are forced, while all remaining `N-m` letters are free.

Sum Claim 65's identity

```text
F_r(w)=sum_(m,u)K_(r,m)(u)N_u(w)
```

over all `w` and apply (8).  This gives

```text
sum_w F_r(w)
 =sum_(m=0)^(2r)S_(r,m)binom(N,m)2^(N-m).          (9)
```

Since

```text
[q^r]R_I(Q_w;q)=binom(M,r)-F_r(w),
```

equations (2) and (9) follow.  Claim 65's disjoint-interval lower bound shows
that the average closed coefficient has degree exactly `2r`.

## 2. The valuation bound

Each nonzero summand of (9) has two-adic valuation at least

```text
N-m+v_2(S_(r,m))
 =N-2r+{2r-m+v_2(S_(r,m))}
 >=N-2r+nu_r.                                      (10)
```

This proves (4).  The orientation sum of the closed coefficient is

```text
2^N binom(M,r)-sum_w F_r(w).                       (11)
```

The first term in (11) has valuation at least `N`; combining this with (4)
gives (5).  No cancellation assumption is used.

## 3. Exact low-rank kernels

The complete kernel sums in ranks two through four are

```text
(S_(2,0),...,S_(2,4))
 =(0,0,2,8,8),

(S_(3,0),...,S_(3,6))
 =(0,0,6,94,404,680,400),

(S_(4,0),...,S_(4,8))
 =(0,0,6,326,3636,16598,37086,40592,17496).       (12)
```

Substitution in (3) gives (6).  For rank four, division by `2^m` recovers
Claim 64's Fourier-constant kernel

```text
3/2, 163/4, 909/4, 8299/16,
18543/32, 2537/8, 2187/32.                         (13)
```

For clarity, the first three orientation-average defects are therefore

```text
bar F_2(n)
 =1/2 binom(N,2)+binom(N,3)+1/2 binom(N,4),

bar F_3(n)
 =3/2 binom(N,2)+47/4 binom(N,3)+101/4 binom(N,4)
  +85/4 binom(N,5)+25/4 binom(N,6),

bar F_4(n)
 =3/2 binom(N,2)+163/4 binom(N,3)+909/4 binom(N,4)
  +8299/16 binom(N,5)+18543/32 binom(N,6)
  +2537/8 binom(N,7)+2187/32 binom(N,8).           (14)
```

The powers in (7) are genuine kernel improvements over the generic
`2^(n-1-2r)` divisibility.  The rank-two and rank-four bounds are already
sharp at `n=5` and `n=9`, respectively.

## Exact certificate

- Script:
  [`experiments/type-a-pretorsion-combinatorics/fixed_rank_orientation_kernel_sums.py`](../../../experiments/type-a-pretorsion-combinatorics/fixed_rank_orientation_kernel_sums.py)
- Machine-readable data:
  `data/type-a-pretorsion-combinatorics/fixed_rank_orientation_kernel_sums_v1.json`
- Human-readable summary:
  [`results/type-a-pretorsion-combinatorics/fixed_rank_orientation_kernel_sums_v1.md`](../../../results/type-a-pretorsion-combinatorics/fixed_rank_orientation_kernel_sums_v1.md)
- Exact command:

  ```text
  bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/fixed_rank_orientation_kernel_sums.py
  ```

The computation exhausts every boundary-full kernel stratum `m<=2r`, every
kernel word, and every candidate interval `r`-set for `r=2,3,4`, using Claim
49's source/sink-cover criterion.

## Canonical implications

- Add the orientation-average polynomial (2) and general divisibility
  (4)--(5) as Claim 66.
- Record the exact kernel totals (12), valuation shifts (6), and enhanced
  low-rank divisibilities (7).
- Use `S_(r,m)` and `nu_r` as finite numerical invariants of the universal
  orientation kernel.
